"""Diálogo con información de la aplicación y controles de actualización."""

from collections.abc import Callable
from functools import partial
from typing import TYPE_CHECKING, NotRequired, TypedDict

from PyQt6.QtCore import QObject, Qt, QTimer
from PyQt6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

from nucleo.interfaz.componentes.boton import Boton
from nucleo.interfaz.componentes.enlace import Enlace
from nucleo.interfaz.componentes.bloque_texto import BloqueTexto
from nucleo.interfaz.vistas.actualizador import BuscadorVersiones, InformacionLanzamiento, DialogoActualizacion
from nucleo.interfaz.vistas.base_vista import VistaBase
from nucleo.utilidades.objeto_qt import es_qobject_valido
from nucleo.utilidades.sistema import obtener_arquitectura
from nucleo.utilidades.ayuda_emergente import set_tooltip
from nucleo.utilidades.servicio_actualizacion import obtener_servicio_actualizaciones
from ajustes import (
    APP_NAME,
    BUILD_VERSION,
    GITHUB_THEME_URL,
    GITHUB_URL,
    RELEASE_CHANNEL,
)

ARCHITECTURE = obtener_arquitectura()

if TYPE_CHECKING:
    from nucleo.bandeja import Bandeja


class _UpdateButtonState(TypedDict):
    text: str
    enabled: bool
    attr: str
    tooltip: NotRequired[str]


class DialogoAcercaDe(VistaBase, QDialog):
    _STATE_CONFIG: dict[str, _UpdateButtonState] = {
        "idle": {"text": "Buscar actualizaciones", "enabled": True, "attr": "idle"},
        "checking": {"text": "Buscando actualizaciones", "enabled": False, "attr": "checking"},
        "available": {"text": "Nueva actualización disponible", "enabled": True, "attr": "available"},
        "unsupported": {
            "text": "Actualizaciones desactivadas",
            "enabled": False,
            "attr": "unsupported",
            "tooltip": "Las actualizaciones automáticas están desactivadas en esta compilación de PR."
            if RELEASE_CHANNEL.startswith("pr-")
            else "Instala YASB para habilitar las actualizaciones automáticas.",
        },
    }

    def __init__(self, tray_manager: Bandeja):
        parent_widget: QWidget | None = tray_manager if isinstance(tray_manager, QWidget) else None
        super().__init__(parent_widget)
        self._tray = tray_manager
        self._reset_timer = QTimer(self)
        self._reset_timer.setSingleShot(True)

        self._release_fetcher: BuscadorVersiones | None = None
        self._update_dialog: DialogoActualizacion | None = None

        update_service = obtener_servicio_actualizaciones()
        self._updates_supported = update_service.actualizaciones_compatibles()

        self._link_buttons: list[Enlace] = []
        self._secondary_buttons: list[Boton] = []

        self._construir_ventana()
        self._construir_interfaz()

        self._reset_timer.timeout.connect(lambda: self._aplicar_estado("idle"))
        self._aplicar_estado("idle")

    def _construir_ventana(self) -> None:
        self.setWindowTitle(f"About {APP_NAME}")
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)
        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint, True)
        self.setWindowFlag(Qt.WindowType.Window, True)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setMinimumSize(360, 480)
        self.construir_vista()
        self._window_icon = self.construir_icono_aplicacion()

    def _construir_interfaz(self) -> None:

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(0)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        icon_label = QLabel()
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        if not self._window_icon.isNull():
            icon_label.setPixmap(self._window_icon.pixmap(90, 90))
        layout.addWidget(icon_label)

        title_label = BloqueTexto("YASB Reborn", variant="title")
        title_label.setContentsMargins(0, 8, 0, 0)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title_label)

        arch_suffix = f" {ARCHITECTURE}" if ARCHITECTURE else ""
        version_label = BloqueTexto(f"Versión {BUILD_VERSION}{arch_suffix} ({RELEASE_CHANNEL})", variant="caption")
        version_label.setContentsMargins(0, 4, 0, 6)
        version_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(version_label)

        release_url = self._obtener_url_notas_version()
        release_label = "Ver detalles de la PR" if RELEASE_CHANNEL.startswith("pr-") else "Ver notas de la versión"
        release_note_btn = self._crear_boton_enlace(release_label, lambda: self._tray.abrir_en_navegador(release_url))
        layout.addWidget(release_note_btn, alignment=Qt.AlignmentFlag.AlignHCenter)

        links_container = QWidget()
        links_container.setContentsMargins(0, 32, 0, 0)
        links_layout = QHBoxLayout(links_container)
        links_layout.setContentsMargins(0, 0, 0, 0)
        links_layout.setSpacing(0)
        links_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        github_btn = self._crear_boton_enlace("GitHub", lambda: self._tray.abrir_en_navegador(GITHUB_URL))
        themes_btn = self._crear_boton_enlace("Temas", lambda: self._tray.abrir_en_navegador(GITHUB_THEME_URL))
        discord_btn = self._crear_boton_enlace(
            "Discord", lambda: self._tray.abrir_en_navegador("https://discord.gg/qkeunvBFgX")
        )
        links_layout.addWidget(github_btn)
        links_layout.addWidget(themes_btn)
        links_layout.addWidget(discord_btn)
        layout.addWidget(links_container)

        button_layout = QVBoxLayout()
        button_layout.setContentsMargins(0, 12, 0, 0)
        button_layout.setSpacing(8)
        button_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self._support_project_button = self._crear_boton_accion(
            "Apoyar el proyecto",
            lambda: self._tray.abrir_en_navegador("https://ko-fi.com/amnweb"),
        )
        self._contributors_button = self._crear_boton_accion(
            "Colaboradores",
            lambda: self._tray.abrir_en_navegador(f"{GITHUB_URL}/graphs/contributors"),
        )
        self._open_config_button = self._crear_boton_accion("Abrir configuración", self._tray.abrir_configuracion)
        idle_text = self._STATE_CONFIG["idle"]["text"]
        self._update_button = self._crear_boton_accion(idle_text, self._gestionar_clic_actualizacion)
        if not self._updates_supported:
            self._desactivar_actualizaciones()

        for button in (
            self._support_project_button,
            self._contributors_button,
            self._open_config_button,
            self._update_button,
        ):
            button.setMinimumWidth(180)
            button_layout.addWidget(button, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addLayout(button_layout)

    def _obtener_url_notas_version(self) -> str:
        if RELEASE_CHANNEL.startswith("pr-"):
            pr_part = RELEASE_CHANNEL.split("-", 1)[1] if "-" in RELEASE_CHANNEL else ""
            pr_number = pr_part.split("-", 1)[0]
            if pr_number.isdigit():
                return f"{GITHUB_URL}/pull/{pr_number}"
            return GITHUB_URL

        if RELEASE_CHANNEL.startswith("preview-"):
            return f"{GITHUB_URL}/releases/tag/preview"

        return f"{GITHUB_URL}/releases/tag/v{BUILD_VERSION}"

    def _crear_boton_enlace(self, text: str, callback: Callable[[], object]) -> Enlace:
        button = Enlace(text, font_size=13, font_weight="demibold")
        button.clicked.connect(callback)
        self._link_buttons.append(button)
        return button

    def _crear_boton_accion(self, text: str, callback: Callable[[], object]) -> Boton:
        button = Boton(text, font_size=12, font_weight="demibold")
        button.clicked.connect(callback)
        self._secondary_buttons.append(button)
        return button

    def _actualizar_estilo_boton_actualizacion(self) -> None:
        state = self._update_button.property("updateState") or "idle"
        self._update_button.establecer_variante("accent" if state == "available" else "default")

    def _aplicar_estado(
        self,
        state: str,
        *,
        release_info: InformacionLanzamiento | None = None,
        text_override: str | None = None,
        revert_after: int | None = None,
    ) -> None:
        if not es_qobject_valido(self._update_button):
            return
        if not self._updates_supported:
            self._reset_timer.stop()
            self._desactivar_actualizaciones()
            return
        self._reset_timer.stop()
        config = self._STATE_CONFIG[state]
        self._update_button.setProperty("updateState", state)
        self._update_button.setProperty("releaseInfo", release_info)
        self._update_button.setEnabled(config["enabled"])
        self._update_button.setProperty("state", config["attr"])
        if text_override:
            self._update_button.setText(text_override)
        else:
            self._update_button.setText(config["text"])
        self._actualizar_estilo_boton_actualizacion()
        if revert_after:
            self._reset_timer.start(revert_after)

    def _gestionar_actualizacion_disponible(self, release_info: InformacionLanzamiento, fetcher_ref: BuscadorVersiones | None = None) -> None:
        self._limpiar_comprobador(fetcher_ref)
        self._aplicar_estado("available", release_info=release_info)

    def _gestionar_version_actualizada(self, _message: str, fetcher_ref: BuscadorVersiones | None = None) -> None:
        self._limpiar_comprobador(fetcher_ref)
        self._aplicar_estado("idle", text_override="Ya tienes la última versión", revert_after=2400)

    def _gestionar_error_comprobacion(self, _message: str, fetcher_ref: BuscadorVersiones | None = None) -> None:
        self._limpiar_comprobador(fetcher_ref)
        self._aplicar_estado("idle", text_override="Error al buscar actualizaciones", revert_after=3200)

    def _limpiar_comprobador(self, fetcher_ref: BuscadorVersiones | None = None) -> None:
        if fetcher_ref is None or self._release_fetcher is fetcher_ref:
            self._release_fetcher = None

    def _iniciar_comprobacion_actualizaciones(self) -> None:
        if not self._updates_supported:
            return
        if not es_qobject_valido(self._update_button):
            return
        if self._release_fetcher and self._release_fetcher.isRunning():
            return
        self._aplicar_estado("checking")
        fetcher = BuscadorVersiones(BUILD_VERSION, self)
        self._release_fetcher = fetcher
        fetcher.update_available.connect(partial(self._gestionar_actualizacion_disponible, fetcher_ref=fetcher))
        fetcher.up_to_date.connect(partial(self._gestionar_version_actualizada, fetcher_ref=fetcher))
        fetcher.error.connect(partial(self._gestionar_error_comprobacion, fetcher_ref=fetcher))
        fetcher.finished.connect(partial(self._limpiar_comprobador, fetcher))
        fetcher.finished.connect(fetcher.deleteLater)
        fetcher.start()

    def _gestionar_clic_actualizacion(self) -> None:
        if not self._updates_supported:
            return
        if not es_qobject_valido(self._update_button):
            return
        state = self._update_button.property("updateState") or "idle"
        if state == "checking":
            return
        if state == "available":
            release_info = self._update_button.property("releaseInfo")
            if release_info:
                dialog = self._asegurar_dialogo_actualizacion(release_info)
                if dialog:
                    self.close()
                    return
            self._iniciar_comprobacion_actualizaciones()
            return
        self._aplicar_estado("idle")
        self._iniciar_comprobacion_actualizaciones()

    def _asegurar_dialogo_actualizacion(self, release_info: InformacionLanzamiento | None = None) -> DialogoActualizacion | None:
        dialog = self._update_dialog
        if es_qobject_valido(dialog):
            if release_info:
                try:
                    dialog.establecer_info_lanzamiento(release_info)
                except Exception:
                    pass
            dialog.presentar()
            return dialog

        dialog = DialogoActualizacion(None, release_info=release_info)
        self._update_dialog = dialog

        def _handle_finished(_result: int) -> None:
            if self._update_dialog is dialog:
                self._update_dialog = None

        def _handle_destroyed(_obj: QObject | None = None) -> None:
            self._limpiar_dialogo_actualizacion(dialog)

        dialog.finished.connect(_handle_finished)
        dialog.destroyed.connect(_handle_destroyed)
        dialog.presentar()
        return dialog

    def _limpiar_dialogo_actualizacion(self, dialog: DialogoActualizacion | None = None) -> None:
        if dialog is None or dialog is self._update_dialog:
            self._update_dialog = None

    def _desactivar_actualizaciones(self) -> None:
        if not es_qobject_valido(self._update_button):
            return
        config = self._STATE_CONFIG["unsupported"]
        self._update_button.setEnabled(False)
        self._update_button.setProperty("updateState", "unsupported")
        self._update_button.setProperty("releaseInfo", None)
        self._update_button.setProperty("state", config["attr"])
        self._update_button.setText(config["text"])
        set_tooltip(self._update_button, config.get("tooltip", ""), 0, position="top")
