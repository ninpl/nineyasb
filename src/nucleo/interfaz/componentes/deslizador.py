from collections.abc import Callable
from typing import Any, override

import PyQt6.QtCore as QtCore
from PyQt6.QtCore import QEasingCurve, QEvent, QPropertyAnimation, QRectF, Qt, pyqtSignal
from PyQt6.QtGui import QColor, QEnterEvent, QFont, QMouseEvent, QPainter, QPaintEvent, QPen, QWheelEvent
from PyQt6.QtWidgets import QApplication, QSizePolicy, QWidget

from nucleo.interfaz.tema import FAMILIAS_FUENTE, obtener_tokens, clave_tema

# pyqtProperty exists at runtime but is missing from the PyQt6 type stubs
pyqtProperty: Callable[..., Any] = getattr(QtCore, "pyqtProperty")

TRACK_H = 4
THUMB_RADIUS = 6
THUMB_OUTER_RADIUS = 10
_DURATION = 120


def _resolver_color(t: dict[str, str], key: str) -> QColor:
    return QColor(t[key])


class Deslizador(QWidget):
    """Deslizador horizontal con una etiqueta numérica."""

    valueChanged = pyqtSignal(int)
    labelClicked = pyqtSignal()

    def __init__(
        self,
        minimum: int = 0,
        maximum: int = 100,
        value: int = 50,
        suffix: str = "%",
        step: int = 1,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self._min = minimum
        self._max = maximum
        self._value = max(minimum, min(maximum, value))
        self._suffix = suffix
        self._step = max(1, int(step))
        self._dragging = False
        self._hover = False

        self._clave_tema = clave_tema()
        tokens = obtener_tokens()
        self._construir_colores(tokens)

        self._thumb_scale = 1.0

        self.setFixedHeight(THUMB_OUTER_RADIUS * 2 + 4)
        self.setMinimumWidth(140)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.WheelFocus)

        self._font = QFont()
        self._font.setFamilies(list(FAMILIAS_FUENTE))
        self._font.setPixelSize(12)

        self._anim_scale = QPropertyAnimation(self, b"thumb_scale")
        self._anim_scale.setDuration(_DURATION)
        self._anim_scale.setEasingCurve(QEasingCurve.Type.OutQuad)

        app = QApplication.instance()
        if app:
            app.paletteChanged.connect(self._al_cambiar_tema)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]

    def _construir_colores(self, t: dict[str, str]) -> None:
        self._accent = _resolver_color(t, "accent_fill_default")
        self._track_bg = _resolver_color(t, "control_strong_stroke_default")
        self._thumb_border = _resolver_color(t, "control_strong_stroke_default")
        self._thumb_fill = _resolver_color(t, "accent_fill_default")
        self._text_color = _resolver_color(t, "text_primary")

    def _al_cambiar_tema(self) -> None:
        key = clave_tema()
        if key == self._clave_tema:
            return
        self._clave_tema = key
        self._construir_colores(obtener_tokens())
        self.update()

    # Propiedades.

    def _obtener_escala_pomo(self) -> float:
        return self._thumb_scale

    def _establecer_escala_pomo(self, v: float) -> None:
        self._thumb_scale = v
        self.update()

    thumb_scale: float = pyqtProperty(float, _obtener_escala_pomo, _establecer_escala_pomo)

    def value(self) -> int:
        return self._value

    def establecer_valor(self, v: int) -> None:
        v = max(self._min, min(self._max, v))
        if v != self._value:
            self._value = v
            self.valueChanged.emit(v)
            self.update()

    def set_value(self, v: int) -> None:
        """Alias de compatibilidad para establecer_valor."""
        self.establecer_valor(v)

    # Cálculos geométricos

    def _ancho_etiqueta(self) -> int:
        return 38

    def _rectangulo_guia(self) -> tuple[float, float, float, float]:
        lw = self._ancho_etiqueta()
        x = lw + 4 + THUMB_OUTER_RADIUS
        y = self.height() / 2 - TRACK_H / 2
        w = self.width() - x - THUMB_OUTER_RADIUS
        return x, y, w, TRACK_H

    def _proporcion(self) -> float:
        rng = self._max - self._min
        return (self._value - self._min) / rng if rng > 0 else 0.0

    def _centro_x_pomo(self) -> float:
        x, _, w, _ = self._rectangulo_guia()
        return x + self._proporcion() * w

    def _valor_desde_x(self, px: float) -> int:
        x, _, w, _ = self._rectangulo_guia()
        ratio = max(0.0, min(1.0, (px - x) / w)) if w > 0 else 0.0
        return round(self._min + ratio * (self._max - self._min))

    @override
    def mousePressEvent(self, a0: QMouseEvent | None) -> None:
        if a0 is not None and a0.button() == Qt.MouseButton.LeftButton:
            tx, _, _, _ = self._rectangulo_guia()
            if a0.position().x() < tx - THUMB_OUTER_RADIUS:
                self.labelClicked.emit()
                return
            self._dragging = True
            self.establecer_valor(self._valor_desde_x(a0.position().x()))
            self._animar_pomo(0.7)

    @override
    def mouseMoveEvent(self, a0: QMouseEvent | None) -> None:
        if self._dragging and a0 is not None:
            self.establecer_valor(self._valor_desde_x(a0.position().x()))

    @override
    def mouseReleaseEvent(self, a0: QMouseEvent | None) -> None:
        if a0 is not None and a0.button() == Qt.MouseButton.LeftButton and self._dragging:
            self._dragging = False
            self._animar_pomo(1.0)

    @override
    def wheelEvent(self, a0: QWheelEvent | None) -> None:
        if a0 is None:
            return
        dy = a0.angleDelta().y()
        if dy == 0:
            dy = a0.angleDelta().x()
        if dy == 0:
            a0.ignore()
            return
        notches = dy // 120
        if notches == 0:
            notches = 1 if dy > 0 else -1
        self.establecer_valor(self._value + notches * self._step)
        a0.accept()

    @override
    def enterEvent(self, event: QEnterEvent | None) -> None:
        self._hover = True
        self.update()

    @override
    def leaveEvent(self, a0: QEvent | None) -> None:
        self._hover = False
        self.update()

    def _animar_pomo(self, target: float) -> None:
        self._anim_scale.stop()
        self._anim_scale.setStartValue(self._thumb_scale)
        self._anim_scale.setEndValue(target)
        self._anim_scale.start()

    @override
    def paintEvent(self, a0: QPaintEvent | None) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)

        tx, ty, tw, th = self._rectangulo_guia()
        cx = self._centro_x_pomo()
        cy = self.height() / 2.0

        # Guía inactiva (fondo).
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(self._track_bg)
        track_rect = QRectF(tx, ty, tw, th)
        p.drawRoundedRect(track_rect, th / 2, th / 2)

        # Guía activa (tramo rellenado).
        if cx > tx:
            p.setBrush(self._accent)
            active_rect = QRectF(tx, ty, cx - tx, th)
            p.drawRoundedRect(active_rect, th / 2, th / 2)

        # Círculo exterior del pomo.
        r = THUMB_OUTER_RADIUS * self._thumb_scale
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(80, 80, 80, 200) if self._clave_tema == "dark" else QColor(255, 255, 255, 200))
        p.drawEllipse(QRectF(cx - r, cy - r, r * 2, r * 2))

        # Borde del pomo.
        p.setPen(QPen(QColor(0, 0, 0, 20), 1.0))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawEllipse(QRectF(cx - r, cy - r, r * 2, r * 2))

        # Círculo interior del pomo.
        ir = THUMB_RADIUS * self._thumb_scale
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(self._thumb_fill)
        p.drawEllipse(QRectF(cx - ir, cy - ir, ir * 2, ir * 2))

        # Etiqueta del valor.
        lw = self._ancho_etiqueta()
        p.setFont(self._font)
        p.setPen(self._text_color)
        label_rect = QRectF(0, 0, lw, self.height())
        p.drawText(
            label_rect, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight, f"{self._value}{self._suffix}"
        )

        p.end()
