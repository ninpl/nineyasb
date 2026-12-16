from collections.abc import Callable
from typing import Any, override

import PyQt6.QtCore as QtCore
from PyQt6.QtCore import (
    QEasingCurve,
    QEvent,
    QParallelAnimationGroup,
    QPoint,
    QPointF,
    QPropertyAnimation,
    QRectF,
    Qt,
    pyqtSignal,
)
from PyQt6.QtGui import (
    QBrush,
    QColor,
    QEnterEvent,
    QFont,
    QFontMetrics,
    QLinearGradient,
    QMouseEvent,
    QPainter,
    QPaintEvent,
    QPen,
    QPolygonF,
)
from PyQt6.QtWidgets import QApplication, QGraphicsDropShadowEffect, QPushButton, QVBoxLayout, QWidget

from nucleo.interfaz.tema import FAMILIAS_FUENTE, obtener_tokens, clave_tema

# pyqtProperty exists at runtime but is missing from the PyQt6 type stubs
pyqtProperty: Callable[..., Any] = getattr(QtCore, "pyqtProperty")

_DURATION = 90
_RADIUS = 4.0
_ITEM_HEIGHT = 36
_INDICATOR_WIDTH = 3
_INDICATOR_HEIGHT = 16
_TRANSPARENT = QColor(0, 0, 0, 0)
_MENU_RADIUS = 8
_OPEN_MS = 90
_REVEAL_MS = 200
_SHADOW_MARGIN = 24
_SHADOW_BLUR = 28
_SHADOW_DY = 6
_SHADOW_ALPHA = 110

# Token keys for trigger states: (bg_key, border_key)
_TRIGGER_MAP = {
    "normal": ("control_fill_default", "control_stroke_default"),
    "hover": ("control_fill_secondary", "control_stroke_default"),
}
_PROPS = ("bg", "border")


def _resolver_color(t: dict[str, str], key: str) -> QColor:
    return QColor(t[key])


class _DropDownItem(QWidget):
    clicked = pyqtSignal(str)

    def __init__(self, key: str, label: str, tokens: dict[str, str], parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._key = key
        self._label = label
        self._tokens = tokens
        self._selected = False
        self._bg = QColor(_TRANSPARENT)

        self.setFixedHeight(_ITEM_HEIGHT)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        font = QFont()
        font.setFamilies(list(FAMILIAS_FUENTE))
        font.setPixelSize(14)
        self.setFont(font)

    def establecer_seleccionado(self, selected: bool) -> None:
        self._selected = selected
        self.update()

    @override
    def enterEvent(self, event: QEnterEvent | None) -> None:
        self._bg = _resolver_color(self._tokens, "subtle_fill_secondary")
        self.update()
        super().enterEvent(event)

    @override
    def leaveEvent(self, a0: QEvent | None) -> None:
        self._bg = QColor(_TRANSPARENT)
        self.update()
        super().leaveEvent(a0)

    @override
    def mousePressEvent(self, a0: QMouseEvent | None) -> None:
        self.clicked.emit(self._key)

    @override
    def paintEvent(self, a0: QPaintEvent | None) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = self.rect().adjusted(4, 2, -4, -2).toRectF()

        # Hover background
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(self._bg)
        p.drawRoundedRect(rect, _RADIUS, _RADIUS)

        # Accent indicator for selected item
        if self._selected:
            indicator_rect = QRectF(
                rect.left() + 4,
                rect.center().y() - _INDICATOR_HEIGHT / 2,
                _INDICATOR_WIDTH,
                _INDICATOR_HEIGHT,
            )
            p.setBrush(_resolver_color(self._tokens, "accent_fill_default"))
            p.drawRoundedRect(indicator_rect, 1.5, 1.5)

        # Text
        p.setPen(_resolver_color(self._tokens, "text_primary"))
        p.setFont(self.font())
        p.drawText(rect.adjusted(16, 0, -8, 0), Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft, self._label)
        p.end()


class _DropDownPopup(QWidget):
    itemSelected = pyqtSignal(str)

    def __init__(self, items: list[tuple[str, str]], current: str, tokens: dict[str, str], trigger: QWidget) -> None:
        super().__init__(
            trigger, Qt.WindowType.Popup | Qt.WindowType.FramelessWindowHint | Qt.WindowType.NoDropShadowWindowHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.setAutoFillBackground(False)

        bg = tokens["dropdown_menu_bg_solid"]
        self._reveal = 1.0
        self._menu_top = 0
        self._selected_index = 0

        self._container = QWidget(self)
        self._container.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._container.setStyleSheet(f"background-color: {bg}; border-radius: {_MENU_RADIUS}px;")
        self._shadow = QGraphicsDropShadowEffect(self)
        self._shadow.setBlurRadius(_SHADOW_BLUR)
        self._shadow.setOffset(0, _SHADOW_DY)
        self._shadow.setColor(QColor(0, 0, 0, _SHADOW_ALPHA))
        self._container.setGraphicsEffect(self._shadow)

        layout = QVBoxLayout(self._container)
        layout.setContentsMargins(2, 4, 2, 4)
        layout.setSpacing(0)

        for key, label in items:
            item = _DropDownItem(key, label, tokens, self._container)
            item.establecer_seleccionado(key == current)
            item.clicked.connect(self._on_item_clicked)
            layout.addWidget(item)

        self._container.setFixedSize(trigger.width(), self._container.sizeHint().height())
        self.setFixedWidth(trigger.width() + _SHADOW_MARGIN * 2)

    def _get_reveal(self) -> float:
        return self._reveal

    def _set_reveal(self, value: float) -> None:
        self._reveal = value
        menu_h = self._container.height()
        sel_top = 4 + self._selected_index * _ITEM_HEIGHT
        sel_bottom = sel_top + _ITEM_HEIGHT
        top = sel_top * (1.0 - value)
        bottom = sel_bottom + (menu_h - sel_bottom) * value
        self.setGeometry(
            self.x(),
            int(self._menu_top + top) - _SHADOW_MARGIN,
            self.width(),
            int(bottom - top) + _SHADOW_MARGIN * 2,
        )
        self._container.move(_SHADOW_MARGIN, _SHADOW_MARGIN - int(top))

    reveal: float = pyqtProperty(float, _get_reveal, _set_reveal)

    def show_at(self, trigger: QWidget, current_index: int) -> None:
        self._selected_index = current_index
        item_offset = current_index * _ITEM_HEIGHT + 4
        x_offset = trigger.width() - self._container.width()
        pos = trigger.mapToGlobal(QPoint(x_offset - _SHADOW_MARGIN, -item_offset - _SHADOW_MARGIN))
        self._menu_top = pos.y() + _SHADOW_MARGIN

        self.move(pos)
        self.setWindowOpacity(0.0)
        self.reveal = 0.0
        self.show()

        group = QParallelAnimationGroup(self)

        opacity = QPropertyAnimation(self, b"windowOpacity")
        opacity.setDuration(_OPEN_MS)
        opacity.setStartValue(0.0)
        opacity.setEndValue(1.0)
        group.addAnimation(opacity)

        unfold = QPropertyAnimation(self, b"reveal")
        unfold.setDuration(_REVEAL_MS)
        unfold.setStartValue(0.0)
        unfold.setEndValue(1.0)
        unfold.setEasingCurve(QEasingCurve.Type.OutCubic)
        group.addAnimation(unfold)

        self._anim = group
        group.start()

    @override
    def mousePressEvent(self, a0: QMouseEvent | None) -> None:
        if a0 is not None and not self._container.geometry().contains(a0.pos()):
            self.close()
            return
        super().mousePressEvent(a0)

    def _on_item_clicked(self, key: str) -> None:
        self.close()
        self.itemSelected.emit(key)


# Trigger button


class ListaDesplegable(QPushButton):
    currentChanged = pyqtSignal(str)

    def __init__(
        self, items: list[tuple[str, str]] | None = None, parent: QWidget | None = None, *, align_selected: bool = True
    ) -> None:
        super().__init__(parent)
        self._items = items or []
        self._align_selected = align_selected
        self._current = self._items[0][0] if self._items else ""
        self._popup: _DropDownPopup | None = None

        font = QFont()
        font.setFamilies(list(FAMILIAS_FUENTE))
        font.setPixelSize(14)
        self.setFont(font)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(32)
        fm = QFontMetrics(font)
        longest = max((fm.horizontalAdvance(label) for _, label in self._items), default=40)
        self.setFixedWidth(longest + 12 + 32 + 12)

        self._clave_tema = clave_tema()
        t = obtener_tokens()
        self._tokens = t
        self._construir_estados(t)
        self._aplicar_estado("normal")

        self._anim_group = QParallelAnimationGroup(self)
        for name in _PROPS:
            anim = QPropertyAnimation(self, name.encode())
            anim.setDuration(_DURATION)
            anim.setEasingCurve(QEasingCurve.Type.InOutCubic)
            setattr(self, f"_anim_{name}", anim)
            self._anim_group.addAnimation(anim)

        self.clicked.connect(self._alternar_emergente)
        app = QApplication.instance()
        if app:
            app.paletteChanged.connect(self._al_cambiar_tema)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]

    def _construir_estados(self, t: dict[str, str]) -> None:
        self._states = {
            state: {"bg": _resolver_color(t, keys[0]), "border": _resolver_color(t, keys[1])} for state, keys in _TRIGGER_MAP.items()
        }

    def _aplicar_estado(self, state: str) -> None:
        target = self._states[state]
        self._bg = QColor(target["bg"])
        self._border = QColor(target["border"])

    def _al_cambiar_tema(self) -> None:
        key = clave_tema()
        if key == self._clave_tema:
            return
        self._clave_tema = key
        t = obtener_tokens()
        self._tokens = t
        self._construir_estados(t)
        self._anim_group.stop()
        self._aplicar_estado("normal")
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

    @override
    def enterEvent(self, event: QEnterEvent | None) -> None:
        self._animar_hacia("hover")
        super().enterEvent(event)

    @override
    def leaveEvent(self, a0: QEvent | None) -> None:
        self._animar_hacia("normal")
        super().leaveEvent(a0)

    def establecer_actual(self, key: str) -> None:
        if key != self._current:
            self._current = key
            self.update()
            self.currentChanged.emit(key)

    def actual(self) -> str:
        return self._current

    def set_current(self, key: str) -> None:
        self.establecer_actual(key)

    def current(self) -> str:
        return self.actual()

    def _etiqueta_actual(self) -> str:
        for key, label in self._items:
            if key == self._current:
                return label
        return ""

    def _alternar_emergente(self) -> None:
        if self._popup and self._popup.isVisible():
            self._popup.close()
            self._popup = None
            return
        self._popup = _DropDownPopup(self._items, self._current, self._tokens, self)
        self._popup.itemSelected.connect(self._al_seleccionar_emergente)
        self._popup.destroyed.connect(self._al_destruir_emergente)
        current_index = next((i for i, (k, _) in enumerate(self._items) if k == self._current), 0)
        self._popup.show_at(self, current_index if self._align_selected else 0)

    def _al_seleccionar_emergente(self, key: str) -> None:
        self.establecer_actual(key)
        self._popup = None

    def _al_destruir_emergente(self) -> None:
        self._popup = None

    @override
    def paintEvent(self, a0: QPaintEvent | None) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = self.rect().toRectF()

        # Background
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(self._bg)
        p.drawRoundedRect(rect, _RADIUS, _RADIUS)

        # Border: light at the top grading to the stronger bottom edge, as Boton paints it.
        grad = QLinearGradient(0, 0, 0, rect.height())
        grad.setColorAt(0, _resolver_color(self._tokens, "control_stroke_secondary"))
        grad.setColorAt(1, self._border)
        p.setPen(QPen(QBrush(grad), 1.0))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawRoundedRect(rect.adjusted(0.5, 0.5, -0.5, -0.5), _RADIUS - 0.5, _RADIUS - 0.5)

        # Text (current selection)
        p.setPen(_resolver_color(self._tokens, "text_primary"))
        p.setFont(self.font())
        p.drawText(
            rect.adjusted(12, 0, -28, 0),
            Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft,
            self._etiqueta_actual(),
        )

        # Chevron
        p.setPen(
            QPen(
                _resolver_color(self._tokens, "text_secondary"),
                1.4,
                cap=Qt.PenCapStyle.RoundCap,
                join=Qt.PenJoinStyle.RoundJoin,
            )
        )
        cx, cy = rect.right() - 16, rect.center().y()
        p.drawPolyline(QPolygonF([QPointF(cx - 3, cy - 0.8), QPointF(cx, cy + 2), QPointF(cx + 3, cy - 0.8)]))

        p.end()
