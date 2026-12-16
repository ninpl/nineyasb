from collections.abc import Callable
from typing import Any, override

import PyQt6.QtCore as QtCore
import PyQt6.sip as sip
from PyQt6.QtCore import QEasingCurve, QEvent, QParallelAnimationGroup, QPropertyAnimation, QRect, QSize, Qt
from PyQt6.QtGui import (
    QBrush,
    QColor,
    QEnterEvent,
    QFont,
    QFontMetrics,
    QIcon,
    QLinearGradient,
    QMouseEvent,
    QPainter,
    QPaintEvent,
    QPen,
    QPixmap,
)
from PyQt6.QtWidgets import QApplication, QPushButton, QWidget

from nucleo.interfaz.tema import FAMILIAS_FUENTE, PESOS_FUENTE, obtener_tokens, clave_tema
from nucleo.utilidades.objeto_qt import es_qobject_valido

# pyqtProperty exists at runtime but is missing from the PyQt6 type stubs
pyqtProperty: Callable[..., Any] = getattr(QtCore, "pyqtProperty")

_DURATION = 83
_RADIUS = 4.0
_TRANSPARENT = QColor(0, 0, 0, 0)
DEFAULT_PADDING = (11, 5, 11, 6)
_ICON_TEXT_GAP = 6
_PROPS = ("bg", "fg", "border", "border_top")

_ACCENT_CHECKED = (
    "accent_fill_default",
    "text_on_accent_primary",
    "control_stroke_on_accent_secondary",
    "control_stroke_on_accent_default",
)
_ACCENT_CHECKED_HOVER = (
    "accent_fill_secondary",
    "text_on_accent_primary",
    "control_stroke_on_accent_secondary",
    "control_stroke_on_accent_default",
)
_ACCENT_CHECKED_PRESSED = (
    "accent_fill_tertiary",
    "text_on_accent_secondary",
    "control_stroke_on_accent_default",
    "control_stroke_on_accent_default",
)

_VARIANTS = {
    "default": {
        "normal": ("control_fill_default", "text_primary", "control_stroke_default", "control_stroke_secondary"),
        "hover": ("control_fill_secondary", "text_primary", "control_stroke_default", "control_stroke_secondary"),
        "pressed": ("control_fill_tertiary", "text_secondary", "control_stroke_default", "control_stroke_default"),
        "disabled": ("control_fill_disabled", "text_disabled", None, None),
        "checked": _ACCENT_CHECKED,
        "checked_hover": _ACCENT_CHECKED_HOVER,
        "checked_pressed": _ACCENT_CHECKED_PRESSED,
    },
    "accent": {
        "normal": _ACCENT_CHECKED,
        "hover": _ACCENT_CHECKED_HOVER,
        "pressed": _ACCENT_CHECKED_PRESSED,
        "disabled": ("control_fill_disabled", "text_disabled", None, None),
        "checked": _ACCENT_CHECKED,
        "checked_hover": _ACCENT_CHECKED_HOVER,
        "checked_pressed": _ACCENT_CHECKED_PRESSED,
    },
    "subtle": {
        "normal": (None, "text_primary", None, None),
        "hover": ("subtle_fill_secondary", "text_primary", None, None),
        "pressed": ("subtle_fill_tertiary", "text_secondary", None, None),
        "disabled": ("subtle_fill_disabled", "text_disabled", None, None),
        "checked": _ACCENT_CHECKED,
        "checked_hover": _ACCENT_CHECKED_HOVER,
        "checked_pressed": _ACCENT_CHECKED_PRESSED,
    },
}


def _resolve(t: dict[str, str], key: str | None) -> QColor:
    return QColor(t[key]) if key else QColor(_TRANSPARENT)


def _parse_padding(value: str | None, default: tuple[int, ...]) -> tuple[int, ...]:
    if value is None:
        return default
    parts = [int(v.strip()) for v in value.split(",")]
    match len(parts):
        case 4:
            return tuple(parts)
        case 2:
            return (parts[0], parts[1], parts[0], parts[1])
        case 1:
            return (parts[0],) * 4
        case _:
            return default


class Boton(QPushButton):
    """Botón animado con estados de color según su variante.

    Args:
        text: Texto del botón. Puede estar vacío si se usa ``setIcon``.
        variant: ``"default"``, ``"accent"`` o ``"subtle"``.
        padding: ``"l,t,r,b"``, ``"h,v"`` o ``"all"``. Valor predeterminado: ``"11,5,11,6"``.
        font_family: Nombres de familias separados por comas.
        font_size: Tamaño en píxeles. Valor predeterminado: ``14``.
        font_weight: ``"thin"``, ``"light"``, ``"normal"``, ``"medium"``, ``"demibold"`` o ``"bold"``.
        parent: Widget padre.
    """

    def __init__(
        self,
        text: str = "",
        variant: str = "default",
        padding: str | None = None,
        font_family: str | None = None,
        font_size: int | None = None,
        font_weight: str | None = None,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(text, parent)
        self._padding = _parse_padding(padding, DEFAULT_PADDING)

        font = QFont()
        if font_family is not None:
            font.setFamilies([f.strip() for f in font_family.split(",")])
        else:
            font.setFamilies(list(FAMILIAS_FUENTE))
        font.setPixelSize(font_size if font_size is not None else 14)
        font.setWeight(PESOS_FUENTE.get((font_weight or "normal").lower(), QFont.Weight.Normal))
        self.setFont(font)

        self._variant = variant
        self._clave_tema = clave_tema()
        self._construir_estados(variant, obtener_tokens())
        self._aplicar_estado("normal")

        self._anim_group = QParallelAnimationGroup(self)
        for name in _PROPS:
            anim = QPropertyAnimation(self, name.encode())
            anim.setDuration(_DURATION)
            anim.setEasingCurve(QEasingCurve.Type.InOutCubic)
            setattr(self, f"_anim_{name}", anim)
            self._anim_group.addAnimation(anim)

        self.toggled.connect(self._on_toggled)
        app = QApplication.instance()
        if app:
            app.paletteChanged.connect(self._al_cambiar_tema)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]

    def _construir_estados(self, variant: str, t: dict[str, str]) -> None:
        raw = _VARIANTS.get(variant, _VARIANTS["default"])
        self._states = {
            s: {
                "bg": _resolve(t, k[0]),
                "fg": _resolve(t, k[1]),
                "border": _resolve(t, k[2]),
                "border_top": _resolve(t, k[3]),
            }
            for s, k in raw.items()
        }

    def _aplicar_estado(self, state: str) -> None:
        target = self._states.get(state, self._states["normal"])
        self._bg = QColor(target["bg"])
        self._fg = QColor(target["fg"])
        self._border = QColor(target["border"])
        self._border_top = QColor(target["border_top"])

    def _estado_interaccion(self, hovering: bool) -> str:
        if not self.isEnabled():
            return "disabled"
        if self.isCheckable() and self.isChecked():
            return "checked_hover" if hovering else "checked"
        return "hover" if hovering else "normal"

    def _estado_pulsado(self) -> str:
        if self.isCheckable() and self.isChecked():
            return "checked_pressed"
        return "pressed"

    def establecer_variante(self, variant: str) -> None:
        self._variant = variant
        self._construir_estados(variant, obtener_tokens())
        state = self._estado_interaccion(self.underMouse()) if self.isEnabled() else "disabled"
        self._animar_hacia(state)

    def set_variant(self, variant: str) -> None:
        """Alias de compatibilidad para establecer_variante."""
        self.establecer_variante(variant)

    def _al_cambiar_tema(self) -> None:
        key = clave_tema()
        if key == self._clave_tema:
            return
        self._clave_tema = key
        self._construir_estados(self._variant, obtener_tokens())
        self._anim_group.stop()
        state = self._estado_interaccion(self.underMouse()) if self.isEnabled() else "disabled"
        self._aplicar_estado(state)
        self.update()

    def _on_toggled(self, _checked: bool) -> None:
        if not es_qobject_valido(self) or not self.isEnabled():
            return
        self._animar_hacia(self._estado_interaccion(self.underMouse()))

    def setIcon(self, icon: QIcon) -> None:
        super().setIcon(icon)
        self.updateGeometry()
        self.update()

    def setIconSize(self, size: QSize) -> None:
        super().setIconSize(size)
        self.updateGeometry()
        self.update()

    # Size

    def sizeHint(self) -> QSize:
        fm = QFontMetrics(self.font())
        pad_l, pad_t, pad_r, pad_b = self._padding
        text = self.text()
        tw = fm.horizontalAdvance(text) if text else 0
        th = fm.height() if text else 0

        icon = self.icon()
        if not icon.isNull():
            isz = self.iconSize()
            iw, ih = isz.width(), isz.height()
        else:
            iw = ih = 0

        gap = _ICON_TEXT_GAP if iw and tw else 0
        w = pad_l + pad_r + iw + gap + tw + 2
        h = pad_t + pad_b + max(th, ih, 0) + 2
        return QSize(max(1, w), max(1, h))

    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    # Animated properties

    def _get_bg(self) -> QColor:
        return self._bg

    def _set_bg(self, c: QColor) -> None:
        self._bg = c
        if not sip.isdeleted(self):
            self.update()

    bg: QColor = pyqtProperty(QColor, _get_bg, _set_bg)

    def _get_fg(self) -> QColor:
        return self._fg

    def _set_fg(self, c: QColor) -> None:
        self._fg = c
        if not sip.isdeleted(self):
            self.update()

    fg: QColor = pyqtProperty(QColor, _get_fg, _set_fg)

    def _get_border(self) -> QColor:
        return self._border

    def _set_border(self, c: QColor) -> None:
        self._border = c
        if not sip.isdeleted(self):
            self.update()

    border: QColor = pyqtProperty(QColor, _get_border, _set_border)

    def _get_border_top(self) -> QColor:
        return self._border_top

    def _set_border_top(self, c: QColor) -> None:
        self._border_top = c
        if not sip.isdeleted(self):
            self.update()

    border_top: QColor = pyqtProperty(QColor, _get_border_top, _set_border_top)

    def _animar_hacia(self, state: str) -> None:
        if not es_qobject_valido(self):
            return
        target = self._states.get(state, self._states["normal"])
        self._anim_group.stop()
        for name in _PROPS:
            anim: QPropertyAnimation = getattr(self, f"_anim_{name}")
            anim.setStartValue(getattr(self, f"_{name}"))
            anim.setEndValue(target[name])
        self._anim_group.start()

    @override
    def enterEvent(self, event: QEnterEvent | None) -> None:
        if es_qobject_valido(self) and self.isEnabled():
            self._animar_hacia(self._estado_interaccion(True))
        super().enterEvent(event)

    @override
    def leaveEvent(self, a0: QEvent | None) -> None:
        if es_qobject_valido(self) and self.isEnabled():
            self._animar_hacia(self._estado_interaccion(False))
        super().leaveEvent(a0)

    @override
    def mousePressEvent(self, e: QMouseEvent | None) -> None:
        if self.isEnabled():
            self._animar_hacia(self._estado_pulsado())
        super().mousePressEvent(e)

    @override
    def mouseReleaseEvent(self, e: QMouseEvent | None) -> None:
        # clicked may destroy this widget (e.g. Cancel closes the host overlay).
        super().mouseReleaseEvent(e)
        if not es_qobject_valido(self):
            return
        if self.isEnabled():
            hovering = self.isVisible() and e is not None and self.rect().contains(e.position().toPoint())
            self._animar_hacia(self._estado_interaccion(hovering))

    @override
    def changeEvent(self, e: QEvent | None) -> None:
        super().changeEvent(e)
        if not es_qobject_valido(self):
            return
        if e is not None and e.type() == e.Type.EnabledChange:
            if self.isEnabled():
                self._animar_hacia(self._estado_interaccion(self.underMouse()))
            else:
                self._animar_hacia("disabled")

    @override
    def paintEvent(self, a0: QPaintEvent | None) -> None:
        if sip.isdeleted(self):
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        r = self.rect().toRectF()

        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(self._bg)
        p.drawRoundedRect(r, _RADIUS, _RADIUS)

        # 1px border inside, on top of the fill
        if self._border.alpha() or self._border_top.alpha():
            grad = QLinearGradient(0, 0, 0, r.height())
            grad.setColorAt(0, self._border_top)
            grad.setColorAt(1, self._border)
            p.setPen(QPen(QBrush(grad), 1.0))
            p.setBrush(Qt.BrushStyle.NoBrush)
            p.drawRoundedRect(r.adjusted(0.5, 0.5, -0.5, -0.5), _RADIUS - 0.5, _RADIUS - 0.5)

        pad_l, pad_t, pad_r, pad_b = self._padding
        content = self.rect().adjusted(pad_l, pad_t, -pad_r, -pad_b)
        text = self.text()
        icon = self.icon()
        has_icon = not icon.isNull()
        has_text = bool(text)

        mode = QIcon.Mode.Disabled if not self.isEnabled() else QIcon.Mode.Normal
        state = QIcon.State.On if (self.isCheckable() and self.isChecked()) else QIcon.State.Off

        if has_icon and has_text:
            isz = self.iconSize()
            fm = QFontMetrics(self.font())
            tw = fm.horizontalAdvance(text)
            total_w = isz.width() + _ICON_TEXT_GAP + tw
            x0 = content.x() + max(0, (content.width() - total_w) // 2)
            iy = content.y() + max(0, (content.height() - isz.height()) // 2)
            self._dibujar_icono(p, QRect(x0, iy, isz.width(), isz.height()), mode, state)
            p.setPen(self._fg)
            p.setFont(self.font())
            text_rect = QRect(
                x0 + isz.width() + _ICON_TEXT_GAP,
                content.y(),
                max(0, content.right() - (x0 + isz.width() + _ICON_TEXT_GAP) + 1),
                content.height(),
            )
            p.drawText(text_rect, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft, text)
        elif has_icon:
            isz = self.iconSize()
            ix = content.x() + max(0, (content.width() - isz.width()) // 2)
            iy = content.y() + max(0, (content.height() - isz.height()) // 2)
            self._dibujar_icono(p, QRect(ix, iy, isz.width(), isz.height()), mode, state)
        elif has_text:
            p.setPen(self._fg)
            p.setFont(self.font())
            p.drawText(content, Qt.AlignmentFlag.AlignCenter, text)

        p.end()

    def _dibujar_icono(
        self,
        p: QPainter,
        target: QRect,
        mode: QIcon.Mode,
        state: QIcon.State,
    ) -> None:
        icon = self.icon()
        if icon.isNull() or target.isEmpty():
            return
        dev = p.device()
        dpr = float(dev.devicePixelRatioF()) if dev is not None else float(self.devicePixelRatioF())
        pm: QPixmap = icon.pixmap(target.size(), dpr, mode, state)
        if pm.isNull():
            return
        p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)
        p.drawPixmap(target, pm)
