from collections.abc import Callable
from typing import Any, override

import PyQt6.QtCore as QtCore
from PyQt6.QtCore import QEasingCurve, QEvent, QParallelAnimationGroup, QPropertyAnimation, Qt
from PyQt6.QtGui import QColor, QEnterEvent, QPainter, QPaintEvent, QPen
from PyQt6.QtWidgets import QApplication, QFrame, QWidget

from nucleo.interfaz.tema import obtener_tokens, clave_tema

# pyqtProperty exists at runtime but is missing from the PyQt6 type stubs
pyqtProperty: Callable[..., Any] = getattr(QtCore, "pyqtProperty")

_DURATION = 100
_RADIUS = 4.0
_PROPS = ("bg", "border")

# Token keys per visual state: (bg_key, border_key)
_TOKEN_MAP = {
    "normal": ("card_bg_default", "card_stroke_default"),
    "hover": ("card_bg_tertiary", "card_stroke_default"),
    "selected": ("accent_fill_default", "accent_fill_default"),
}


def _resolver_color(t: dict[str, str], key: str) -> QColor:
    return QColor(t[key])


class Tarjeta(QFrame):
    """Tarjeta with custom-painted background, border, and animated hover/selection.

    Args:
        parent: Parent widget.
        hover: Whether the card lights up under the cursor. Leave on for a card the user can
            click; turn it off for one that is only a container.
    """

    def __init__(self, parent: QWidget | None = None, hover: bool = True) -> None:
        super().__init__(parent)
        self._hover = hover
        self._selected = False
        self._clave_tema = clave_tema()
        self._construir_estados(obtener_tokens())
        self._aplicar_estado("normal")

        self._anim_group = QParallelAnimationGroup(self)
        for name in _PROPS:
            anim = QPropertyAnimation(self, name.encode())
            anim.setDuration(_DURATION)
            anim.setEasingCurve(QEasingCurve.Type.InOutCubic)
            setattr(self, f"_anim_{name}", anim)
            self._anim_group.addAnimation(anim)

        app = QApplication.instance()
        if app:
            app.paletteChanged.connect(self._al_cambiar_tema)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]

    def _construir_estados(self, t: dict[str, str]) -> None:
        self._states = {
            state: {"bg": _resolver_color(t, keys[0]), "border": _resolver_color(t, keys[1])} for state, keys in _TOKEN_MAP.items()
        }
        self._accent_fg = t["text_on_accent_primary"]

    def _aplicar_estado(self, state: str) -> None:
        target = self._states[state]
        self._bg = QColor(target["bg"])
        self._border = QColor(target["border"])

    def _estado_actual(self) -> str:
        return "selected" if self._selected else "normal"

    def _al_cambiar_tema(self) -> None:
        key = clave_tema()
        if key == self._clave_tema:
            return
        self._clave_tema = key
        self._construir_estados(obtener_tokens())
        self._anim_group.stop()
        self._aplicar_estado(self._estado_actual())
        self._actualizar_colores_hijos()
        self.update()

    # Animated properties
    def _obtener_fondo(self) -> QColor:
        return self._bg

    def _establecer_fondo(self, c: QColor) -> None:
        self._bg = c
        self.update()

    bg: QColor = pyqtProperty(QColor, _obtener_fondo, _establecer_fondo)

    def _obtener_borde(self) -> QColor:
        return self._border

    def _establecer_borde(self, c: QColor) -> None:
        self._border = c
        self.update()

    border: QColor = pyqtProperty(QColor, _obtener_borde, _establecer_borde)

    def _animar_hacia(self, state: str) -> None:
        target = self._states.get(state, self._states["normal"])
        self._anim_group.stop()
        for name in _PROPS:
            anim: QPropertyAnimation = getattr(self, f"_anim_{name}")
            anim.setStartValue(getattr(self, f"_{name}"))
            anim.setEndValue(target[name])
        self._anim_group.start()

    # Selection
    def establecer_seleccionado(self, selected: bool) -> None:
        self._selected = selected
        self._animar_hacia(self._estado_actual())
        self._actualizar_colores_hijos()

    def esta_seleccionado(self) -> bool:
        return self._selected

    def set_selected(self, selected: bool) -> None:
        self.establecer_seleccionado(selected)

    def is_selected(self) -> bool:
        return self.esta_seleccionado()

    def _actualizar_colores_hijos(self) -> None:
        from nucleo.interfaz.componentes.bloque_texto import BloqueTexto

        color = self._accent_fg if self._selected else None
        for label in self.findChildren(BloqueTexto):
            label.establecer_color_personalizado(color)

    @override
    def enterEvent(self, event: QEnterEvent | None) -> None:
        if self._hover and not self._selected:
            self._animar_hacia("hover")
        super().enterEvent(event)

    @override
    def leaveEvent(self, a0: QEvent | None) -> None:
        self._animar_hacia(self._estado_actual())
        super().leaveEvent(a0)

    @override
    def paintEvent(self, a0: QPaintEvent | None) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = self.rect().adjusted(1, 1, -1, -1).toRectF()
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(self._bg)
        p.drawRoundedRect(rect, _RADIUS, _RADIUS)
        p.setPen(QPen(self._border, 1.0))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawRoundedRect(rect, _RADIUS, _RADIUS)
        p.end()
