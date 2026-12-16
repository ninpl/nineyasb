"""Update dialog for checking, downloading, and installing application updates."""

import logging
import os
import ssl
import subprocess
import tempfile
import urllib.error
import urllib.request
from collections.abc import Callable
from pathlib import Path
from typing import Any, override

import certifi
from PyQt6.QtCore import QObject, Qt, QThread, QTimer, QUrl, pyqtSignal
from PyQt6.QtGui import QCloseEvent, QImage
from PyQt6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QProgressBar,
    QSizePolicy,
    QTextBrowser,
    QVBoxLayout,
    QWidget,
)

from nucleo.interfaz.componentes.boton import Boton
from nucleo.interfaz.componentes.cargador import CargadorCircular
from nucleo.interfaz.componentes.bloque_texto import BloqueTexto
from nucleo.interfaz.tema import obtener_tokens
from nucleo.interfaz.vistas.base_vista import VistaBase
from nucleo.utilidades.controlador import salir_aplicacion
from nucleo.utilidades.markdown import convert_img_tags, extract_img_srcs, md_to_html, strip_commit_links
from nucleo.utilidades.procesos import proceso_en_ejecucion
from nucleo.utilidades.objeto_qt import es_qobject_valido
from nucleo.utilidades.sistema import obtener_arquitectura
from nucleo.utilidades.servicio_actualizacion import InformacionLanzamiento, obtener_servicio_actualizaciones
from ajustes import APP_NAME

USER_AGENT_HEADER = {"User-Agent": f"{APP_NAME} Updater"}
ARCHITECTURE = obtener_arquitectura()


class BuscadorVersiones(QThread):
    """Hilo que obtiene información de versiones desde GitHub.

    Usa el servicio central de actualizaciones para comprobar versiones
    y seleccionar recursos según la arquitectura.
    """

    update_available = pyqtSignal(object)
    up_to_date = pyqtSignal(str)
    error = pyqtSignal(str)

    def __init__(self, version_actual: str, parent: QObject | None = None):
        super().__init__(parent)
        self._current_version = version_actual
        self._update_service = obtener_servicio_actualizaciones()

    def run(self):
        """Comprueba si hay actualizaciones mediante el servicio centralizado."""
        try:
            release_info = self._update_service.comprobar_actualizaciones(timeout=15)

            if release_info is None:
                self.up_to_date.emit(f"Ya tienes la última versión ({self._current_version})")
                return

            # Update available
            self.update_available.emit(release_info)

        except urllib.error.HTTPError as http_error:
            logging.error("GitHub respondió con un error HTTP al buscar actualizaciones: %s", http_error)
            self.error.emit("GitHub devolvió un error al buscar actualizaciones.")
        except urllib.error.URLError as url_error:
            logging.warning("Error de red al buscar actualizaciones: %s", url_error)
            self.error.emit("No se pudo conectar con GitHub. Comprueba tu conexión a Internet e inténtalo de nuevo.")
        except Exception as exc:
            logging.error("Error inesperado al buscar actualizaciones: %s", exc)
            self.error.emit(str(exc))


class TrabajadorDescargas(QThread):
    progress = pyqtSignal(int)
    finished = pyqtSignal(Path)
    error = pyqtSignal(str)

    def __init__(
        self, download_url: str, output_path: Path, expected_size: int | None = None, parent: QObject | None = None
    ):
        super().__init__(parent)
        self._download_url = download_url
        self._output_path = output_path
        self._expected_size = expected_size

    def run(self):
        try:
            self._output_path.parent.mkdir(parents=True, exist_ok=True)
            request = urllib.request.Request(self._download_url, headers=USER_AGENT_HEADER)
            bytes_read = 0
            context = ssl.create_default_context(cafile=certifi.where())
            with urllib.request.urlopen(request, context=context, timeout=30) as response:
                total_size = self._expected_size or response.headers.get("Content-Length")
                if isinstance(total_size, str) and total_size.isdigit():
                    total_size = int(total_size)
                elif not isinstance(total_size, int):
                    total_size = None
                if total_size is None:
                    self.progress.emit(-1)
                chunk_size = 8192
                with open(self._output_path, "wb") as file_handle:
                    while True:
                        if self.isInterruptionRequested():
                            raise InterruptedError("Descarga cancelada")
                        chunk = response.read(chunk_size)
                        if not chunk:
                            break
                        file_handle.write(chunk)
                        bytes_read += len(chunk)
                        if total_size:
                            percent = int(bytes_read * 100 / total_size)
                            self.progress.emit(min(percent, 100))
            if bytes_read == 0:
                raise OSError("El servidor no envió datos.")
            if total_size and bytes_read < total_size:
                raise OSError("La descarga está incompleta porque se perdió la conexión.")
            self.progress.emit(100)
            self.finished.emit(self._output_path)
        except InterruptedError:
            if self._output_path.exists():
                try:
                    self._output_path.unlink()
                except Exception:
                    pass
            self.error.emit("Descarga cancelada.")
        except urllib.error.URLError as url_error:
            logging.warning("Error de red al descargar la actualización: %s", url_error)
            if self._output_path.exists():
                try:
                    self._output_path.unlink()
                except Exception:
                    pass
            self.error.emit("No se pudo conectar con GitHub. Comprueba tu conexión a Internet e inténtalo de nuevo.")
        except Exception as exc:
            if isinstance(exc, IOError):
                logging.warning("La descarga no terminó: %s", exc)
            else:
                logging.error("No se pudo descargar la actualización desde %s", self._download_url)
            if self._output_path.exists():
                try:
                    self._output_path.unlink()
                except Exception:
                    pass
            self.error.emit(str(exc))


class _TrabajadorCargaImagenes(QThread):
    """Hilo en segundo plano que obtiene imágenes remotas sin bloquear la interfaz."""

    finished = pyqtSignal(dict)  # {url_str: QImage}

    def __init__(self, urls: list[str], max_width: int, parent: QObject | None = None):
        super().__init__(parent)
        self._urls = urls
        self._max_width = max_width

    def run(self):
        images: dict[str, QImage] = {}
        context = ssl.create_default_context(cafile=certifi.where())
        for url_str in self._urls:
            try:
                req = urllib.request.Request(url_str, headers=USER_AGENT_HEADER)
                with urllib.request.urlopen(req, context=context, timeout=10) as resp:
                    data = resp.read()
                img = QImage()
                img.loadFromData(data)
                if not img.isNull():
                    if img.width() > self._max_width:
                        img = img.scaledToWidth(self._max_width, Qt.TransformationMode.SmoothTransformation)
                    images[url_str] = img
            except Exception:
                logging.debug("No se pudo cargar la imagen remota: %s", url_str)
        self.finished.emit(images)


class _NavegadorTextoImagenesRemotas(QTextBrowser):
    """Subclase de QTextBrowser que carga imágenes remotas de forma asíncrona."""

    images_loaded = pyqtSignal()

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self._image_cache: dict[str, QImage] = {}
        self._image_worker: _TrabajadorCargaImagenes | None = None
        self._pending_html: str | None = None

    def establecer_html_y_cargar_imagenes(self, html: str) -> None:
        """Inicia la carga de imágenes remotas en segundo plano y establece el HTML al terminar."""
        self._pending_html = html
        urls = [
            src
            for src in extract_img_srcs(html)
            if src.startswith(("http://", "https://")) and src not in self._image_cache
        ]
        if not urls:
            self._aplicar_html()
            QTimer.singleShot(0, self.images_loaded.emit)
            return
        viewport = self.viewport()
        max_width = max((viewport.width() if viewport is not None else 0) - 20, 200)
        self._image_worker = _TrabajadorCargaImagenes(urls, max_width, parent=self)
        self._image_worker.finished.connect(self._al_cargar_imagenes)
        self._image_worker.start()

    def setHtmlAndLoadImages(self, html: str) -> None:  # noqa: N802
        """Adaptador compatible con el nombre anterior."""
        self.establecer_html_y_cargar_imagenes(html)

    def _al_cargar_imagenes(self, images: dict[str, QImage]) -> None:
        self._image_cache.update(images)
        doc = self.document()
        if doc is not None:
            for url_str, img in images.items():
                doc.addResource(2, QUrl(url_str), img)  # 2 = ImageResource
        self._aplicar_html()
        self._image_worker = None
        self.images_loaded.emit()

    def _aplicar_html(self) -> None:
        """Establece en el documento el contenido HTML pendiente."""
        if self._pending_html is not None:
            doc = self.document()
            if doc is not None:
                doc.setHtml(self._pending_html)
            self._pending_html = None

    @override
    def loadResource(self, type: int, name: QUrl) -> Any:  # noqa: N802
        if type == 2 and name.scheme() in ("http", "https"):
            cached = self._image_cache.get(name.toString())
            if cached is not None:
                return cached
            return QImage()
        return super().loadResource(type, name)


class DialogoActualizacion(VistaBase, QDialog):
    def __init__(
        self,
        parent: QWidget | None = None,
        on_install_started: Callable[[], None] | None = None,
        release_info: InformacionLanzamiento | None = None,
    ):
        super().__init__(parent)
        self.setWindowTitle("Buscar actualizaciones")
        self.setModal(True)
        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint, True)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setMinimumSize(900, 640)
        self.construir_vista()
        self.construir_icono_aplicacion()

        self._on_install_started = on_install_started
        self._download_worker: TrabajadorDescargas | None = None
        self._available_release: InformacionLanzamiento | None = None
        self._cancel_requested = False

        self._construir_interfaz()
        if release_info is not None:
            QTimer.singleShot(0, lambda: self.establecer_info_lanzamiento(release_info))
        self.open()

    def _construir_interfaz(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        self.title_label = BloqueTexto("", variant="subtitle", parent=self)
        self.title_label.setVisible(False)
        layout.addWidget(self.title_label)

        self.changelog_view = _NavegadorTextoImagenesRemotas(self)
        self.changelog_view.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)
        self.changelog_view.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        changelog_font = self.changelog_view.font()
        changelog_font.setPointSize(max(changelog_font.pointSize(), 10))
        self.changelog_view.setFont(changelog_font)

        t = obtener_tokens()

        text_color = t["text_primary"]
        link_color = t["accent_text_primary"]
        selection_bg = t["accent_fill_default"]

        self.changelog_view.setStyleSheet(
            f"QTextBrowser {{ background: transparent; border: none; color: {text_color};"
            f" selection-background-color: {selection_bg}; }}"
        )
        changelog_doc = self.changelog_view.document()
        if changelog_doc is not None:
            changelog_doc.setDefaultStyleSheet(
                f"""
            body, p, li {{
                font-size: 10pt;
                font-family: 'Segoe UI';
                font-weight: 600;
                color: {text_color};
            }}
            h2 {{
                margin-top: 32px;
                margin-bottom: 8px;
                color: {text_color};
            }}
            h3 {{
                margin-top: 32px;
                margin-bottom: 8px;
                color: {text_color};
            }}
            a {{
                color: {link_color};
                text-decoration: none;
            }}
            ul, ol {{
                margin-left: 0px;
                padding-left: 0px;
            }}
            li {{
                margin-left: 0px;
                padding-left: 0px;
                margin-bottom: 6px;
                margin-top: 6px;
            }}
            li > p {{
                margin-left: 0px;
                padding-left: 0px;
            }}
            code {{
                background-color: #000000;
                color: #ffffff;
                padding: 2px 4px;
                font-family: 'Consolas', monospace;
                font-weight: 600;
            }}
            pre {{
                background-color: #000000;
                color: #ffffff;
                padding: 8px;
                font-family: 'Consolas', monospace;
                font-weight: 600;
                white-space: pre-wrap;
            }}
            img {{
                max-width: 100%;
                height: auto;
            }}
            """
            )
        if changelog_doc is not None:
            changelog_doc.setIndentWidth(20)
        self.changelog_view.setOpenExternalLinks(True)
        self.changelog_view.setMinimumHeight(260)
        self.changelog_view.setContentsMargins(6, 6, 6, 6)
        self.changelog_view.clear()
        self.changelog_view.images_loaded.connect(self._al_cargar_imagenes)
        layout.addWidget(self.changelog_view)

        self._spinner = CargadorCircular(size=32, color=text_color, pen_width=2, parent=self)
        self._spinner.setVisible(False)

        self.progress_bar = QProgressBar(self)
        self.progress_bar.setVisible(False)
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        layout.addWidget(self.progress_bar)

        button_row = QHBoxLayout()
        button_row.setSpacing(12)
        button_row.setContentsMargins(0, 0, 0, 0)

        self.status_label = BloqueTexto("", variant="caption", parent=self)
        self.status_label.setVisible(False)
        self.status_label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        button_row.addWidget(self.status_label)
        button_row.addStretch(1)

        self.download_button = Boton("Descargar e instalar", variant="accent", parent=self)
        self.download_button.setVisible(True)
        self.download_button.setEnabled(False)
        self.download_button.clicked.connect(self._iniciar_descarga)
        button_row.addWidget(self.download_button)

        self.close_button = Boton("Cerrar", parent=self)
        self.close_button.clicked.connect(self._al_pulsar_cerrar)
        button_row.addWidget(self.close_button)

        layout.addLayout(button_row)

    def _mostrar_rueda_carga(self, visible: bool) -> None:
        self._spinner.setVisible(visible)
        if visible:
            cv = self.changelog_view
            self._spinner.move(
                cv.x() + (cv.width() - self._spinner.width()) // 2,
                cv.y() + (cv.height() - self._spinner.height()) // 2,
            )
            self._spinner.raise_()

    def _al_cargar_imagenes(self) -> None:
        self._mostrar_rueda_carga(False)

    def _establecer_estado(self, text: str = "", *, error: bool = False) -> None:
        if text:
            self.status_label.setText(text)
            self.status_label.setVisible(True)
        else:
            self.status_label.setText("")
            self.status_label.setVisible(False)

    def _establecer_estado_inactivo(self, *, enabled: bool, status: str = "", error: bool = False) -> None:
        self.download_button.setEnabled(enabled)
        self.download_button.setText("Descargar e instalar")
        self.download_button.setDefault(enabled)
        self.download_button.setVisible(True)
        self.progress_bar.setVisible(False)
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self._establecer_estado_boton_cerrar(is_cancel=False)
        self.close_button.setEnabled(True)
        self._establecer_estado(status, error=error)
        self._cancel_requested = False

    def establecer_info_lanzamiento(self, release_info: InformacionLanzamiento) -> None:
        """Establece la información de la versión y actualiza el diálogo."""
        self._available_release = release_info
        self.setWindowTitle("Actualización disponible")

        # Display title with version and architecture
        update_service = obtener_servicio_actualizaciones()
        if update_service.canal_actual == "preview":
            version_display = f"Nueva versión preliminar ({release_info.version.replace('preview-', '')})"
        else:
            version_display = f"Versión {release_info.version}"

        self.title_label.setText(f"{version_display} - {release_info.architecture}")
        self.title_label.setVisible(True)

        # Display changelog
        changelog = release_info.changelog.strip() or "_No se incluyeron notas de cambios._"
        changelog = convert_img_tags(changelog)
        html = md_to_html(strip_commit_links(changelog, repo_url="https://github.com/ninpl/nineyasb"))
        self._mostrar_rueda_carga(True)
        self.changelog_view.establecer_html_y_cargar_imagenes(html)

        self._establecer_estado_inactivo(enabled=True)

        if self.isVisible():
            self.raise_()
            self.activateWindow()

    def set_release_info(self, release_info: InformacionLanzamiento) -> None:
        """Adaptador compatible con el nombre anterior."""
        self.establecer_info_lanzamiento(release_info)

    def _iniciar_descarga(self) -> None:
        if not self._available_release:
            return
        updates_directory = Path(tempfile.gettempdir()) / "yasb-updates"
        output_path = updates_directory / self._available_release.asset_name

        if output_path.exists():
            try:
                output_path.unlink()
            except Exception:
                pass

        self._cancel_requested = False
        self.download_button.setEnabled(False)
        self.download_button.setText("Descargando…")
        self.download_button.setDefault(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self._establecer_estado("Descargando actualización…")
        self._establecer_estado_boton_cerrar(is_cancel=True)
        self.close_button.setEnabled(True)

        self._download_worker = TrabajadorDescargas(
            self._available_release.download_url,
            output_path,
            expected_size=self._available_release.asset_size,
            parent=self,
        )
        self._download_worker.progress.connect(self._al_progresar_descarga)
        self._download_worker.finished.connect(self._al_finalizar_descarga)
        self._download_worker.error.connect(self._al_fallar_descarga)
        self._download_worker.finished.connect(self._download_worker.deleteLater)
        self._download_worker.start()

    def _al_pulsar_cerrar(self) -> None:
        worker = self._obtener_trabajador_descarga_activo()
        if worker:
            self.close_button.setEnabled(False)
            self._establecer_estado("Cancelando la descarga…")
            self._cancelar_descarga_activa()
            self.close_button.setEnabled(True)
            return
        self.close()

    def _al_progresar_descarga(self, value: int) -> None:
        self.progress_bar.setVisible(True)
        if value < 0:
            self.progress_bar.setRange(0, 0)
        else:
            if self.progress_bar.maximum() == 0:
                self.progress_bar.setRange(0, 100)
            self.progress_bar.setValue(min(max(value, 0), 100))

    def _al_finalizar_descarga(self, path: Path) -> None:
        self._download_worker = None
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(100)
        expected_size = self._available_release.asset_size if self._available_release else None
        try:
            actual_size = path.stat().st_size
        except FileNotFoundError:
            actual_size = 0
        if actual_size <= 0 or (expected_size and actual_size < expected_size):
            if path.exists():
                try:
                    path.unlink()
                except Exception:
                    pass
            self._establecer_estado_inactivo(
                enabled=self._available_release is not None,
                status="La descarga ha fallado: el instalador está incompleto. Inténtalo de nuevo.",
                error=True,
            )
            return
        self.download_button.setText("Iniciando el instalador…")
        self.download_button.setEnabled(False)
        self._establecer_estado_boton_cerrar(is_cancel=False)
        self._establecer_estado("Descarga completada. Iniciando el instalador…")
        self._cancel_requested = False
        QTimer.singleShot(0, lambda: self._iniciar_instalador(path))

    def _iniciar_instalador(self, path: Path) -> None:
        if self._on_install_started:
            self._on_install_started()
        self.close()

        install_command = f'msiexec /i "{os.path.abspath(path)}" /passive /norestart'
        run_after_command = "yasbc start"
        combined_command = f"{install_command} && {run_after_command}"
        subprocess.Popen(combined_command, shell=True, creationflags=subprocess.CREATE_NO_WINDOW)
        salir_aplicacion("Cerrando la aplicación para iniciar el instalador…")
        for proc in ["yasb.exe", "yasbc.exe", "yasb_themes.exe"]:
            if proceso_en_ejecucion(proc):
                subprocess.run(["taskkill", "/f", "/im", proc], creationflags=subprocess.CREATE_NO_WINDOW)

    def _al_fallar_descarga(self, message: str) -> None:
        self._download_worker = None
        self.close_button.setEnabled(True)
        normalized_message = (message or "").strip().lower()
        was_cancelled = self._cancel_requested or normalized_message == "descarga cancelada."
        details = message.splitlines()[0] if message else "Error desconocido"
        status_message = "Descarga cancelada." if was_cancelled else f"Download failed: {details}"
        self._establecer_estado_inactivo(
            enabled=self._available_release is not None,
            status=status_message,
            error=not was_cancelled,
        )
        self._cancel_requested = False

    def _cancelar_descarga_activa(self, wait_timeout: int = 5000) -> None:
        worker = self._obtener_trabajador_descarga_activo()
        if not worker:
            return

        self._cancel_requested = True
        try:
            worker.requestInterruption()
            worker.wait(wait_timeout)
        except RuntimeError:
            pass

    def _obtener_trabajador_descarga_activo(self) -> TrabajadorDescargas | None:
        worker = self._download_worker
        if not es_qobject_valido(worker):
            return None
        return worker

    @override
    def closeEvent(self, a0: QCloseEvent | None) -> None:
        self._cancelar_descarga_activa()
        super().closeEvent(a0)

    def _establecer_estado_boton_cerrar(self, *, is_cancel: bool) -> None:
        self.close_button.setText("Cancelar" if is_cancel else "Cerrar")

    def presentar(self) -> None:
        if not self.isVisible():
            self.open()
        self.raise_()
        self.activateWindow()

    def present(self) -> None:
        """Adaptador compatible con el nombre anterior."""
        self.presentar()
