from collections.abc import Callable
from typing import Any, override

import PyQt6.QtCore as QtCore
from PyQt6.QtCore import (
    QEasingCurve,
    QEvent,
    QObject,
    QPoint,
    QPropertyAnimation,
    QRect,
    Qt,
    QTimer,
)
from PyQt6.QtGui import QCursor, QGuiApplication
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QWidget

from nucleo.ayudante_barra import EstadoGlobal
from nucleo.utilidades.win32.backdrop import enable_blur

# pyqtProperty exists at runtime but is missing from the PyQt6 type stubs
pyqtProperty: Callable[..., Any] = getattr(QtCore, "pyqtProperty")


class AyudaEmergente(QFrame):
    """Ayuda emergente con estilo y animaciones de aparición y desvanecimiento."""

    _active_tooltip: AyudaEmergente | None = None  # Class-level reference to the currently visible tooltip
    _tooltip_pool: list[AyudaEmergente] = []  # Pool of reusable tooltip instances
    _pool_size_limit = 5  # Maximum number of tooltips to keep in pool

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setWindowFlags(Qt.WindowType.ToolTip | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet("background: transparent;")
        self._opacity = 0.0
        self._slide_offset: float = 0
        self._base_pos: QPoint | None = None
        self._is_destroyed = False
        self.position: str | None = None  # 'top', 'bottom', or None for auto

        # Create label for text content
        self.label = QLabel()
        self.label.setProperty("class", "tooltip dark" if EstadoGlobal.es_modo_oscuro() else "tooltip")

        # cast to int for margins
        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.addWidget(self.label)
        self.aplicar_hoja_estilos()

        self.fade_in_animation: QPropertyAnimation | None = None
        self.fade_out_animation: QPropertyAnimation | None = None
        self.slide_in_animation: QPropertyAnimation | None = None
        self.slide_out_animation: QPropertyAnimation | None = None

        self.hide_timer = QTimer(self)
        self.hide_timer.setSingleShot(True)
        self.hide_timer.timeout.connect(self.iniciar_desvanecimiento)

        self._fade_out_done = False
        self._slide_out_done = False

    def _crear_animaciones(
        self,
    ) -> tuple[QPropertyAnimation, QPropertyAnimation, QPropertyAnimation, QPropertyAnimation]:
        """Lazy initialization of animation objects to reduce memory usage."""
        if (
            self.fade_in_animation is None
            or self.fade_out_animation is None
            or self.slide_in_animation is None
            or self.slide_out_animation is None
        ):
            # Fade animation
            self.fade_in_animation = QPropertyAnimation(self, b"opacity")
            self.fade_in_animation.setDuration(200)
            self.fade_in_animation.setStartValue(0.0)
            self.fade_in_animation.setEndValue(1.0)
            self.fade_in_animation.setEasingCurve(QEasingCurve.Type.OutCubic)

            self.fade_out_animation = QPropertyAnimation(self, b"opacity")
            self.fade_out_animation.setDuration(200)
            self.fade_out_animation.setStartValue(1.0)
            self.fade_out_animation.setEndValue(0.0)
            self.fade_out_animation.setEasingCurve(QEasingCurve.Type.InCubic)
            self.fade_out_animation.finished.connect(self._al_terminar_desvanecimiento)

            # Slide animation
            self.slide_in_animation = QPropertyAnimation(self, b"slide_offset")
            self.slide_in_animation.setDuration(200)
            self.slide_in_animation.setStartValue(10)
            self.slide_in_animation.setEndValue(0)
            self.slide_in_animation.setEasingCurve(QEasingCurve.Type.OutCubic)

            self.slide_out_animation = QPropertyAnimation(self, b"slide_offset")
            self.slide_out_animation.setDuration(200)
            self.slide_out_animation.setStartValue(0)
            self.slide_out_animation.setEndValue(10)
            self.slide_out_animation.setEasingCurve(QEasingCurve.Type.InCubic)
            self.slide_out_animation.finished.connect(self._al_terminar_deslizamiento)
        return self.fade_in_animation, self.fade_out_animation, self.slide_in_animation, self.slide_out_animation

    def limpiar_animaciones(self):
        """Clean up animation objects to free memory."""
        if self.fade_in_animation is not None:
            self.fade_in_animation.stop()
            self.fade_in_animation.deleteLater()
            self.fade_in_animation = None

        if self.fade_out_animation is not None:
            self.fade_out_animation.stop()
            self.fade_out_animation.deleteLater()
            self.fade_out_animation = None

        if self.slide_in_animation is not None:
            self.slide_in_animation.stop()
            self.slide_in_animation.deleteLater()
            self.slide_in_animation = None

        if self.slide_out_animation is not None:
            self.slide_out_animation.stop()
            self.slide_out_animation.deleteLater()
            self.slide_out_animation = None

    @classmethod
    def obtener_o_crear_ayuda(cls) -> AyudaEmergente:
        """Get a tooltip from the pool or create a new one."""
        if cls._tooltip_pool:
            tooltip = cls._tooltip_pool.pop()
            tooltip._is_destroyed = False
            tooltip.label.setProperty("class", "tooltip dark" if EstadoGlobal.es_modo_oscuro() else "tooltip")
            tooltip.setStyleSheet(EstadoGlobal.hoja_estilos())
            return tooltip
        return cls()

    @classmethod
    def devolver_al_grupo(cls, tooltip: AyudaEmergente) -> None:
        """Return a tooltip to the pool for reuse."""
        if len(cls._tooltip_pool) < cls._pool_size_limit and not tooltip._is_destroyed:
            tooltip.hide()
            tooltip.limpiar_animaciones()
            tooltip._is_destroyed = False
            cls._tooltip_pool.append(tooltip)
        else:
            tooltip._is_destroyed = True
            tooltip.limpiar_animaciones()
            tooltip.deleteLater()

    def aplicar_hoja_estilos(self):
        """Apply the tooltip stylesheet from GlobalState."""
        self.setStyleSheet(EstadoGlobal.hoja_estilos())

    def obtener_opacidad(self) -> float:
        return self._opacity

    def establecer_opacidad(self, opacity: float) -> None:
        self._opacity = opacity
        self.setWindowOpacity(opacity)

    opacity: float = pyqtProperty(float, obtener_opacidad, establecer_opacidad)

    def obtener_desplazamiento(self) -> float:
        return self._slide_offset

    def establecer_desplazamiento(self, offset: float) -> None:
        self._slide_offset = offset
        if self._base_pos is not None:
            self.move(self._base_pos.x(), self._base_pos.y() + int(offset))

    slide_offset: float = pyqtProperty(float, obtener_desplazamiento, establecer_desplazamiento)

    def actualizar_contenido(self, text: str) -> None:
        """Update tooltip content without hiding it."""
        if self.label.text() != text:
            self.label.setText(text)
            self.adjustSize()
            if self.isVisible() and self._base_pos is not None:
                self.move(self._base_pos.x(), self._base_pos.y() + int(self._slide_offset))

    def calcular_posicion(self, widget_geometry: QRect, top_level_geometry: QRect | None = None) -> QPoint:
        """Calculate tooltip position based on widget geometry and screen bounds."""
        if top_level_geometry is None:
            top_level_geometry = widget_geometry

        # Center horizontally on widget
        x = widget_geometry.center().x() - (self.width() // 2)

        # Get dynamic offset
        opts = EstadoGlobal.opciones_tooltip()
        offset = opts.offset if opts else 5

        screen = QGuiApplication.screenAt(widget_geometry.center()) or QGuiApplication.primaryScreen()
        if screen is None:
            return QPoint(x, top_level_geometry.bottom() + offset)
        screen_geometry = screen.geometry()

        # Position vertically based on top level window (Bar or Popup)
        space_below = screen_geometry.bottom() - top_level_geometry.bottom()
        space_above = top_level_geometry.top() - screen_geometry.top()

        if self.position == "top":
            # Force top position if there's space, otherwise fallback to bottom
            if space_above >= self.height() + offset:
                y = top_level_geometry.top() - self.height() - offset
            else:
                y = top_level_geometry.bottom() + offset
        elif self.position == "bottom":
            # Force bottom position if there's space, otherwise fallback to top
            if space_below >= self.height() + offset:
                y = top_level_geometry.bottom() + offset
            else:
                y = top_level_geometry.top() - self.height() - offset
        else:
            # Auto: prefer below, but above if no space
            if space_below >= self.height() + offset:
                y = top_level_geometry.bottom() + offset
            elif space_above >= self.height() + offset:
                y = top_level_geometry.top() - self.height() - offset
            else:
                y = top_level_geometry.bottom() + offset  # Default to below

        # Clamp to screen bounds
        x = max(screen_geometry.left(), min(x, screen_geometry.right() - self.width()))
        y = max(screen_geometry.top(), min(y, screen_geometry.bottom() - self.height()))

        return QPoint(x, y)

    @classmethod
    def ocultar_activas(cls) -> None:
        if cls._active_tooltip is not None:
            cls._active_tooltip.hide()

    def mostrar_ayuda_emergente(
        self,
        text: str,
        widget_geometry: QRect | None = None,
        top_level_geometry: QRect | None = None,
        duration: int | None = None,
    ) -> None:
        """Show tooltip centered below or above the widget."""
        if AyudaEmergente._active_tooltip and AyudaEmergente._active_tooltip is not self:
            AyudaEmergente._active_tooltip.hide()
        AyudaEmergente._active_tooltip = self

        self.label.setText(text)
        self.adjustSize()

        if widget_geometry is None or widget_geometry.isNull():
            return
        self._base_pos = self.calcular_posicion(widget_geometry, top_level_geometry)
        self.move(self._base_pos.x(), self._base_pos.y())

        self._iniciar_animaciones(fade_in=True)
        self.show()

        opts = EstadoGlobal.opciones_tooltip()
        if opts and opts.blur_effect and opts.blur_effect.enabled:
            blur_cfg = opts.blur_effect
            enable_blur(
                self.winId(),
                DarkMode=blur_cfg.dark_mode,
                RoundCorners=blur_cfg.round_corners,
                RoundCornersType=blur_cfg.round_corners_type,
                BorderColor=blur_cfg.border_color,
            )

        if duration:
            self.hide_timer.start(duration)

    def iniciar_desvanecimiento(self):
        self._iniciar_animaciones(fade_in=False)

    def _iniciar_animaciones(self, fade_in: bool = True) -> None:
        """Helper to start both fade and slide animations together."""
        if self._is_destroyed:
            return

        # Ensure animations are created before using them
        fade_in_animation, fade_out_animation, slide_in_animation, slide_out_animation = (
            self._crear_animaciones()
        )

        if fade_in:
            fade_out_animation.stop()
            slide_out_animation.stop()
            self.establecer_opacidad(0.0)
            self.establecer_desplazamiento(10)
            fade_in_animation.start()
            slide_in_animation.start()
        else:
            self.hide_timer.stop()
            fade_in_animation.stop()
            slide_in_animation.stop()
            fade_out_animation.setStartValue(self.windowOpacity())
            fade_out_animation.setEndValue(0.0)
            slide_out_animation.setStartValue(self._slide_offset)
            slide_out_animation.setEndValue(10)
            self._fade_out_done = False
            self._slide_out_done = False
            fade_out_animation.start()
            slide_out_animation.start()

    def _al_terminar_desvanecimiento(self):
        self._fade_out_done = True
        self._comprobar_ocultacion_completa()

    def _al_terminar_deslizamiento(self):
        self._slide_out_done = True
        self._comprobar_ocultacion_completa()

    def _comprobar_ocultacion_completa(self):
        if self._fade_out_done and self._slide_out_done:
            self.hide()
            if AyudaEmergente._active_tooltip is self:
                AyudaEmergente._active_tooltip = None
            AyudaEmergente.devolver_al_grupo(self)


class FiltroEventosAyudaEmergente(QObject):
    """Event filter that shows/hides a custom tooltip with delay."""

    def __init__(
        self,
        widget: QWidget,
        tooltip_text: str,
        delay: int,
        position: str | None = None,
        parent: QObject | None = None,
    ):
        super().__init__(parent)
        self.widget = widget
        self.tooltip_text = tooltip_text
        self.tooltip: AyudaEmergente | None = None
        self.hover_delay = delay
        self.position = position  # 'top', 'bottom', or None for auto
        self.hide_timer = QTimer(self)
        self.hide_timer.setSingleShot(True)
        self.hide_timer.timeout.connect(self._ocultar_ayuda)
        self._app_event_filter_installed = False
        self._mouse_inside = False
        self.poll_timer = QTimer(self)
        self.poll_timer.setInterval(50)
        self.poll_timer.timeout.connect(self._comprobar_posicion_raton)
        self.hover_timer = QTimer(self)
        self.hover_timer.setSingleShot(True)
        self.hover_timer.timeout.connect(self._al_terminar_temporizador_hover)

    def _quitar_filtro_eventos_aplicacion(self) -> None:
        if self._app_event_filter_installed:
            app = QGuiApplication.instance()
            if app is not None:
                app.removeEventFilter(self)
            self._app_event_filter_installed = False

    def cleanup(self):
        """Clean up resources when the event filter is no longer needed."""
        self.hide_timer.stop()
        self.poll_timer.stop()
        self.hover_timer.stop()

        self._quitar_filtro_eventos_aplicacion()

        if self.tooltip and self.tooltip.isVisible():
            self.tooltip.iniciar_desvanecimiento()
        self.tooltip = None

    def _al_terminar_temporizador_hover(self):
        if self._mouse_inside:
            self.mostrar_ayuda_emergente()

    def mostrar_ayuda_emergente(self):
        if not self.tooltip:
            self.tooltip = AyudaEmergente.obtener_o_crear_ayuda()
            self.tooltip.position = self.position  # Set position preference

        # Update content if tooltip is visible, otherwise show it
        if self.tooltip.isVisible():
            self.tooltip.actualizar_contenido(self.tooltip_text)
        else:
            widget_rect = self.widget.rect()
            widget_global_pos = self.widget.mapToGlobal(QPoint(0, 0))
            global_geometry = widget_rect.translated(widget_global_pos)

            geometry = (
                global_geometry
                if (self.widget.isVisible() and widget_rect.width() > 0 and widget_rect.height() > 0)
                else None
            )
            top_level = self.widget.window()
            frame = (
                getattr(top_level, "bar_frame", None) if top_level and top_level.__class__.__name__ == "Barra" else None
            )
            if frame is not None:
                top_level_geometry: QRect = frame.rectangulo_clic().translated(frame.mapToGlobal(QPoint(0, 0)))
            else:
                top_level_geometry = global_geometry

            self.tooltip.mostrar_ayuda_emergente(self.tooltip_text, geometry, top_level_geometry)

        self.hide_timer.stop()
        if not self._app_event_filter_installed:
            app = QGuiApplication.instance()
            if app is not None:
                app.installEventFilter(self)
            self._app_event_filter_installed = True
        self._mouse_inside = True
        self.poll_timer.start()

    def actualizar_texto_ayuda(self, new_text: str) -> None:
        """Update tooltip text without hiding the tooltip if it's currently shown."""
        self.tooltip_text = new_text
        # If tooltip is currently visible, update its content immediately
        if self.tooltip and self.tooltip.isVisible():
            self.tooltip.actualizar_contenido(new_text)

    def _ocultar_ayuda(self):
        if self.tooltip and self.tooltip.isVisible():
            self.tooltip.iniciar_desvanecimiento()
        self._quitar_filtro_eventos_aplicacion()
        self._mouse_inside = False
        self.poll_timer.stop()
        # Clear reference to tooltip so it can be returned to pool
        self.tooltip = None

    def _comprobar_posicion_raton(self):
        pos = QCursor.pos()
        widget_rect = self.widget.rect()
        widget_global_pos = self.widget.mapToGlobal(QPoint(0, 0))
        global_geometry = widget_rect.translated(widget_global_pos)

        if global_geometry.contains(pos):
            self.hide_timer.stop()
            self._mouse_inside = True
        else:
            if not self.hide_timer.isActive():
                self.hide_timer.start(10)
            self._mouse_inside = False

    @override
    def eventFilter(self, a0: QObject | None, a1: QEvent | None) -> bool:
        if not isinstance(a0, QObject) or a1 is None:
            return False
        if a0 is self.widget:
            if a1.type() == QEvent.Type.Enter:
                self._mouse_inside = True
                self.hover_timer.start(self.hover_delay)
                self.hide_timer.stop()
            elif a1.type() == QEvent.Type.Leave:
                self.hover_timer.stop()
                if not self.hide_timer.isActive():
                    self.hide_timer.start(10)  # Always use 10ms for quick hide
                self._mouse_inside = False
            elif a1.type() in (QEvent.Type.MouseButtonPress, QEvent.Type.MouseButtonDblClick, QEvent.Type.FocusIn):
                self.hover_timer.stop()
                self.hide_timer.stop()
                self._ocultar_ayuda()
        # Application-wide mouse move
        if a1.type() == QEvent.Type.MouseMove and self.tooltip and self.tooltip.isVisible():
            self._comprobar_posicion_raton()
        return super().eventFilter(a0, a1)


def set_tooltip(widget: QWidget, text: str, delay: int = 400, position: str | None = None):
    """Set a tooltip to a widget in a declarative way.

    Args:
        widget: The widget to attach the tooltip to.
        text: The tooltip text.
        delay: Tooltip delay in ms, tooltip will show after this delay, default is 400ms.
        position: Optional position preference - 'top' or 'bottom'. If None, auto-positions based on available space.
    """
    if not text:
        return

    existing_filter = getattr(widget, "_tooltip_filter", None)
    if isinstance(existing_filter, FiltroEventosAyudaEmergente):
        existing_filter.actualizar_texto_ayuda(text)
        # Update position if provided
        if position is not None:
            existing_filter.position = position
    else:
        event_filter = FiltroEventosAyudaEmergente(widget, text, delay, position, widget)
        widget.setMouseTracking(True)
        widget.installEventFilter(event_filter)
        setattr(widget, "_tooltip_filter", event_filter)


def show_tooltip_now(widget: QWidget) -> None:
    tooltip_filter = getattr(widget, "_tooltip_filter", None)
    if isinstance(tooltip_filter, FiltroEventosAyudaEmergente):
        tooltip_filter.mostrar_ayuda_emergente()


# Compatibilidad con extensiones que aún importan los nombres originales.
CustomToolTip = AyudaEmergente
TooltipEventFilter = FiltroEventosAyudaEmergente
