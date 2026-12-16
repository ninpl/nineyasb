import math
from typing import Literal, override

from PyQt6.QtCore import QEvent, QPointF, QRectF, Qt
from PyQt6.QtGui import (
    QBrush,
    QColor,
    QEnterEvent,
    QFocusEvent,
    QFont,
    QLinearGradient,
    QPainter,
    QPainterPath,
    QPaintEvent,
    QPen,
    QPixmap,
    QResizeEvent,
)
from PyQt6.QtSvg import QSvgRenderer
from PyQt6.QtWidgets import QAbstractButton, QApplication, QLineEdit, QWidget

from nucleo.interfaz.tema import FAMILIAS_FUENTE, obtener_tokens, clave_tema

_HEIGHT = 32
_RADIUS = 4.0
_PAD_LEFT = 10
_PAD_RIGHT = 6
_ICON_SIZE = 14
_ICON_GAP = 8
_BUTTON_WIDTH = 30
_BUTTON_MARGIN = 4
_GLYPH_HALF = 4
_FOCUS_LINE = 2
# QLineEdit dibuja el texto a 2 px del margen.
_QT_TEXT_INSET = 2


class _ClearButton(QAbstractButton):
    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        self._tokens = obtener_tokens()
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setCursor(Qt.CursorShape.ArrowCursor)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover)

    @override
    def paintEvent(self, e: QPaintEvent | None) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        inner = QRectF(self.rect()).adjusted(0, _BUTTON_MARGIN, -_BUTTON_MARGIN, -_BUTTON_MARGIN)
        if self.isDown() or self.underMouse():
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(QColor(self._tokens["subtle_fill_tertiary" if self.isDown() else "subtle_fill_secondary"]))
            p.drawRoundedRect(inner, _RADIUS, _RADIUS)
        # Centra el trazo en un píxel físico para evitar que las diagonales se difuminen.
        dpr = self.devicePixelRatioF()
        cx = (math.floor(inner.center().x() * dpr) + 0.5) / dpr
        cy = (math.floor(inner.center().y() * dpr) + 0.5) / dpr
        half = (round(_GLYPH_HALF * dpr) + 0.5) / dpr
        color = QColor(self._tokens["text_tertiary" if self.isDown() else "text_secondary"])
        p.setPen(QPen(color, 1.0, cap=Qt.PenCapStyle.FlatCap))
        p.drawLine(QPointF(cx - half, cy - half), QPointF(cx + half, cy + half))
        p.drawLine(QPointF(cx - half, cy + half), QPointF(cx + half, cy - half))
        p.end()


class CuadroTexto(QLineEdit):
    def __init__(
        self,
        text: str = "",
        placeholder: str = "",
        icon_svg: str | None = None,
        icon_position: Literal["left", "right"] = "left",
        height: int = _HEIGHT,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(text, parent)
        self._icon_svg = icon_svg
        self._icon_right = icon_position == "right"
        self._icon_pixmap: QPixmap | None = None
        self._icon_key: tuple[float, int] | None = None

        font = QFont()
        font.setFamilies(list(FAMILIAS_FUENTE))
        font.setPixelSize(14)
        self.setFont(font)
        self.setPlaceholderText(placeholder)
        self.setFixedHeight(height)
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)

        self._clear_button = _ClearButton(self)
        self._clear_button.clicked.connect(self._al_pulsar_borrar)

        self._clave_tema = clave_tema()
        self._aplicar_tema()
        self._actualizar_boton_borrar()
        self.textChanged.connect(self._actualizar_boton_borrar)
        app = QApplication.instance()
        if app:
            app.paletteChanged.connect(self._al_cambiar_tema)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]

    def _aplicar_tema(self) -> None:
        t = obtener_tokens()
        self._tokens = t
        self._clear_button._tokens = t
        self._icon_pixmap = None
        self.setStyleSheet(
            f"QLineEdit {{ background: transparent; border: none; padding: 0px; color: {t['text_primary']};"
            f" placeholder-text-color: {t['text_secondary']}; }}"
            f"QLineEdit:disabled {{ color: {t['text_disabled']}; placeholder-text-color: {t['text_disabled']}; }}"
        )

    def _al_cambiar_tema(self) -> None:
        key = clave_tema()
        if key == self._clave_tema:
            return
        self._clave_tema = key
        self._aplicar_tema()
        self._clear_button.update()
        self.update()

    def _al_pulsar_borrar(self) -> None:
        self.clear()
        self.textEdited.emit("")

    def _borde_contenido_derecho(self) -> int:
        if self._icon_svg and self._icon_right:
            return self.width() - _PAD_LEFT - _ICON_SIZE - _BUTTON_MARGIN
        return self.width()

    def _actualizar_boton_borrar(self) -> None:
        visible = bool(self.text()) and self.hasFocus() and self.isEnabled() and not self.isReadOnly()
        right = self._borde_contenido_derecho()
        self._clear_button.setGeometry(right - _BUTTON_WIDTH, 0, _BUTTON_WIDTH, self.height())
        self._clear_button.setVisible(visible)
        left = _PAD_LEFT + _ICON_SIZE + _ICON_GAP if self._icon_svg and not self._icon_right else _PAD_LEFT
        reserved = self.width() - right + (_BUTTON_WIDTH if visible else 0) + _PAD_RIGHT
        self.setTextMargins(left - _QT_TEXT_INSET, 0, reserved - _QT_TEXT_INSET, 0)

    def _obtener_icono(self, svg: str, dpr: float) -> QPixmap:
        color = QColor(self._tokens["text_disabled" if not self.isEnabled() else "text_secondary"])
        key = (dpr, color.rgba())
        if self._icon_pixmap is None or self._icon_key != key:
            size = round(_ICON_SIZE * dpr)
            pixmap = QPixmap(size, size)
            pixmap.fill(Qt.GlobalColor.transparent)
            renderer = QSvgRenderer(svg.encode("utf-8"))
            renderer.setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatio)
            painter = QPainter(pixmap)
            renderer.render(painter, QRectF(0, 0, size, size))
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
            painter.fillRect(pixmap.rect(), color)
            painter.end()
            pixmap.setDevicePixelRatio(dpr)
            self._icon_pixmap, self._icon_key = pixmap, key
        return self._icon_pixmap

    @override
    def focusInEvent(self, a0: QFocusEvent | None) -> None:
        super().focusInEvent(a0)
        self._actualizar_boton_borrar()

    @override
    def focusOutEvent(self, a0: QFocusEvent | None) -> None:
        super().focusOutEvent(a0)
        self._actualizar_boton_borrar()

    @override
    def enterEvent(self, event: QEnterEvent | None) -> None:
        super().enterEvent(event)
        self.update()

    @override
    def leaveEvent(self, a0: QEvent | None) -> None:
        super().leaveEvent(a0)
        self.update()

    @override
    def resizeEvent(self, a0: QResizeEvent | None) -> None:
        super().resizeEvent(a0)
        self._actualizar_boton_borrar()

    @override
    def changeEvent(self, a0: QEvent | None) -> None:
        super().changeEvent(a0)
        if a0 is not None and a0.type() == a0.Type.EnabledChange:
            self._actualizar_boton_borrar()

    @override
    def paintEvent(self, a0: QPaintEvent | None) -> None:
        t = self._tokens
        enabled, focused = self.isEnabled(), self.hasFocus()
        if not enabled:
            fill = t["control_fill_disabled"]
        elif focused:
            fill = t["control_fill_secondary"] if self._clave_tema == "dark" else t["control_fill_input_active"]
        elif self.underMouse():
            fill = t["control_fill_secondary"]
        else:
            fill = t["control_fill_default"]

        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = QRectF(self.rect())
        shape = QPainterPath()
        shape.addRoundedRect(rect, _RADIUS, _RADIUS)
        p.fillPath(shape, QColor(fill))

        grad = QLinearGradient(0, 0, 0, rect.height())
        grad.setColorAt(0, QColor(t["control_stroke_secondary"]))
        grad.setColorAt(1, QColor(t["control_stroke_default"]))
        p.setPen(QPen(QBrush(grad), 1.0))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawRoundedRect(rect.adjusted(0.5, 0.5, -0.5, -0.5), _RADIUS - 0.5, _RADIUS - 0.5)
        if enabled and focused:
            line = QPainterPath()
            line.addRect(QRectF(0, rect.height() - _FOCUS_LINE, rect.width(), _FOCUS_LINE))
            p.fillPath(shape.intersected(line), QColor(t["accent_fill_default"]))

        if self._icon_svg:
            x = self.width() - _PAD_LEFT - _ICON_SIZE if self._icon_right else _PAD_LEFT
            y = (self.height() - _ICON_SIZE) / 2
            p.drawPixmap(QPointF(x, y), self._obtener_icono(self._icon_svg, self.devicePixelRatioF()))
        p.end()
        super().paintEvent(a0)
