import logging
import os
import shutil
import subprocess
import threading
from collections.abc import Callable
from functools import partial

from PyQt6.QtCore import QSize, Qt, pyqtSignal
from PyQt6.QtGui import QColor, QIcon, QPainter, QPixmap
from PyQt6.QtWidgets import QSystemTrayIcon

from nucleo.administrador_barras import AdministradorBarras
from nucleo.interfaz.vistas.acerca_de import DialogoAcercaDe
from nucleo.utilidades.controlador import salir_aplicacion, reiniciar_aplicacion
from nucleo.utilidades.utilidades_shell import abrir_shell
from nucleo.utilidades.servicio_actualizacion import InformacionLanzamiento, registrar_callback_actualizacion
from nucleo.utilidades.win32.bindings.user32 import (
    AppendMenu,
    CreatePopupMenu,
    DestroyMenu,
    GetCursorPos,
    GetDesktopWindow,
    PostMessage,
    SetForegroundWindow,
    TrackPopupMenu,
)
from nucleo.utilidades.win32.bindings.uxtheme import AllowDarkModeForWindow, FlushMenuThemes, SetPreferredAppMode
from nucleo.utilidades.win32.constants import (
    MF_POPUP,
    MF_SEPARATOR,
    MF_STRING,
    TPM_LEFTALIGN,
    TPM_NONOTIFY,
    TPM_RETURNCMD,
    WM_NULL,
)
from nucleo.utilidades.win32.undocumented import PREFERRED_APP_MODE_ALLOW_DARK
from nucleo.utilidades.win32.utils import disable_autostart, enable_autostart, is_autostart_enabled
from ajustes import (
    APP_NAME,
    DEFAULT_CONFIG_DIRECTORY,
    GITHUB_DOCS_URL,
    SCRIPT_PATH,
)

EXE_PATH = os.path.join(SCRIPT_PATH, "yasb.exe")
THEME_EXE_PATH = os.path.join(SCRIPT_PATH, "yasb_themes.exe")
CLOUD_EXE_PATH = os.path.join(SCRIPT_PATH, "yasb_cloud.exe")
AUTOSTART_FILE = EXE_PATH if os.path.exists(EXE_PATH) else None


class Bandeja(QSystemTrayIcon):
    _update_signal = pyqtSignal(object)

    def __init__(self, bar_manager: AdministradorBarras):
        super().__init__()
        self._bar_manager = bar_manager
        self._icon = QIcon()
        self._update_available = False
        self._pending_release_info: InformacionLanzamiento | None = None
        self._cargar_favicon()
        self.setToolTip(APP_NAME)
        self._cargar_configuracion()
        self.activated.connect(self._al_activar_bandeja)
        self._update_signal.connect(self._actualizar_insignia_actualizacion)
        registrar_callback_actualizacion(self._update_signal.emit)

    def _al_activar_bandeja(self, reason: QSystemTrayIcon.ActivationReason):
        if reason == QSystemTrayIcon.ActivationReason.Context:
            self._mostrar_menu_contextual()

    def _cargar_configuracion(self):
        config = self._bar_manager.config
        self.komorebi_enabled = False
        self.glazewm_enabled = False

        if config and config.komorebi:
            self.komorebi_start = config.komorebi.start_command
            self.komorebi_stop = config.komorebi.stop_command
            self.komorebi_reload = config.komorebi.reload_command
            self.komorebi_enabled = any([self.komorebi_start, self.komorebi_stop, self.komorebi_reload])

        if config and config.glazewm:
            self.glazewm_start = config.glazewm.start_command
            self.glazewm_stop = config.glazewm.stop_command
            self.glazewm_reload = config.glazewm.reload_command
            self.glazewm_enabled = any([self.glazewm_start, self.glazewm_stop, self.glazewm_reload])

    def _cargar_favicon(self):
        # Get the current directory of the script
        self._icon.addFile(os.path.join(SCRIPT_PATH, "assets", "images", "app_icon.png"), QSize(48, 48))
        self.setIcon(self._icon)

    def _actualizar_insignia_actualizacion(self, release_info: InformacionLanzamiento | None = None):
        self._update_available = True
        self._pending_release_info = release_info
        base = QPixmap(os.path.join(SCRIPT_PATH, "assets", "images", "app_icon.png")).scaled(48, 48)
        painter = QPainter(base)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setBrush(QColor("#ef4747"))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(30, 0, 18, 18)
        painter.end()
        self.setIcon(QIcon(base))
        self.setToolTip("Update available")

    def _intentar_activar_menu_oscuro(self, hwnd: int):
        try:
            SetPreferredAppMode(PREFERRED_APP_MODE_ALLOW_DARK)
            AllowDarkModeForWindow(hwnd, True)
            FlushMenuThemes()
        except Exception:
            logging.debug("Native dark tray menu unavailable", exc_info=True)

    def _mostrar_menu_contextual(self):
        """Builds and shows the system tray context menu with dynamic options based on configuration and state."""
        hmenu = None
        selected_action = None
        try:
            hmenu = CreatePopupMenu()
            actions: dict[int, Callable[[], object]] = {}
            cmd_id = [1]

            def add_item(menu: int, label: str, action: Callable[[], object]) -> None:
                AppendMenu(menu, MF_STRING, cmd_id[0], label)
                actions[cmd_id[0]] = action
                cmd_id[0] += 1

            def add_sep(menu: int) -> None:
                AppendMenu(menu, MF_SEPARATOR, 0, "")

            if self._update_available:
                add_item(hmenu, "Actualización disponible", self._abrir_dialogo_actualizacion)
                add_sep(hmenu)

            add_item(hmenu, "Abrir configuración", self.abrir_configuracion)
            if os.path.exists(CLOUD_EXE_PATH):
                add_item(hmenu, "NineYASB Cloud", lambda: abrir_shell(CLOUD_EXE_PATH))
            if os.path.exists(THEME_EXE_PATH):
                add_item(hmenu, "Obtener temas", lambda: abrir_shell(THEME_EXE_PATH))
            add_item(hmenu, "Reiniciar NineYASB", self._reiniciar_aplicacion)
            add_sep(hmenu)

            if self.komorebi_enabled and self.gestor_ventanas_instalado("komorebi"):
                km_sub = CreatePopupMenu()
                if self.komorebi_start:
                    add_item(km_sub, "Iniciar Komorebi", partial(self._ejecutar_comando_gestor_ventanas, "Komorebi", self.komorebi_start))
                if self.komorebi_stop:
                    add_item(km_sub, "Detener Komorebi", partial(self._ejecutar_comando_gestor_ventanas, "Komorebi", self.komorebi_stop))
                if self.komorebi_reload:
                    add_item(km_sub, "Recargar Komorebi", partial(self._ejecutar_comando_gestor_ventanas, "Komorebi", self.komorebi_reload))
                AppendMenu(hmenu, MF_POPUP, km_sub, "Komorebi")
                add_sep(hmenu)

            if self.glazewm_enabled and self.gestor_ventanas_instalado("glazewm"):
                gw_sub = CreatePopupMenu()
                if self.glazewm_start:
                    add_item(gw_sub, "Iniciar GlazeWM", partial(self._ejecutar_comando_gestor_ventanas, "Glazewm", self.glazewm_start))
                if self.glazewm_stop:
                    add_item(gw_sub, "Detener GlazeWM", partial(self._ejecutar_comando_gestor_ventanas, "Glazewm", self.glazewm_stop))
                if self.glazewm_reload:
                    add_item(gw_sub, "Recargar GlazeWM", partial(self._ejecutar_comando_gestor_ventanas, "Glazewm", self.glazewm_reload))
                AppendMenu(hmenu, MF_POPUP, gw_sub, "GlazeWM")
                add_sep(hmenu)

            if AUTOSTART_FILE:
                if self._comprobar_inicio():
                    add_item(hmenu, "Desactivar inicio automático", self._desactivar_inicio)
                else:
                    add_item(hmenu, "Activar inicio automático", self._activar_inicio)

            add_item(hmenu, "Documentación", lambda: self.abrir_en_navegador(GITHUB_DOCS_URL))
            add_item(hmenu, "Acerca de", self._mostrar_dialogo_acerca_de)
            add_sep(hmenu)
            add_item(hmenu, "Salir", self._salir_aplicacion)

            bars = self._bar_manager.bars
            hwnd = int(bars[0].winId()) if bars else GetDesktopWindow()
            x, y = GetCursorPos()
            self._intentar_activar_menu_oscuro(hwnd)
            try:
                SetForegroundWindow(hwnd)
            except Exception:
                logging.debug("Failed to set tray menu owner as foreground window", exc_info=True)
            cmd = TrackPopupMenu(hmenu, TPM_LEFTALIGN | TPM_RETURNCMD | TPM_NONOTIFY, x, y, hwnd)
            selected_action = actions.get(cmd)
            try:
                PostMessage(hwnd, WM_NULL, 0, 0)
            except Exception:
                logging.debug("Failed to post tray menu cleanup message", exc_info=True)
        except Exception:
            logging.exception("Failed to show context menu")
        finally:
            if hmenu:
                DestroyMenu(hmenu)

        if selected_action:
            try:
                selected_action()
            except Exception:
                logging.exception("Tray menu action failed")

    def gestor_ventanas_instalado(self, wm: str) -> bool:
        try:
            wm_path = shutil.which(wm)
            return wm_path is not None
        except Exception as e:
            logging.error("Error checking %s installation: %s", wm, e)
            return False

    def _activar_inicio(self):
        if AUTOSTART_FILE:
            enable_autostart(APP_NAME, AUTOSTART_FILE)

    def _desactivar_inicio(self):
        disable_autostart(APP_NAME)

    def _comprobar_inicio(self) -> bool:
        return bool(is_autostart_enabled(APP_NAME))

    def abrir_configuracion(self):
        try:
            abrir_shell(DEFAULT_CONFIG_DIRECTORY)
        except Exception as e:
            logging.error("Failed to open config directory: %s", e)

    def _ejecutar_comando_gestor_ventanas(self, wm: str, command: str):
        def wm_command():
            try:
                subprocess.run(
                    command,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.DEVNULL,
                    shell=True,
                    creationflags=subprocess.CREATE_NO_WINDOW,
                )
            except Exception as e:
                logging.error("Failed to start %s: %s", wm, e)

        threading.Thread(target=wm_command).start()

    def _reiniciar_aplicacion(self):
        reiniciar_aplicacion("Reloading Application from tray...")

    def _salir_aplicacion(self):
        salir_aplicacion("Exiting Application from tray...")

    def abrir_en_navegador(self, url: str):
        try:
            abrir_shell(url)
        except Exception as e:
            logging.error("Failed to open browser: %s", e)

    def _mostrar_dialogo_acerca_de(self):
        dialog = DialogoAcercaDe(self)
        dialog.exec()

    def _abrir_dialogo_actualizacion(self):
        from nucleo.interfaz.vistas.actualizador import DialogoActualizacion

        dialog = DialogoActualizacion(release_info=self._pending_release_info)
        dialog.exec()
