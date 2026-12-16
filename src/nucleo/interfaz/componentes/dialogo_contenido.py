from collections.abc import Callable
from enum import IntEnum
from typing import Any, override

import PyQt6.QtCore as QtCore
from PyQt6.QtCore import (
    QEasingCurve,
    QEvent,
    QObject,
    QParallelAnimationGroup,
    QPropertyAnimation,
    QRect,
    Qt,
    pyqtSignal,
)
from PyQt6.QtGui import QColor, QFont, QKeyEvent, QMouseEvent, QPainter, QPaintEvent
from PyQt6.QtWidgets import (
    QApplication,
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from nucleo.interfaz.componentes.boton import Boton
from nucleo.interfaz.tema import FAMILIAS_FUENTE, obtener_tokens, clave_tema

# pyqtProperty exists at runtime but is missing from the PyQt6 type stubs
pyqtProperty: Callable[..., Any] = getattr(QtCore, "pyqtProperty")

_MIN_W, _MAX_W = 320, 548
_MIN_H, _MAX_H = 184, 756
_PAD = 24
_BTN_SPACING = 8
_TITLE_MB = 12
_OPEN_OPACITY_MS = 167
_OPEN_SLIDE_MS = 250
_CLOSE_MS = 83
_SLIDE_OFFSET = 10

_RADIUS = 8
_BORDER = 1
_SHADOW_MARGIN = 24
_SHADOW_BLUR = 28
_SHADOW_DY = 6
_SHADOW_ALPHA = 110


class ContentDialogResult(IntEnum):
    NONE = 0
    PRIMARY = 1
    SECONDARY = 2


class BotonDialogoContenido(IntEnum):
    NONE = 0
    PRIMARY = 1
    SECONDARY = 2
    CLOSE = 3


class CapaSombra(QWidget):
    """Semi-transparent overlay on the parent."""

    clicked = pyqtSignal()

    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        self._opacity = 0.0

    def _get_smoke_opacity(self) -> float:
        return self._opacity

    def _set_smoke_opacity(self, value: float) -> None:
        self._opacity = value
        self.update()

    smoke_opacity: float = pyqtProperty(float, _get_smoke_opacity, _set_smoke_opacity)

    @override
    def paintEvent(self, a0: QPaintEvent | None) -> None:
        if self._opacity > 0:
            painter = QPainter(self)
            painter.fillRect(self.rect(), QColor(0, 0, 0, int(76 * self._opacity)))
            painter.end()

    @override
    def mousePressEvent(self, a0: QMouseEvent | None) -> None:
        self.clicked.emit()
        if a0 is not None:
            a0.accept()


class DialogoContenido(QWidget):
    """Diálogo con sombra, borde y esquinas redondeadas dibujados mediante Qt.

    Usage::

        dlg = DialogoContenido(
            parent=parent_widget,
            title="Save your work?",
            content="Unsaved changes will be lost.",
            primary_button_text="Save",
            secondary_button_text="Don't Save",
            close_button_text="Cancel",
            default_button=BotonDialogoContenido.PRIMARY,
        )
        dlg.primary_button_click.connect(on_save)
        dlg.show_dialog()
    """

    primary_button_click = pyqtSignal()
    secondary_button_click = pyqtSignal()
    close_button_click = pyqtSignal()
    opened = pyqtSignal()
    closed = pyqtSignal(ContentDialogResult)

    def __init__(
        self,
        parent: QWidget,
        title: str = "",
        content: str = "",
        primary_button_text: str = "",
        secondary_button_text: str = "",
        close_button_text: str = "",
        default_button: BotonDialogoContenido = BotonDialogoContenido.NONE,
    ) -> None:
        super().__init__(
            parent, Qt.WindowType.Tool | Qt.WindowType.FramelessWindowHint | Qt.WindowType.NoDropShadowWindowHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowOpacity(0.0)
        self._result = ContentDialogResult.NONE
        self._default_button = default_button
        self._is_closing = False
        self._host = parent
        self._smoke: CapaSombra | None = None
        self._natural_w = _MIN_W
        self._natural_h = _MIN_H
        self._center_y = 0
        self._clave_tema = clave_tema()
        self._anim: QParallelAnimationGroup | None = None
        self._slide_offset_val = 0

        # Diseño raíz.
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(_SHADOW_MARGIN, _SHADOW_MARGIN, _SHADOW_MARGIN, _SHADOW_MARGIN)
        root_layout.setSpacing(0)

        self._container = QWidget(self)
        self._container.setObjectName("cd_bg")
        self._container.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._shadow = QGraphicsDropShadowEffect(self)
        self._shadow.setBlurRadius(_SHADOW_BLUR)
        self._shadow.setOffset(0, _SHADOW_DY)
        self._shadow.setColor(QColor(0, 0, 0, _SHADOW_ALPHA))
        self._container.setGraphicsEffect(self._shadow)
        root_layout.addWidget(self._container)

        container_layout = QVBoxLayout(self._container)
        container_layout.setContentsMargins(_BORDER, _BORDER, _BORDER, _BORDER)
        container_layout.setSpacing(0)

        # Sección superior: título y contenido.
        self._top = QFrame(self._container)
        self._top.setObjectName("cd_top")
        top_layout = QVBoxLayout(self._top)
        top_layout.setContentsMargins(_PAD, _PAD, _PAD, _PAD)
        top_layout.setSpacing(0)

        title_font = QFont()
        title_font.setFamilies(list(FAMILIAS_FUENTE))
        title_font.setPixelSize(20)
        title_font.setWeight(QFont.Weight.DemiBold)
        self._title_label = QLabel(title, self._top)
        self._title_label.setFont(title_font)
        self._title_label.setWordWrap(True)
        self._title_label.setContentsMargins(0, 0, 0, _TITLE_MB)
        self._title_label.setVisible(bool(title))
        top_layout.addWidget(self._title_label)

        content_font = QFont()
        content_font.setFamilies(list(FAMILIAS_FUENTE))
        content_font.setPixelSize(14)
        self._content_label = QLabel(content, self._top)
        self._content_label.setFont(content_font)
        self._content_label.setWordWrap(True)
        self._content_label.setVisible(bool(content))
        top_layout.addWidget(self._content_label)

        self._custom_content: QWidget | None = None
        self._content_slot = QVBoxLayout()
        self._content_slot.setContentsMargins(0, 0, 0, 0)
        top_layout.addLayout(self._content_slot)

        top_layout.addStretch(1)
        container_layout.addWidget(self._top, 1)

        # Boton bar
        self._btn_bar = QFrame(self._container)
        self._btn_bar.setObjectName("cd_btns")
        btn_layout = QHBoxLayout(self._btn_bar)
        btn_layout.setContentsMargins(_PAD, _PAD, _PAD, _PAD)
        btn_layout.setSpacing(_BTN_SPACING)

        self._primary_btn = self._secondary_btn = self._close_btn = None
        for text, attr, button_id in [
            (primary_button_text, "_primary_btn", BotonDialogoContenido.PRIMARY),
            (secondary_button_text, "_secondary_btn", BotonDialogoContenido.SECONDARY),
            (close_button_text, "_close_btn", BotonDialogoContenido.CLOSE),
        ]:
            if not text:
                continue
            variant = "accent" if default_button == button_id else "default"
            btn = Boton(text, variant=variant, parent=self._btn_bar)
            btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            btn.setFixedHeight(32)
            setattr(self, attr, btn)
            btn_layout.addWidget(btn)

        if self._primary_btn:
            self._primary_btn.clicked.connect(self._al_pulsar_primario)
        if self._secondary_btn:
            self._secondary_btn.clicked.connect(self._al_pulsar_secundario)
        if self._close_btn:
            self._close_btn.clicked.connect(self._al_cerrar_dialogo)

        self._btn_bar.setVisible(bool(primary_button_text or secondary_button_text or close_button_text))
        container_layout.addWidget(self._btn_bar, 0)

        self.setMinimumSize(_MIN_W + _SHADOW_MARGIN * 2, _MIN_H + _SHADOW_MARGIN * 2)
        self.setMaximumSize(_MAX_W + _SHADOW_MARGIN * 2, _MAX_H + _SHADOW_MARGIN * 2)
        self._container.setMinimumSize(_MIN_W, _MIN_H)
        self._container.setMaximumSize(_MAX_W, _MAX_H)

        self._aplicar_estilos()
        app = QApplication.instance()
        if app:
            app.paletteChanged.connect(self._al_cambiar_tema)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]

    def establecer_titulo(self, text: str) -> None:
        self._title_label.setText(text)
        self._title_label.setVisible(bool(text))

    def establecer_contenido(self, text: str) -> None:
        self._content_label.setText(text)
        self._content_label.setVisible(bool(text))

    def establecer_widget_contenido(self, widget: QWidget) -> None:
        if self._custom_content is not None:
            self._content_slot.removeWidget(self._custom_content)
            self._custom_content.setParent(None)
        self._custom_content = widget
        self._content_label.setVisible(False)
        self._content_slot.addWidget(widget)

    # Alias de compatibilidad para código que usa los nombres originales.
    def set_title(self, text: str) -> None:
        self.establecer_titulo(text)

    def set_content(self, text: str) -> None:
        self.establecer_contenido(text)

    def set_content_widget(self, widget: QWidget) -> None:
        self.establecer_widget_contenido(widget)

    @property
    def result(self) -> ContentDialogResult:
        return self._result

    @property
    def primary_button(self) -> Boton | None:
        return self._primary_btn

    @property
    def secondary_button(self) -> Boton | None:
        return self._secondary_btn

    @property
    def close_button(self) -> Boton | None:
        return self._close_btn

    def _calcular_tamano(self) -> None:
        """Calcula el ancho con el texto sin ajustar y la altura con QFontMetrics."""
        # Ancho natural: desactiva temporalmente el ajuste de línea.
        self._content_label.setWordWrap(False)
        self._title_label.setWordWrap(False)
        unwrapped_hint = self._container.sizeHint()
        self._content_label.setWordWrap(True)
        self._title_label.setWordWrap(True)
        self._natural_w = min(max(unwrapped_hint.width(), _MIN_W), _MAX_W)

        # Altura: mide el texto ajustado con QFontMetrics.boundingRect.
        label_w = self._natural_w - _PAD * 2 - _BORDER * 2
        wrap_flags = Qt.TextFlag.TextWordWrap
        top_h = _PAD
        if self._title_label.text():
            title_rect = self._title_label.fontMetrics().boundingRect(
                QRect(0, 0, label_w, 0), wrap_flags, self._title_label.text()
            )
            top_h += title_rect.height() + _TITLE_MB
        if self._content_label.text():
            content_rect = self._content_label.fontMetrics().boundingRect(
                QRect(0, 0, label_w, 0), wrap_flags, self._content_label.text()
            )
            top_h += content_rect.height()
        top_h += _PAD
        btn_h = self._btn_bar.sizeHint().height()
        self._natural_h = min(max(top_h + btn_h + _BORDER * 2, _MIN_H), _MAX_H)

        self.setFixedSize(self._natural_w + _SHADOW_MARGIN * 2, self._natural_h + _SHADOW_MARGIN * 2)
        self._container.setFixedSize(self._natural_w, self._natural_h)

    def show_dialog(self) -> None:
        parent = self._host

        self._smoke = CapaSombra(parent)
        self._smoke.setGeometry(parent.rect())
        self._smoke.show()
        self._smoke.raise_()
        parent.installEventFilter(self)

        self._calcular_tamano()
        self._centrar_en_pantalla(0)

        self.show()
        self.activateWindow()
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
        centre = self._host.mapToGlobal(self._host.rect().center())
        x = centre.x() - self.width() // 2
        y = centre.y() - self.height() // 2 + y_offset
        self.move(x, y)
        self._center_y = centre.y() - self.height() // 2

    @override
    def eventFilter(self, a0: QObject | None, a1: QEvent | None) -> bool:
        if a0 is self._host and a1 is not None and a1.type() in (QEvent.Type.Resize, QEvent.Type.Move):
            if self._smoke and a1.type() == QEvent.Type.Resize:
                self._smoke.setGeometry(self._host.rect())
            self._centrar_en_pantalla(0)
        return super().eventFilter(a0, a1)

    def _reproducir_apertura(self) -> None:
        group = QParallelAnimationGroup(self)

        slide_anim = QPropertyAnimation(self, b"slide_offset")
        slide_anim.setDuration(_OPEN_SLIDE_MS)
        slide_anim.setStartValue(_SLIDE_OFFSET)
        slide_anim.setEndValue(0)
        slide_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        group.addAnimation(slide_anim)

        opacity_anim = QPropertyAnimation(self, b"windowOpacity")
        opacity_anim.setDuration(_OPEN_OPACITY_MS)
        opacity_anim.setStartValue(0.0)
        opacity_anim.setEndValue(1.0)
        group.addAnimation(opacity_anim)

        smoke_anim = QPropertyAnimation(self._smoke, b"smoke_opacity")
        smoke_anim.setDuration(_OPEN_OPACITY_MS)
        smoke_anim.setStartValue(0.0)
        smoke_anim.setEndValue(1.0)
        group.addAnimation(smoke_anim)

        group.finished.connect(self.opened.emit)
        self._anim = group
        group.start()

    def _reproducir_cierre(self) -> None:
        group = QParallelAnimationGroup(self)

        opacity_anim = QPropertyAnimation(self, b"windowOpacity")
        opacity_anim.setDuration(_CLOSE_MS)
        opacity_anim.setStartValue(1.0)
        opacity_anim.setEndValue(0.0)
        group.addAnimation(opacity_anim)

        smoke_anim = QPropertyAnimation(self._smoke, b"smoke_opacity")
        smoke_anim.setDuration(_CLOSE_MS)
        smoke_anim.setStartValue(1.0)
        smoke_anim.setEndValue(0.0)
        group.addAnimation(smoke_anim)

        group.finished.connect(self._al_finalizar_cierre)
        self._anim = group
        group.start()

    def _al_finalizar_cierre(self) -> None:
        if self._host:
            self._host.removeEventFilter(self)
        if self._smoke:
            self._smoke.hide()
            self._smoke.setParent(None)
            self._smoke = None
        self.closed.emit(self._result)
        self.hide()
        self._is_closing = False

    def _al_pulsar_primario(self) -> None:
        self._result = ContentDialogResult.PRIMARY
        self.primary_button_click.emit()
        self.hide_dialog()

    def _al_pulsar_secundario(self) -> None:
        self._result = ContentDialogResult.SECONDARY
        self.secondary_button_click.emit()
        self.hide_dialog()

    def _al_cerrar_dialogo(self) -> None:
        self._result = ContentDialogResult.NONE
        self.close_button_click.emit()
        self.hide_dialog()

    @override
    def keyPressEvent(self, a0: QKeyEvent | None) -> None:
        if a0 is None:
            return
        if a0.key() == Qt.Key.Key_Escape:
            self._al_cerrar_dialogo()
        elif a0.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            match self._default_button:
                case BotonDialogoContenido.PRIMARY if self._primary_btn:
                    self._al_pulsar_primario()
                case BotonDialogoContenido.SECONDARY if self._secondary_btn:
                    self._al_pulsar_secundario()
                case BotonDialogoContenido.CLOSE if self._close_btn:
                    self._al_cerrar_dialogo()
                case _:
                    pass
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
            f"#cd_bg {{ background: {bg}; border: {_BORDER}px solid {stroke}; border-radius: {_RADIUS}px; }}"
        )
        self._top.setStyleSheet(
            f"#cd_top {{ background: {tokens['layer_alt']};"
            f" border-bottom: 1px solid {tokens['card_stroke_default']};"
            f" border-top-left-radius: {inner_radius}px; border-top-right-radius: {inner_radius}px; }}"
        )
        self._btn_bar.setStyleSheet(
            f"#cd_btns {{ background: {bg};"
            f" border-bottom-left-radius: {inner_radius}px; border-bottom-right-radius: {inner_radius}px; }}"
        )
        self._title_label.setStyleSheet(f"color: {tokens['text_primary']}")
        self._content_label.setStyleSheet(f"color: {tokens['text_primary']}")
