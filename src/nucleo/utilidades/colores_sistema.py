import logging
import os

import winrt.windows.ui.viewmanagement as viewmanagement
from PyQt6.QtWidgets import QApplication

from ajustes import DEFAULT_CONFIG_DIRECTORY

logger = logging.getLogger("colores_sistema")


class ServicioColoresSistema:
    _instancia: ServicioColoresSistema | None = None

    @classmethod
    def iniciar_servicio(cls) -> None:
        if cls._instancia is None:
            cls._instancia = cls()
            cls._instancia.iniciar()

    @classmethod
    def detener_servicio(cls) -> None:
        if cls._instancia is not None:
            cls._instancia.detener()
            cls._instancia = None

    def __init__(self):
        self._ajustes_ui = viewmanagement.UISettings()
        self._token_cambio_color = None
        self._ruta_css = os.path.join(DEFAULT_CONFIG_DIRECTORY, "yasb_colors.css")

        self._colores_obtener: list[tuple[str, viewmanagement.UIColorType, str]] = []
        nombres_colores = [
            "ACCENT",
            "ACCENT_DARK1",
            "ACCENT_DARK2",
            "ACCENT_DARK3",
            "ACCENT_LIGHT1",
            "ACCENT_LIGHT2",
            "ACCENT_LIGHT3",
            "BACKGROUND",
            "FOREGROUND",
        ]

        for nombre in nombres_colores:
            try:
                valor_enum = getattr(viewmanagement.UIColorType, nombre)
                nombre_variable = f"--yasb-{nombre.lower().replace('_', '-')}"
                self._colores_obtener.append((nombre, valor_enum, nombre_variable))
            except AttributeError:
                logger.warning("El sistema operativo no admite el tipo de color %s", nombre)

        # Crea el archivo CSS al iniciar el servicio.
        self._generar_css()

    def iniciar(self):
        if self._token_cambio_color is None:
            self._token_cambio_color = self._ajustes_ui.add_color_values_changed(self._al_cambiar_valores_color)
            logger.info("Se inició el servicio de colores del sistema.")

            app_inst = QApplication.instance()
            if app_inst:
                app_inst.aboutToQuit.connect(self.detener)

    def detener(self):
        if self._token_cambio_color is not None:
            self._ajustes_ui.remove_color_values_changed(self._token_cambio_color)
            self._token_cambio_color = None
            logger.info("Se detuvo el servicio de colores del sistema.")

    def _al_cambiar_valores_color(self, sender: viewmanagement.UISettings | None, args: object) -> None:
        self._generar_css()

    def _generar_css(self):
        try:
            css_lines = [
                "/* Este archivo lo genera YASB automáticamente. */",
                "/* Importa este archivo desde styles.css. */",
                ":root {",
            ]

            for nombre, valor_enum, nombre_variable in self._colores_obtener:
                try:
                    color = self._ajustes_ui.get_color_value(valor_enum)
                    css_lines.append(f"    {nombre_variable}: rgb({color.r}, {color.g}, {color.b});")
                    css_lines.append(f"    {nombre_variable}-rgb: {color.r}, {color.g}, {color.b};")
                except Exception as e:
                    logger.warning("No se pudo obtener el color del sistema %s: %s", nombre, e)

            css_lines.append("}")

            with open(self._ruta_css, "w", encoding="utf-8") as f:
                f.write("\n".join(css_lines) + "\n")

        except Exception as e:
            logger.error("No se pudo generar el CSS de colores del sistema: %s", e)
