from collections.abc import Callable
from typing import Any, override

import PyQt6.QtCore as QtCore
from PyQt6.QtCore import (
    QEasingCurve,
    QEvent,
    QObject,
    QParallelAnimationGroup,
    QPropertyAnimation,
    Qt,
    pyqtSignal,
)
from PyQt6.QtGui import QColor, QFocusEvent, QFont, QKeyEvent, QPainter, QPaintEvent, QPen
from PyQt6.QtWidgets import (
    QApplication,
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from nucleo.interfaz.componentes.boton import Boton
from nucleo.interfaz.componentes.dialogo_contenido import CapaSombra
from nucleo.interfaz.tema import FAMILIAS_FUENTE, obtener_tokens, clave_tema

# pyqtProperty exists at runtime but is missing from the PyQt6 type stubs
pyqtProperty: Callable[..., Any] = getattr(QtCore, "pyqtProperty")

_MIN_W, _MAX_W = 360, 548
_PAD = 24
_BTN_SPACING = 8
_TITLE_MB = 12
_OPEN_MS = 167
_OPEN_SLIDE_MS = 250
_CLOSE_MS = 83
_SLIDE_OFFSET = 10
_FOCUS_LINE_H = 2
_RADIUS = 8
_BORDER = 1
_SHADOW_MARGIN = 24
_SHADOW_BLUR = 28
_SHADOW_DY = 6
_SHADOW_ALPHA = 110


class _FocusLineEdit(QLineEdit):
    """QLineEdit with WinUI3 CuadroTexto styling.

    Matches the three visual states from the WinUI3 CuadroTexto XAML:
    - Rest: ControlFillColorDefault bg, bottom border = ControlStrongStroke
    - Hover: ControlFillColorSecondary bg
    - Focused: ControlFillColorInputActive bg, 2px accent line at bottom

    Border colours and backgrounds are set entirely via CSS from tokens.
    Only the focused 2px accent line is painted in paintEvent.
    """

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._focused = False
        self._accent_color = QColor()

    def set_accent_color(self, color: str) -> None:
        self._accent_color = QColor(color)
        self.update()

    @override
    def focusInEvent(self, a0: QFocusEvent | None) -> None:
        super().focusInEvent(a0)
        self._focused = True
        self.update()

    @override
    def focusOutEvent(self, a0: QFocusEvent | None) -> None:
        super().focusOutEvent(a0)
        self._focused = False
        self.update()

    @override
    def paintEvent(self, a0: QPaintEvent | None) -> None:
        super().paintEvent(a0)
        if not self._focused:
            return
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        y = self.height() - _FOCUS_LINE_H
        pen = QPen(self._accent_color, _FOCUS_LINE_H)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)
        painter.drawLine(4, y, self.width() - 4, y)
        painter.end()


class DialogoEntrada(QWidget):
    """Input dialog using the UI design system.

    Centres on its parent window behind a smoke overlay, with the same open and close
    animation as DialogoContenido. A parent is required; the dialog belongs to a window.

    Usage::

        dlg = DialogoEntrada(
            parent=self,
            title="Rename",
            content="Enter a new name.",
            text="current value",
            primary_button_text="Save",
            close_button_text="Cancel",
        )
        dlg.accepted.connect(lambda text: print(text))
        dlg.show_dialog()
    """

    accepted = pyqtSignal(str)
    rejected = pyqtSignal()

    def __init__(
        self,
        title: str = "",
        content: str = "",
        text: str = "",
        placeholder: str = "",
        primary_button_text: str = "OK",
        close_button_text: str = "Cancel",
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(
            parent,
            Qt.WindowType.Tool
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.NoDropShadowWindowHint
            | Qt.WindowType.WindowStaysOnTopHint,
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self._host = parent
        self._smoke: CapaSombra | None = None
        self._slide_offset_val = 0
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setWindowOpacity(0.0)
        self._is_closing = False
        self._clave_tema = clave_tema()
        self._anim: QParallelAnimationGroup | None = None

        # Diseño raíz.
        root = QVBoxLayout(self)
        root.setContentsMargins(_SHADOW_MARGIN, _SHADOW_MARGIN, _SHADOW_MARGIN, _SHADOW_MARGIN)
        root.setSpacing(0)

        self._container = QWidget(self)
        self._container.setObjectName("id_bg")
        self._container.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._shadow = QGraphicsDropShadowEffect(self)
        self._shadow.setBlurRadius(_SHADOW_BLUR)
        self._shadow.setOffset(0, _SHADOW_DY)
        self._shadow.setColor(QColor(0, 0, 0, _SHADOW_ALPHA))
        self._container.setGraphicsEffect(self._shadow)
        root.addWidget(self._container)

        layout = QVBoxLayout(self._container)
        layout.setContentsMargins(_BORDER, _BORDER, _BORDER, _BORDER)
        layout.setSpacing(0)

        # Top section (title + content + input)
        self._top = QFrame(self._container)
        self._top.setObjectName("id_top")
        top_layout = QVBoxLayout(self._top)
        top_layout.setContentsMargins(_PAD, _PAD, _PAD, _PAD)
        top_layout.setSpacing(0)

        title_font = QFont()
        title_font.setFamilies(list(FAMILIAS_FUENTE))
        title_font.setPixelSize(16)
        title_font.setWeight(QFont.Weight.DemiBold)
        self._title_label = QLabel(title, self._top)
        self._title_label.setFont(title_font)
        self._title_label.setWordWrap(True)
        self._title_label.setContentsMargins(0, 0, 0, _TITLE_MB)
        self._title_label.setVisible(bool(title))
        top_layout.addWidget(self._title_label)

        content_font = QFont()
        content_font.setFamilies(list(FAMILIAS_FUENTE))
        content_font.setPixelSize(13)
        self._content_label = QLabel(content, self._top)
        self._content_label.setFont(content_font)
        self._content_label.setWordWrap(True)
        if content:
            self._content_label.setContentsMargins(0, 0, 0, 12)
        self._content_label.setVisible(bool(content))
        top_layout.addWidget(self._content_label)

        # Text input
        input_font = QFont()
        input_font.setFamilies(list(FAMILIAS_FUENTE))
        input_font.setPixelSize(14)
        self._input = _FocusLineEdit(self._top)
        self._input.setFont(input_font)
        self._input.setText(text)
        self._input.setPlaceholderText(placeholder)
        self._input.selectAll()
        self._input.setFixedHeight(34)
        top_layout.addWidget(self._input)

        layout.addWidget(self._top)

        # Boton bar
        self._btn_bar = QFrame(self._container)
        self._btn_bar.setObjectName("id_btns")
        btn_layout = QHBoxLayout(self._btn_bar)
        btn_layout.setContentsMargins(_PAD, _PAD, _PAD, _PAD)
        btn_layout.setSpacing(_BTN_SPACING)

        self._close_btn = Boton(close_button_text, variant="default", parent=self._btn_bar)
        self._close_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self._close_btn.setFixedHeight(32)
        self._close_btn.clicked.connect(self._al_cerrar_dialogo)
        btn_layout.addWidget(self._close_btn)

        self._primary_btn = Boton(primary_button_text, variant="accent", parent=self._btn_bar)
        self._primary_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self._primary_btn.setFixedHeight(32)
        self._primary_btn.clicked.connect(self._al_pulsar_primario)
        btn_layout.addWidget(self._primary_btn)

        layout.addWidget(self._btn_bar)

        self._aplicar_estilos()
        app = QApplication.instance()
        if app:
            app.paletteChanged.connect(self._al_cambiar_tema)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]

    @property
    def text(self) -> str:
        return self._input.text()

    @property
    def input_widget(self) -> _FocusLineEdit:
        return self._input

    def _calcular_tamano(self) -> None:
        """Width from the unwrapped text, clamped; height from the layout once that width is set."""
        self._title_label.setWordWrap(False)
        self._content_label.setWordWrap(False)
        natural_w = self._container.sizeHint().width()
        self._title_label.setWordWrap(True)
        self._content_label.setWordWrap(True)

        width = min(max(natural_w, _MIN_W), _MAX_W)
        self._container.setFixedWidth(width)
        self.setFixedWidth(width + _SHADOW_MARGIN * 2)
        self._container.adjustSize()
        self.adjustSize()

    def show_dialog(self) -> None:
        self._calcular_tamano()

        host = self._host
        if host is None:
            return

        self._smoke = CapaSombra(host)
        self._smoke.setGeometry(host.rect())
        self._smoke.show()
        self._smoke.raise_()
        host.installEventFilter(self)

        self._centrar_en_pantalla(0)

        self.show()
        self.activateWindow()
        self._input.setFocus()
        self._reproducir_apertura()

    def hide_dialog(self) -> None:
        if self._is_closing:
            return
        self._is_closing = True
        self._reproducir_cierre()

    def _get_slide_offset(self) -> int:
        return self._slide_offset_val

    def _set_slide_offset(self, value: int) -> None:
        self._slide_offset_val = value
        self._centrar_en_pantalla(value)

    slide_offset: int = pyqtProperty(int, _get_slide_offset, _set_slide_offset)

    def _centrar_en_pantalla(self, y_offset: int = 0) -> None:
        if self._host is None:
            return
        centre = self._host.mapToGlobal(self._host.rect().center())
        self.move(centre.x() - self.width() // 2, centre.y() - self.height() // 2 + y_offset)

    @override
    def eventFilter(self, a0: QObject | None, a1: QEvent | None) -> bool:
        host = self._host
        if host is not None and a0 is host and a1 is not None and a1.type() in (QEvent.Type.Resize, QEvent.Type.Move):
            if self._smoke and a1.type() == QEvent.Type.Resize:
                self._smoke.setGeometry(host.rect())
            self._centrar_en_pantalla(0)
        return super().eventFilter(a0, a1)

    def _reproducir_apertura(self) -> None:
        group = QParallelAnimationGroup(self)

        opacity = QPropertyAnimation(self, b"windowOpacity")
        opacity.setDuration(_OPEN_MS)
        opacity.setStartValue(0.0)
        opacity.setEndValue(1.0)
        opacity.setEasingCurve(QEasingCurve.Type.OutCubic)
        group.addAnimation(opacity)

        slide = QPropertyAnimation(self, b"slide_offset")
        slide.setDuration(_OPEN_SLIDE_MS)
        slide.setStartValue(_SLIDE_OFFSET)
        slide.setEndValue(0)
        slide.setEasingCurve(QEasingCurve.Type.OutCubic)
        group.addAnimation(slide)

        smoke = QPropertyAnimation(self._smoke, b"smoke_opacity")
        smoke.setDuration(_OPEN_MS)
        smoke.setStartValue(0.0)
        smoke.setEndValue(1.0)
        group.addAnimation(smoke)

        self._anim = group
        group.start()

    def _reproducir_cierre(self) -> None:
        group = QParallelAnimationGroup(self)

        opacity = QPropertyAnimation(self, b"windowOpacity")
        opacity.setDuration(_CLOSE_MS)
        opacity.setStartValue(1.0)
        opacity.setEndValue(0.0)
        group.addAnimation(opacity)

        smoke = QPropertyAnimation(self._smoke, b"smoke_opacity")
        smoke.setDuration(_CLOSE_MS)
        smoke.setStartValue(1.0)
        smoke.setEndValue(0.0)
        group.addAnimation(smoke)

        group.finished.connect(self._al_finalizar_cierre)
        self._anim = group
        group.start()

    def _al_finalizar_cierre(self) -> None:
        if self._host is not None:
            self._host.removeEventFilter(self)
        if self._smoke is not None:
            self._smoke.hide()
            self._smoke.setParent(None)
            self._smoke = None
        self.hide()
        self.close()

    def _al_pulsar_primario(self) -> None:
        self.accepted.emit(self._input.text().strip())
        self.hide_dialog()

    def _al_cerrar_dialogo(self) -> None:
        self.rejected.emit()
        self.hide_dialog()

    @override
    def keyPressEvent(self, a0: QKeyEvent | None) -> None:
        if a0 is None:
            return
        if a0.key() == Qt.Key.Key_Escape:
            self._al_cerrar_dialogo()
        elif a0.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self._al_pulsar_primario()
        else:
            super().keyPressEvent(a0)

    def _al_cambiar_tema(self) -> None:
        key = clave_tema()
        if key == self._clave_tema:
            return
        self._clave_tema = key
        self._aplicar_estilos()

    def _aplicar_estilos(self) -> None:
        tokens = obtener_tokens()
        bg = tokens["solid_bg_base"]
        stroke = tokens["surface_stroke_default_solid"]
        inner_radius = _RADIUS - _BORDER
        self._container.setStyleSheet(
            f"#id_bg {{ background: {bg}; border: {_BORDER}px solid {stroke}; border-radius: {_RADIUS}px; }}"
        )
        self._top.setStyleSheet(
            f"#id_top {{ background: {tokens['layer_alt']};"
            f" border-bottom: 1px solid {tokens['card_stroke_default']};"
            f" border-top-left-radius: {inner_radius}px; border-top-right-radius: {inner_radius}px; }}"
        )
        self._btn_bar.setStyleSheet(
            f"#id_btns {{ background: {bg};"
            f" border-bottom-left-radius: {inner_radius}px; border-bottom-right-radius: {inner_radius}px; }}"
        )
        self._title_label.setStyleSheet(f"color: {tokens['text_primary']}")
        self._content_label.setStyleSheet(f"color: {tokens['text_secondary']}")
        self._input.setStyleSheet(
            f"QLineEdit {{ border: 1px solid transparent;"
            f" border-radius: 4px; background: {tokens['control_fill_default']};"
            f" color: {tokens['text_primary']}; padding: 4px 10px; }}"
            f" QLineEdit:hover {{ background: {tokens['control_fill_secondary']}; }}"
            f" QLineEdit:focus {{ background: {tokens['control_fill_input_active']};border: 1px solid {tokens['divider_stroke_default']} }}"
        )
        self._input.set_accent_color(tokens["accent_fill_default"])
