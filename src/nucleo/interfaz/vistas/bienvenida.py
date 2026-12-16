import logging
import os
import tempfile
import winreg
import zipfile
from collections.abc import Callable
from enum import Enum, auto
from functools import partial
from os import makedirs, path
from typing import Any, TypedDict, override

from PyQt6.QtCore import (
    QEasingCurve,
    QParallelAnimationGroup,
    QPoint,
    QPropertyAnimation,
    Qt,
    QThread,
    QUrl,
    pyqtSignal,
)
from PyQt6.QtGui import QCloseEvent, QDesktopServices, QFontDatabase, QMouseEvent
from PyQt6.QtWidgets import (
    QDialog,
    QGraphicsOpacityEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from nucleo.configuracion_inicial.constructor import (
    GRUPOS_FUNCIONALIDADES,
    GRUPOS_OPCIONALES,
    GRUPOS_GESTORES_VENTANAS,
    construir_configuracion,
    construir_estilos,
)
from nucleo.interfaz.componentes.boton import Boton
from nucleo.interfaz.componentes.tarjeta import Tarjeta
from nucleo.interfaz.componentes.dialogo_contenido import DialogoContenido, BotonDialogoContenido
from nucleo.interfaz.componentes.lista_desplegable import ListaDesplegable
from nucleo.interfaz.componentes.indicador import IndicadorPaso
from nucleo.interfaz.componentes.barra_informacion import BarraInformacion, GravedadBarraInformacion
from nucleo.interfaz.componentes.enlace import Enlace
from nucleo.interfaz.componentes.cargador import CargadorCircular
from nucleo.interfaz.componentes.deslizador import Deslizador
from nucleo.interfaz.componentes.bloque_texto import BloqueTexto
from nucleo.interfaz.componentes.interruptor import InterruptorConEtiqueta
from nucleo.interfaz.tema import obtener_tokens
from nucleo.interfaz.vistas.base_vista import VistaBase
from nucleo.utilidades.win32.bindings.gdi32 import AddFontResourceEx
from nucleo.utilidades.win32.bindings.user32 import SendNotifyMessage
from nucleo.utilidades.win32.constants import HWND_BROADCAST, WM_FONTCHANGE
from nucleo.utilidades.win32.registry_keys import USER_FONTS_KEY
from ajustes import (
    APP_NAME,
    DEFAULT_CONFIG_DIRECTORY,
    DEFAULT_CONFIG_FILENAME,
    DEFAULT_STYLES_FILENAME,
    GITHUB_DOCS_URL,
    WEBSITE_DOCS_URL,
)

RUTA_CONFIGURACION_USUARIO = path.normpath(path.join(DEFAULT_CONFIG_DIRECTORY, DEFAULT_CONFIG_FILENAME))
RUTA_ESTILOS_USUARIO = path.normpath(path.join(DEFAULT_CONFIG_DIRECTORY, DEFAULT_STYLES_FILENAME))

NERD_FONT_URL = "https://downloads.yasb.dev/fonts/JetBrainsMonoNerdFont/JetBrainsMono.zip"
NERD_FONT_FALLBACK_URL = "https://github.com/ryanoasis/nerd-fonts/releases/download/v3.4.0/JetBrainsMono.zip"
NERD_FAMILIAS_FUENTE = ["JetBrainsMono NFP", "JetBrainsMono Nerd Font Propo"]
SEGOE_FLUENT_URL = "https://aka.ms/SegoeFluentIcons"
SEGOE_FLUENT_FAMILY = "Segoe Fluent Icons"


class _RequiredFont(TypedDict):
    label: str
    check_families: list[str]


REQUIRED_FONTS: list[_RequiredFont] = [
    {"label": "JetBrains Mono Nerd Font", "check_families": NERD_FAMILIAS_FUENTE},
    {"label": "Segoe Fluent Icons", "check_families": [SEGOE_FLUENT_FAMILY]},
]

RESULT_SKIP = 0
RESULT_CREATED = 1
RESULT_CANCELLED = 2


class _FontState(Enum):
    IDLE = auto()
    CHECKING = auto()
    INSTALLING = auto()
    DONE = auto()


class FontCheckWorker(QThread):
    """Comprueba qué fuentes necesarias están instaladas."""

    finished = pyqtSignal(dict)

    def run(self) -> None:
        db_families = set(QFontDatabase.families())
        result = {}
        for font in REQUIRED_FONTS:
            result[font["label"]] = any(f in db_families for f in font["check_families"])
        self.finished.emit(result)


class FontInstallWorker(QThread):
    """Descarga e instala las fuentes que falten para el usuario actual."""

    progress = pyqtSignal(str)
    finished = pyqtSignal(bool, str, list)

    def __init__(self, install_nerd: bool = False, install_segoe: bool = False) -> None:
        super().__init__()
        self._install_nerd = install_nerd
        self._install_segoe = install_segoe
        self._stop = False

    def request_stop(self) -> None:
        self._stop = True

    def run(self) -> None:
        try:
            fonts_dir = os.path.join(
                os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "Microsoft", "Windows", "Fonts"
            )
            os.makedirs(fonts_dir, exist_ok=True)
            installed: list[str] = []

            if self._install_nerd:
                if self._stop:
                    self.finished.emit(False, "Instalación cancelada.", [])
                    return
                self.progress.emit("Descargando JetBrains Mono Nerd Font…")
                nerd_url = self._resolve_nerd_font_url()
                nerd_paths = self._download_and_extract_zip(nerd_url, fonts_dir)
                if self._stop:
                    self.finished.emit(False, "Instalación cancelada.", nerd_paths)
                    return
                self.progress.emit("Instalando JetBrains Mono Nerd Font…")
                self._install_fonts(nerd_paths)
                installed.extend(nerd_paths)

            if self._install_segoe:
                if self._stop:
                    self.finished.emit(False, "Instalación cancelada.", installed)
                    return
                self.progress.emit("Descargando Segoe Fluent Icons…")
                segoe_paths = self._download_and_extract_zip(SEGOE_FLUENT_URL, fonts_dir)
                if self._stop:
                    self.finished.emit(False, "Instalación cancelada.", installed)
                    return
                self.progress.emit("Instalando Segoe Fluent Icons…")
                self._install_fonts(segoe_paths)
                installed.extend(segoe_paths)

            if self._stop:
                self.finished.emit(False, "Instalación cancelada.", installed)
                return

            self.progress.emit("Finalizando la instalación…")
            try:
                SendNotifyMessage(HWND_BROADCAST, WM_FONTCHANGE, 0, 0)
            except Exception:
                pass
            self.finished.emit(True, "Todas las fuentes se instalaron correctamente.", installed)
        except Exception as exc:
            self.finished.emit(False, self._urllib_error(exc), [])

    def _resolve_nerd_font_url(self) -> str:
        import urllib.request

        # Try primary CDN first
        try:
            req = urllib.request.Request(NERD_FONT_URL, method="HEAD", headers={"User-Agent": "YASB-Setup"})
            with urllib.request.urlopen(req, timeout=10):
                return NERD_FONT_URL
        except Exception:
            return NERD_FONT_FALLBACK_URL

    def _download_and_extract_zip(self, url: str, fonts_dir: str) -> list[str]:
        import urllib.request

        fd, tmp_zip = tempfile.mkstemp(suffix=".zip")
        try:
            os.close(fd)
            req = urllib.request.Request(url, headers={"User-Agent": "YASB-Setup"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                with open(tmp_zip, "wb") as f:
                    f.write(resp.read())

            installed: list[str] = []
            with zipfile.ZipFile(tmp_zip) as zf:
                for name in zf.namelist():
                    if self._stop:
                        break
                    lower = name.lower()
                    if not lower.endswith((".ttf", ".otf")):
                        continue
                    if lower.endswith("windowscompatible.ttf"):
                        continue
                    basename = os.path.basename(name)
                    if not basename:
                        continue
                    dest = os.path.join(fonts_dir, basename)
                    if not os.path.exists(dest):
                        with zf.open(name) as src, open(dest, "wb") as dst:
                            dst.write(src.read())
                    installed.append(dest)
            return installed
        finally:
            try:
                os.remove(tmp_zip)
            except OSError:
                pass

    @staticmethod
    def _urllib_error(exc: Exception) -> str:
        import urllib.error

        if isinstance(exc, urllib.error.URLError):
            reason = getattr(exc, "reason", "")
            if isinstance(reason, OSError) and reason.errno == 11001:
                return "No se pudo conectar. Comprueba tu conexión a Internet e inténtalo de nuevo."
            if isinstance(reason, TimeoutError) or "timed out" in str(reason).lower():
                return "Se agotó el tiempo de conexión. Comprueba la red e inténtalo de nuevo."
            return "No se pudieron descargar las fuentes. Comprueba tu conexión a Internet e inténtalo de nuevo."
        if isinstance(exc, OSError):
            s = str(exc)
            if s.startswith("HTTP "):
                return f"Download failed ({s}). The file may no longer be available."
            if getattr(exc, "errno", None) == 13 or getattr(exc, "winerror", None) == 5:
                return "Acceso denegado. Cierra las aplicaciones que estén usando la fuente e inténtalo de nuevo."
            return "Se produjo un error del sistema de archivos al instalar las fuentes."
        if isinstance(exc, TimeoutError):
            return "Se agotó el tiempo de conexión. Comprueba la red e inténtalo de nuevo."
        return "Se produjo un error inesperado al instalar las fuentes."

    def _install_fonts(self, paths: list[str]) -> None:
        for dest in paths:
            if self._stop:
                break
            basename = os.path.basename(dest)
            self._register(basename, dest)
            QFontDatabase.addApplicationFont(dest)

    @staticmethod
    def _register(font_name: str, dest: str) -> None:
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, USER_FONTS_KEY, 0, winreg.KEY_SET_VALUE) as reg_key:
                winreg.SetValueEx(reg_key, os.path.splitext(font_name)[0] + " (TrueType)", 0, winreg.REG_SZ, dest)
        except OSError:
            pass
        try:
            AddFontResourceEx(dest)
        except Exception:
            pass


class _ClickableCard(Tarjeta):
    def __init__(self, on_click: Callable[[], object]) -> None:
        super().__init__()
        self._on_click = on_click

    @override
    def mousePressEvent(self, a0: QMouseEvent | None) -> None:
        self._on_click()


def ejecutar_asistente_inicial() -> bool:
    """Run the setup wizard. Returns True if completed or skipped, False if cancelled."""

    wizard = AsistenteBienvenida()
    wizard.exec()
    return wizard.result_code != RESULT_CANCELLED


class AsistenteBienvenida(VistaBase, QDialog):
    def __init__(self) -> None:
        super().__init__()
        self._result_code = RESULT_CANCELLED
        self._selected_wm: str = "none"
        self._wm_cards: dict[str, Tarjeta] = {}
        self._feature_selected: dict[str, bool] = {key: False for key, *_ in GRUPOS_FUNCIONALIDADES}
        self._feature_cards: dict[str, Tarjeta] = {}
        self._option_selected: dict[str, bool] = {"blur": True}
        self._bar_style: str = "floating"
        self._bar_opacity: int = 85
        self._screen_selected: str = "*"
        self._font_state = _FontState.IDLE
        self._font_check_worker: FontCheckWorker | None = None
        self._font_worker: FontInstallWorker | None = None
        self._fonts_missing: dict[str, bool] = {}
        self._font_status_labels: dict[str, BloqueTexto] = {}
        self._anim_group: QParallelAnimationGroup | None = None
        self._anim_target: int = 0
        self._construir_ventana()
        self._construir_interfaz()

    def _construir_ventana(self) -> None:
        self.setObjectName("AsistenteBienvenida")
        self.setWindowTitle(f"Welcome to {APP_NAME}")
        self.setWindowFlags(
            Qt.WindowType.Window
            | Qt.WindowType.CustomizeWindowHint
            | Qt.WindowType.WindowTitleHint
            | Qt.WindowType.WindowCloseButtonHint
            | Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setFixedSize(900, 580)
        self.construir_vista()
        self._app_icon = self.construir_icono_aplicacion()

    def _construir_interfaz(self) -> None:
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)
        self._stack = QStackedWidget()
        root_layout.addWidget(self._stack, 1)
        for builder in (
            self._pagina_bienvenida,
            self._pagina_fuentes,
            self._pagina_gestor_ventanas,
            self._pagina_widgets_opcionales,
            self._pagina_opciones_barra,
            self._pagina_resumen,
        ):
            self._stack.addWidget(builder())
        self._stack.currentChanged.connect(self._al_cambiar_pagina)
        self._step_indicator = IndicadorPaso(count=self._stack.count())
        indicator_container = QWidget()
        indicator_container.setFixedHeight(32)
        indicator_layout = QHBoxLayout(indicator_container)
        indicator_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        indicator_layout.setContentsMargins(0, 0, 0, 0)
        indicator_layout.addWidget(self._step_indicator)
        root_layout.addWidget(indicator_container)

    def _agregar_encabezado(self, layout: QVBoxLayout, title: str, desc: str, spacing: int = 24) -> None:
        title_label = BloqueTexto(title, variant="subtitle")
        layout.addWidget(title_label)
        layout.addSpacing(4)
        desc_label = BloqueTexto(desc, variant="caption")
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)
        layout.addSpacing(spacing)

    def _crear_tarjeta(
        self, key: str, label: str, desc: str, on_click: Callable[[str], object], registry: dict[str, Tarjeta]
    ) -> Tarjeta:
        card = _ClickableCard(partial(on_click, key))
        card.setFixedHeight(90)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(14, 10, 14, 10)
        card_layout.setSpacing(2)
        for text, cls in ((label, "body-strong"), (desc, "caption")):
            card_label = BloqueTexto(text, variant=cls)
            card_label.setWordWrap(cls == "caption")
            card_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
            card_layout.addWidget(card_label)
        registry[key] = card
        return card

    def _crear_navegacion(self, back_page: int, next_page: int) -> QHBoxLayout:
        nav_layout = QHBoxLayout()
        nav_layout.setSpacing(12)
        back_btn = Boton("Atrás", padding="24,8,24,8")
        back_btn.clicked.connect(lambda: self._ir_a_pagina(back_page))
        nav_layout.addWidget(back_btn)
        nav_layout.addStretch()
        next_btn = Boton("Siguiente", variant="accent", padding="24,8,24,8")
        next_btn.clicked.connect(lambda: self._ir_a_pagina(next_page))
        nav_layout.addWidget(next_btn)
        return nav_layout

    @staticmethod
    def _crear_enlace(text: str, on_click: Callable[[], object]) -> Enlace:
        link = Enlace(text)
        link.clicked.connect(on_click)
        return link

    def _crear_fila_interruptor(self, title: str, desc: str, option_key: str, checked: bool = True) -> Tarjeta:
        row_frame = Tarjeta()
        row_layout = QHBoxLayout(row_frame)
        row_layout.setContentsMargins(16, 14, 16, 14)
        row_layout.setSpacing(12)
        text_layout = QVBoxLayout()
        text_layout.setSpacing(2)
        title_label = BloqueTexto(title, variant="body-strong")
        text_layout.addWidget(title_label)
        desc_label = BloqueTexto(desc, variant="caption")
        text_layout.addWidget(desc_label)
        row_layout.addLayout(text_layout)
        row_layout.addStretch()
        toggle = InterruptorConEtiqueta(on_text="Activado", off_text="Desactivado", checked=checked)

        def on_toggled(checked: bool) -> None:
            self._option_selected[option_key] = checked

        toggle.toggled.connect(on_toggled)
        row_layout.addWidget(toggle)
        return row_frame

    def _crear_fila_opcion(self, title: str, desc: str, widget: QWidget) -> Tarjeta:
        row_frame = Tarjeta()
        row_layout = QHBoxLayout(row_frame)
        row_layout.setContentsMargins(16, 14, 16, 14)
        row_layout.setSpacing(12)
        text_layout = QVBoxLayout()
        text_layout.setSpacing(2)
        title_label = BloqueTexto(title, variant="body-strong")
        text_layout.addWidget(title_label)
        desc_label = BloqueTexto(desc, variant="caption")
        text_layout.addWidget(desc_label)
        row_layout.addLayout(text_layout)
        row_layout.addStretch()
        row_layout.addWidget(widget)
        return row_frame

    def _mostrar_dialogo(
        self,
        title: str,
        content: str,
        primary_text: str = "",
        close_text: str = "Aceptar",
        default: BotonDialogoContenido = BotonDialogoContenido.CLOSE,
    ) -> DialogoContenido:
        return DialogoContenido(
            parent=self,
            title=title,
            content=content,
            primary_button_text=primary_text,
            close_button_text=close_text,
            default_button=default,
        )

    def _seleccionar_opcion(self, registry: dict[str, Tarjeta], key: str) -> None:
        for card_key, card in registry.items():
            card.establecer_seleccionado(card_key == key)

    def _crear_pagina_tarjetas(
        self,
        title: str,
        desc: str,
        entries: list[tuple[str, str, str]],
        cols: int,
        on_click: Callable[[str], object],
        registry: dict[str, Tarjeta],
        back_page: int,
        next_page: int,
        default: str | None = None,
    ) -> QWidget:
        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(40, 28, 40, 20)
        page_layout.setSpacing(0)
        self._agregar_encabezado(page_layout, title, desc)
        grid = QGridLayout()
        grid.setSpacing(8)
        for col in range(cols):
            grid.setColumnStretch(col, 1)
        for idx, (key, label, card_desc) in enumerate(entries):
            grid.addWidget(self._crear_tarjeta(key, label, card_desc, on_click, registry), idx // cols, idx % cols)
        page_layout.addLayout(grid)
        if default is not None:
            on_click(default)
        page_layout.addStretch()
        page_layout.addLayout(self._crear_navegacion(back_page, next_page))
        return page

    def _pagina_bienvenida(self) -> QWidget:
        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(48, 40, 48, 24)
        page_layout.setSpacing(0)
        page_layout.addStretch(2)
        icon_label = QLabel()
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        if not self._app_icon.isNull():
            icon_label.setPixmap(self._app_icon.pixmap(128, 128))
        page_layout.addWidget(icon_label)
        page_layout.addSpacing(16)
        title_label = BloqueTexto(f"Welcome to {APP_NAME}", variant="title")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        page_layout.addWidget(title_label)
        page_layout.addSpacing(16)
        subtitle_label = BloqueTexto(
            "Vamos a configurar tu barra. Ya incluye algunos widgets esenciales.\nMás adelante podrás personalizarla en el archivo de configuración.",
            variant="body-secondary",
        )
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setWordWrap(True)
        page_layout.addWidget(subtitle_label)
        page_layout.addStretch(3)
        buttons_layout = QVBoxLayout()
        buttons_layout.setSpacing(12)
        buttons_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        start_btn = Boton("Empezar", variant="accent", padding="32,12,32,12", font_size=16)
        start_btn.clicked.connect(lambda: self._ir_a_pagina(1))
        buttons_layout.addWidget(start_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        buttons_layout.addWidget(
            self._crear_enlace("Omitir y crear una configuración mínima", self._al_omitir), alignment=Qt.AlignmentFlag.AlignCenter
        )
        page_layout.addLayout(buttons_layout)
        page_layout.addSpacing(8)
        return page

    def _pagina_fuentes(self) -> QWidget:
        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(40, 28, 40, 20)
        page_layout.setSpacing(0)
        self._agregar_encabezado(
            page_layout,
            "Fuentes e iconos",
            "YASB necesita fuentes específicas para la barra y los iconos de la interfaz. Las fuentes que falten se descargarán e instalarán para tu cuenta.",
            spacing=16,
        )

        self._font_results_container = QWidget()
        self._font_results_container.setVisible(False)
        results_layout = QVBoxLayout(self._font_results_container)
        results_layout.setContentsMargins(0, 0, 0, 0)
        results_layout.setSpacing(8)
        for font in REQUIRED_FONTS:
            row = Tarjeta()
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(16, 14, 16, 14)
            row_layout.setSpacing(12)
            text_layout = QVBoxLayout()
            text_layout.setSpacing(2)
            title_label = BloqueTexto(font["label"], variant="body-strong")
            text_layout.addWidget(title_label)
            desc = (
                "Fuente para la barra con más de 10 000 iconos de colecciones populares"
                if "Nerd" in font["label"]
                else "Fuente de iconos del sistema para los elementos de la interfaz"
            )
            desc_label = BloqueTexto(desc, variant="caption")
            text_layout.addWidget(desc_label)
            row_layout.addLayout(text_layout)
            row_layout.addStretch()
            status_label = BloqueTexto("", variant="caption")
            self._font_status_labels[font["label"]] = status_label
            row_layout.addWidget(status_label)
            results_layout.addWidget(row)
        page_layout.addWidget(self._font_results_container)
        page_layout.addSpacing(16)

        spinner_row = QHBoxLayout()
        spinner_row.setAlignment(Qt.AlignmentFlag.AlignCenter)
        spinner_row.setSpacing(8)
        self._font_spinner = CargadorCircular(size=20, color=obtener_tokens()["text_secondary"], pen_width=2)
        self._font_spinner.setVisible(False)
        spinner_row.addWidget(self._font_spinner)
        self._font_status = BloqueTexto("", variant="caption")
        self._font_status.setFixedHeight(20)
        spinner_row.addWidget(self._font_status)
        page_layout.addLayout(spinner_row)
        page_layout.addStretch(1)

        nav_layout = QHBoxLayout()
        nav_layout.setSpacing(12)
        self._font_back_btn = Boton("Atrás", padding="24,8,24,8")
        self._font_back_btn.clicked.connect(lambda: self._ir_a_pagina(0))
        nav_layout.addWidget(self._font_back_btn)
        nav_layout.addStretch()
        self._font_install_btn = Boton("Instalar", variant="accent", padding="24,8,24,8")
        self._font_install_btn.setVisible(False)
        self._font_install_btn.clicked.connect(self._al_pulsar_instalar_fuentes)
        nav_layout.addWidget(self._font_install_btn)
        self._font_next = Boton("Siguiente", variant="accent", padding="24,8,24,8")
        self._font_next.setEnabled(False)
        self._font_next.clicked.connect(lambda: self._ir_a_pagina(2))
        nav_layout.addWidget(self._font_next)
        page_layout.addLayout(nav_layout)
        return page

    def _pagina_gestor_ventanas(self) -> QWidget:
        entries = [*GRUPOS_GESTORES_VENTANAS, ("none", "Omitir", "No uso un gestor de ventanas en mosaico")]

        def on_wm(wm_key: str) -> None:
            self._selected_wm = wm_key
            self._seleccionar_opcion(self._wm_cards, wm_key)

        return self._crear_pagina_tarjetas(
            "Gestor de ventanas en mosaico",
            "Un gestor de ventanas en mosaico organiza automáticamente las ventanas.\nYASB puede mostrar espacios de trabajo y controles de Komorebi y GlazeWM. Si no usas ninguno, elige Omitir.",
            entries,
            2,
            on_wm,
            self._wm_cards,
            1,
            3,
            default="none",
        )

    def _pagina_widgets_opcionales(self) -> QWidget:
        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(40, 28, 40, 20)
        page_layout.setSpacing(0)
        self._agregar_encabezado(
            page_layout,
            "Widgets opcionales",
            "Elige widgets adicionales para la barra. Los widgets esenciales ya están incluidos.",
        )
        grid = QGridLayout()
        grid.setSpacing(8)
        cols = 3
        for col in range(cols):
            grid.setColumnStretch(col, 1)
        entries = list(GRUPOS_OPCIONALES)
        on_click = self._alternar_seleccion
        for idx, (key, label, card_desc) in enumerate(entries):
            grid.addWidget(self._crear_tarjeta(key, label, card_desc, on_click, self._feature_cards), idx // cols, idx % cols)
        page_layout.addLayout(grid)
        page_layout.addSpacing(12)
        page_layout.addWidget(
            BarraInformacion(
                "",
                "Quick Launch está configurado para mostrarse al pulsar <b>Alt+Espacio</b>.",
                GravedadBarraInformacion.INFORMATIONAL,
            )
        )
        page_layout.addStretch()
        page_layout.addLayout(self._crear_navegacion(2, 4))
        return page

    def _alternar_seleccion(self, key: str) -> None:
        self._feature_selected[key] = not self._feature_selected[key]
        self._feature_cards[key].establecer_seleccionado(self._feature_selected[key])

    def _pagina_opciones_barra(self) -> QWidget:
        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(40, 28, 40, 20)
        page_layout.setSpacing(0)
        self._agregar_encabezado(
            page_layout, "Display & Effects", "Elige en qué pantalla se mostrará la barra y configura los efectos visuales."
        )

        screen_dd = ListaDesplegable(items=[("*", "Todas las pantallas"), ("primary", "Principal")])
        screen_dd.establecer_actual("*")

        def on_screen(key: str) -> None:
            self._screen_selected = key

        screen_dd.currentChanged.connect(on_screen)

        page_layout.addWidget(
            self._crear_fila_opcion(
                "Mostrar la barra en",
                "Selecciona el monitor que mostrará la barra",
                screen_dd,
            )
        )

        page_layout.addSpacing(4)
        style_dd = ListaDesplegable(items=[("floating", "Flotante"), ("taskbar", "Barra de tareas")])
        style_dd.establecer_actual("floating")

        def on_style(key: str) -> None:
            self._bar_style = key

        style_dd.currentChanged.connect(on_style)
        page_layout.addWidget(
            self._crear_fila_opcion(
                "Estilo de la barra",
                "El estilo flotante deja espacio alrededor de la barra; el estilo de barra de tareas la ajusta al borde.",
                style_dd,
            )
        )

        page_layout.addSpacing(4)
        page_layout.addWidget(
            self._crear_fila_interruptor(
                "Activar el desenfoque", "Aplica desenfoque al fondo de la barra.", "blur", checked=True
            )
        )

        page_layout.addSpacing(4)
        opacity_slider = Deslizador(minimum=0, maximum=100, value=self._bar_opacity, suffix="%")

        def on_opacity(value: int) -> None:
            self._bar_opacity = value

        opacity_slider.valueChanged.connect(on_opacity)
        page_layout.addWidget(
            self._crear_fila_opcion(
                "Opacidad de la barra",
                "Define la opacidad del fondo de la barra.",
                opacity_slider,
            )
        )

        page_layout.addStretch()
        page_layout.addLayout(self._crear_navegacion(3, 5))
        return page

    def _pagina_resumen(self) -> QWidget:
        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(48, 40, 48, 24)
        page_layout.setSpacing(0)
        page_layout.addStretch(2)
        title_label = BloqueTexto("¡Todo listo!", variant="title")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        page_layout.addWidget(title_label)
        page_layout.addSpacing(12)
        tip_label = BloqueTexto(
            "Consulta la documentación para aprender a personalizar y dar estilo a YASB.", variant="caption"
        )
        tip_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tip_label.setWordWrap(True)
        page_layout.addWidget(tip_label)
        page_layout.addSpacing(8)
        links_layout = QHBoxLayout()
        links_layout.setSpacing(8)
        links_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        links_layout.addWidget(self._crear_enlace("Guías de NineYASB", lambda: QDesktopServices.openUrl(QUrl(GITHUB_DOCS_URL))))
        links_layout.addWidget(self._crear_enlace("Documentación", lambda: QDesktopServices.openUrl(QUrl(WEBSITE_DOCS_URL))))
        page_layout.addLayout(links_layout)
        page_layout.addStretch(3)
        start_btn = Boton("Iniciar YASB", variant="accent", padding="32,12,32,12", font_size=16)
        start_btn.clicked.connect(self._al_crear_configuracion)
        page_layout.addWidget(start_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        page_layout.addSpacing(12)
        page_layout.addWidget(self._crear_enlace("Atrás", lambda: self._ir_a_pagina(4)), alignment=Qt.AlignmentFlag.AlignCenter)
        page_layout.addSpacing(8)
        return page

    def _al_cambiar_pagina(self, index: int) -> None:
        if index != 1:
            return
        if self._font_state == _FontState.DONE:
            return
        if self._font_state == _FontState.IDLE:
            self._iniciar_comprobacion_fuentes()

    def _iniciar_comprobacion_fuentes(self) -> None:
        self._font_state = _FontState.CHECKING
        self._font_spinner.setVisible(True)
        self._font_status.setText("Comprobando requisitos…")
        self._font_check_worker = FontCheckWorker()
        self._font_check_worker.finished.connect(self._al_finalizar_comprobacion_fuentes)
        self._font_check_worker.start()

    def _al_finalizar_comprobacion_fuentes(self, results: dict[str, bool]) -> None:
        self._font_spinner.setVisible(False)
        self._font_status.setText("")
        self._font_check_worker = None

        self._fonts_missing = {}
        all_installed = True
        for font in REQUIRED_FONTS:
            label = font["label"]
            installed = results.get(label, False)
            self._fonts_missing[label] = not installed
            status = self._font_status_labels.get(label)
            if status:
                if installed:
                    status.setText("Instalada")
                else:
                    status.setText("Se instalará")
                    all_installed = False

        self._font_results_container.setVisible(True)

        if all_installed:
            self._font_state = _FontState.DONE
            self._font_next.setEnabled(True)
            self._font_install_btn.setVisible(False)
        else:
            self._font_state = _FontState.IDLE
            self._font_install_btn.setVisible(True)
            self._font_next.setEnabled(False)

    def _al_pulsar_instalar_fuentes(self) -> None:
        if self._font_state == _FontState.INSTALLING:
            return
        install_nerd = self._fonts_missing.get("JetBrains Mono Nerd Font", False)
        install_segoe = self._fonts_missing.get("Segoe Fluent Icons", False)
        if not install_nerd and not install_segoe:
            self._font_state = _FontState.DONE
            self._font_next.setEnabled(True)
            self._font_install_btn.setVisible(False)
            return
        self._font_state = _FontState.INSTALLING
        self._font_install_btn.setEnabled(False)
        self._font_back_btn.setEnabled(False)
        self._font_spinner.setVisible(True)
        self._font_status.setText("")
        self._font_worker = FontInstallWorker(install_nerd=install_nerd, install_segoe=install_segoe)
        self._font_worker.progress.connect(self._font_status.setText)
        self._font_worker.finished.connect(self._al_finalizar_instalacion_fuentes)
        self._font_worker.start()

    def _al_finalizar_instalacion_fuentes(self, success: bool, msg: str, paths: list[str]) -> None:
        self._font_spinner.setVisible(False)
        self._font_back_btn.setEnabled(True)
        self._font_install_btn.setEnabled(True)
        if success:
            self._font_state = _FontState.DONE
            self._font_install_btn.setVisible(False)
            self._font_next.setEnabled(True)
            self._font_status.setText("")
            for status_lbl in self._font_status_labels.values():
                status_lbl.setText("Instalada")
            self._ir_a_pagina(2)
        else:
            self._font_state = _FontState.IDLE
            self._font_status.setText("")
            dlg = self._mostrar_dialogo(
                "Error al instalar las fuentes",
                f"{msg}\n\nYou can retry.",
                primary_text="Reintentar",
                close_text="Aceptar",
                default=BotonDialogoContenido.PRIMARY,
            )
            dlg.primary_button_click.connect(self._al_pulsar_instalar_fuentes)
            dlg.show_dialog()

    def _finalizar_animacion(self) -> None:
        if self._anim_group is not None:
            self._anim_group.stop()
            for i in range(self._stack.count()):
                w = self._stack.widget(i)
                if w is not None:
                    w.move(0, 0)
                    w.setGraphicsEffect(None)
            self._stack.setCurrentIndex(self._anim_target)
            self._anim_group = None

    def _ir_a_pagina(self, index: int) -> None:
        self._finalizar_animacion()
        current_idx = self._stack.currentIndex()
        current_page = self._stack.currentWidget()
        target_page = self._stack.widget(index)
        if current_page is not None and target_page is not None and current_page is not target_page:
            offset = 200 if index > current_idx else -200
            self._stack.setCurrentIndex(index)
            target_page.setGeometry(current_page.geometry())
            target_page.move(offset, 0)
            fade_effect = QGraphicsOpacityEffect(target_page)
            fade_effect.setOpacity(0.0)
            target_page.setGraphicsEffect(fade_effect)
            target_page.show()
            self._anim_target = index
            self._anim_group = QParallelAnimationGroup(self)
            # Fade in
            fade_anim = QPropertyAnimation(fade_effect, b"opacity")
            fade_anim.setDuration(300)
            fade_anim.setStartValue(0.0)
            fade_anim.setEndValue(1.0)
            fade_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
            self._anim_group.addAnimation(fade_anim)
            # Slide in horizontally
            slide_anim = QPropertyAnimation(target_page, b"pos")
            slide_anim.setDuration(300)
            slide_anim.setStartValue(QPoint(offset, 0))
            slide_anim.setEndValue(QPoint(0, 0))
            slide_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
            self._anim_group.addAnimation(slide_anim)
            self._anim_group.finished.connect(self._al_finalizar_animacion)
            self._anim_group.start()
        self._actualizar_indicadores(index)

    def _al_finalizar_animacion(self) -> None:
        if self._anim_group is None:
            return
        for i in range(self._stack.count()):
            w = self._stack.widget(i)
            if w is not None:
                w.move(0, 0)
                w.setGraphicsEffect(None)
        self._stack.setCurrentIndex(self._anim_target)
        self._anim_group.deleteLater()
        self._anim_group = None

    def _actualizar_indicadores(self, current: int) -> None:
        self._step_indicator.establecer_paso(current)

    def _recopilar_selecciones(self) -> list[str]:
        groups = ["base"]
        if self._selected_wm != "none" and self._selected_wm in {k for k, *_ in GRUPOS_GESTORES_VENTANAS}:
            groups.append(self._selected_wm)
        groups.extend(k for k, v in self._feature_selected.items() if v)
        return groups

    def _escribir_configuracion(
        self,
        groups: list[str] | None = None,
        overrides: dict[str, Any] | None = None,
    ) -> None:
        if not path.isdir(DEFAULT_CONFIG_DIRECTORY):
            makedirs(DEFAULT_CONFIG_DIRECTORY)
        with open(RUTA_CONFIGURACION_USUARIO, "w", encoding="utf-8") as f:
            f.write(construir_configuracion(groups, overrides))
        logging.info("Archivo de configuración creado en %s", RUTA_CONFIGURACION_USUARIO)
        with open(RUTA_ESTILOS_USUARIO, "w", encoding="utf-8") as f:
            f.write(
                construir_estilos(
                    groups,
                    bar_opacity=(overrides or {}).get("bar_opacity", 100),
                    bar_style=(overrides or {}).get("bar_style", "taskbar"),
                )
            )
        logging.info("Archivo de estilos creado en %s", RUTA_ESTILOS_USUARIO)

    def _al_omitir(self) -> None:
        if self._intentar_escribir_configuracion(None):
            self._result_code = RESULT_SKIP
            self.accept()

    def _al_crear_configuracion(self) -> None:
        groups = self._recopilar_selecciones()
        overrides: dict[str, Any] = {
            "screens": [self._screen_selected],
            "bar_style": self._bar_style,
            "blur_enabled": self._option_selected["blur"],
            "bar_opacity": self._bar_opacity,
        }
        if self._intentar_escribir_configuracion(groups, overrides):
            self._result_code = RESULT_CREATED
            self.accept()

    def _intentar_escribir_configuracion(
        self,
        groups: list[str] | None = None,
        overrides: dict[str, Any] | None = None,
    ) -> bool:
        try:
            self._escribir_configuracion(groups, overrides)
            return True
        except Exception as exc:
            self._mostrar_dialogo(
                "Error de configuración",
                f"Failed to save configuration:\n{exc}",
            ).show_dialog()
            return False

    @property
    def result_code(self) -> int:
        return self._result_code

    @override
    def closeEvent(self, a0: QCloseEvent | None) -> None:
        if self._font_check_worker is not None and self._font_check_worker.isRunning():
            self._font_check_worker.finished.disconnect()
        if self._font_worker is not None and self._font_worker.isRunning():
            self._font_worker.progress.disconnect()
            self._font_worker.finished.disconnect()
            self._font_worker.request_stop()
        if self._result_code == RESULT_CANCELLED:
            self.reject()
        super().closeEvent(a0)
