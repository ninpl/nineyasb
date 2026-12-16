from typing import TypedDict

from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QApplication, QLabel, QWidget

from nucleo.interfaz.tema import FAMILIAS_FUENTE, obtener_tokens, clave_tema


class _VarianteTexto(TypedDict):
    size: int
    weight: QFont.Weight
    color: str


_VARIANTES: dict[str, _VarianteTexto] = {
    "title": {"size": 28, "weight": QFont.Weight.DemiBold, "color": "text_primary"},
    "title-large": {"size": 40, "weight": QFont.Weight.DemiBold, "color": "text_primary"},
    "subtitle": {"size": 20, "weight": QFont.Weight.DemiBold, "color": "text_primary"},
    "body": {"size": 14, "weight": QFont.Weight.Normal, "color": "text_primary"},
    "body-strong": {"size": 14, "weight": QFont.Weight.DemiBold, "color": "text_primary"},
    "body-secondary": {"size": 14, "weight": QFont.Weight.Normal, "color": "text_secondary"},
    "caption": {"size": 12, "weight": QFont.Weight.DemiBold, "color": "text_secondary"},
    "caption-strong": {"size": 12, "weight": QFont.Weight.DemiBold, "color": "text_primary"},
}


class BloqueTexto(QLabel):
    """Etiqueta con tipografía por variante y actualización según el tema."""

    def __init__(self, text: str = "", variant: str = "body", parent: QWidget | None = None) -> None:
        super().__init__(text, parent)
        cfg = _VARIANTES.get(variant, _VARIANTES["body"])
        font = QFont()
        font.setFamilies(list(FAMILIAS_FUENTE))
        font.setPixelSize(cfg["size"])
        font.setWeight(cfg["weight"])
        self.setFont(font)

        self._color_key = cfg["color"]
        self._override: str | None = None
        self._clave_tema = clave_tema()
        self._default_color = obtener_tokens()[self._color_key]
        self._aplicar_color()

        app = QApplication.instance()
        if app:
            app.paletteChanged.connect(self._al_cambiar_tema)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]

    def _aplicar_color(self) -> None:
        self.setStyleSheet(f"color:{self._override or self._default_color}")

    def _al_cambiar_tema(self) -> None:
        key = clave_tema()
        if key == self._clave_tema:
            return
        self._clave_tema = key
        self._default_color = obtener_tokens()[self._color_key]
        self._aplicar_color()

    def establecer_color_personalizado(self, color: str | None) -> None:
        self._override = color
        self._aplicar_color()

    def set_color_override(self, color: str | None) -> None:
        self.establecer_color_personalizado(color)

    def restablecer_color(self) -> None:
        self._override = None
        self._aplicar_color()

    def reset_color(self) -> None:
        self.restablecer_color()
