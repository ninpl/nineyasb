"""Mezcla base para vistas principales: diálogos, ventanas y pantallas de inicio."""

import os
from typing import TYPE_CHECKING

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QWidget

from nucleo.interfaz.tema import obtener_tokens, es_modo_oscuro
from nucleo.utilidades.win32.backdrop import enable_mica, is_mica_supported, set_dark_mode
from ajustes import SCRIPT_PATH

if TYPE_CHECKING:
    _ViewHost = QWidget
else:
    _ViewHost = object


class VistaBase(_ViewHost):
    """Mezcla para cualquier subclase de QWidget que sea una ventana principal.

    Provides:
      - Mica backdrop setup with base stylesheet
      - Dark title bar on Windows 10 when in dark mode
      - Application icon
    """

    def construir_vista(self) -> bool:
        """
        Aplica el fondo Mica y la hoja de estilos base.
        Devuelve True si aplica Mica o False si el sistema no lo admite.
        """
        t = obtener_tokens()
        has_mica = is_mica_supported()
        bg = "transparent" if has_mica else t["solid_bg_base"]
        self.setStyleSheet(f"""
            QDialog, QMainWindow {{
                background-color: {bg};
            }}
            QLabel {{
                color: {t["text_primary"]};
            }}
            QFrame[class="layer"] {{
                background-color: {t["layer_default"]};
                border-radius: 8px;
            }}
            QFrame[class="layer-alt"] {{
                background-color: {t["layer_alt"]};
                border-radius: 8px;
            }}
        """)
        if not has_mica:
            # Aplica una barra de título oscura si el sistema usa el modo oscuro.
            if es_modo_oscuro():
                try:
                    set_dark_mode(int(self.winId()))
                except Exception:
                    pass
            return False
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        enable_mica(int(self.winId()))
        return True

    def construir_icono_aplicacion(self) -> QIcon:
        """Establece el icono compartido de la aplicación y lo devuelve."""
        icon_path = os.path.join(SCRIPT_PATH, "assets", "images", "app_icon.png")
        icon = QIcon(icon_path) if os.path.exists(icon_path) else QIcon()
        if not icon.isNull():
            self.setWindowIcon(icon)
        return icon
