import logging
import uuid
from contextlib import suppress

from PyQt6.QtCore import QObject, QThread, pyqtSignal, pyqtSlot
from PyQt6.QtGui import QScreen
from PyQt6.QtWidgets import QApplication
from qt_css_engine import TransitionEngine, extract_rules

from nucleo.barra import Barra
from nucleo.ayudante_barra import EstadoGlobal
from nucleo.configuracion import obtener_configuracion, obtener_estilos
from nucleo.eventos.service import ServicioEventos
from nucleo.utilidades.controlador import reiniciar_aplicacion
from nucleo.utilidades.herramientas import obtener_pantalla_por_nombre
from nucleo.utilidades.constructor_widgets import ConstructorWidgets
from nucleo.utilidades.win32.hotkeys import (
    HotkeyBinding,
    HotkeyDispatcher,
    HotkeyListener,
    collect_widget_keybindings,
)
from nucleo.validacion.bar import ConfiguracionBarra
from nucleo.validacion.config import YasbConfig


class AdministradorBarras(QObject):
    styles_modified = pyqtSignal()
    config_modified = pyqtSignal()

    def __init__(self, config: YasbConfig, stylesheet: str):
        super().__init__()
        self.config = config
        self.stylesheet, self.rules = extract_rules(stylesheet)
        self.animation_engine = TransitionEngine(self.rules)
        EstadoGlobal.establecer_hoja_estilos(self.stylesheet)
        EstadoGlobal.establecer_opciones_tooltip(self.config.tooltip)
        self.event_service = ServicioEventos()
        self.widget_event_listeners: set[type[QThread]] = set()
        self.bars: list[Barra] = []
        self.config.bars = {n: bar for n, bar in self.config.bars.items() if bar.enabled}
        self._threads: dict[type[QThread], QThread] = {}
        self._active_listeners = {}
        self._widget_builder = ConstructorWidgets(self.config.widgets)
        self._prev_listeners: set[type[QThread]] = set()
        self._hotkey_listener: HotkeyListener | None = None
        self._hotkey_dispatcher: HotkeyDispatcher | None = None
        self._collected_keybindings: list[HotkeyBinding] = []
        self._registered_hotkey_widgets: set[tuple[str, str]] = set()  # (widget_name, screen_name)

        self.styles_modified.connect(self.al_modificarse_estilos)
        self.config_modified.connect(self.al_modificarse_configuracion)
        app = QApplication.instance()
        if not isinstance(app, QApplication):
            raise RuntimeError("AdministradorBarras requires a running QApplication")
        self._app = app
        self._app.installEventFilter(self.animation_engine)
        self._app.aboutToQuit.connect(self.detener_oyentes_en_hilos)
        self._app.screenAdded.connect(self.al_actualizarse_pantallas)
        self._app.screenRemoved.connect(self.al_actualizarse_pantallas)

    def _desconectar_senales_recarga(self):
        with suppress(TypeError):
            self._app.screenAdded.disconnect(self.al_actualizarse_pantallas)
            self._app.screenRemoved.disconnect(self.al_actualizarse_pantallas)
            self.config_modified.disconnect(self.al_modificarse_configuracion)

    @pyqtSlot()
    def al_modificarse_estilos(self):
        stylesheet = obtener_estilos(mostrar_dialogo_error=True)
        if stylesheet and (stylesheet != self.stylesheet):
            self.stylesheet, new_rules = extract_rules(stylesheet)
            EstadoGlobal.establecer_hoja_estilos(self.stylesheet)
            self.animation_engine.reload_rules(new_rules)
            for bar in self.bars:
                bar.setStyleSheet(self.stylesheet)

    @pyqtSlot()
    def al_modificarse_configuracion(self):
        try:
            config = obtener_configuracion(mostrar_dialogo_error=True)
        except Exception as e:
            logging.error("Error loading config: %s", e)
            return
        if config and (config != self.config):
            # Fields that don't trigger a full application reload
            exclude = {"watch_config", "watch_stylesheet"}

            if config.model_dump(exclude=exclude) != self.config.model_dump(exclude=exclude):
                self.config = config
                self._desconectar_senales_recarga()
                reiniciar_aplicacion("Reloading Application because of config change.")
            else:
                self.config = config
                logging.info("Configuration updated (no reload required).")
            logging.info("Successfully loaded updated config and re-initialised all bars.")

    @pyqtSlot(QScreen)
    def al_actualizarse_pantallas(self, _screen: QScreen) -> None:
        logging.info("Screens updated. Re-initialising all bars.")
        self._desconectar_senales_recarga()
        reiniciar_aplicacion("Reloading Application because of screen update.")

    def iniciar_oyentes_en_hilos(self):
        for listener in self.widget_event_listeners:
            logging.info("Starting %s...", listener.__name__)
            thread = listener()
            thread.start()
            self._threads[listener] = thread

    def detener_oyentes_en_hilos(self):
        # Stop hotkey listener first
        if self._hotkey_listener is not None:
            logging.info("Stopping HotkeyListener...")
            with suppress(Exception):
                self._hotkey_listener.stop()
                self._hotkey_listener.wait(1000)
            self._hotkey_listener = None
            self._hotkey_dispatcher = None

        for listener in self.widget_event_listeners:
            logging.info("Stopping %s...", listener.__name__)
            with suppress(KeyError):
                thread = self._threads[listener]
                stop = getattr(thread, "stop", None)
                if callable(stop):
                    try:
                        stop()
                    except Exception as e:
                        logging.debug("Thread stop() raised for %s: %s", listener.__name__, e)
                try:
                    thread.quit()
                except Exception:
                    pass
                thread.wait(1000)
        self._threads.clear()
        self.widget_event_listeners.clear()

    def inicializar_barras(self, init: bool = False) -> None:
        self._widget_builder = ConstructorWidgets(self.config.widgets)
        primary_screen = QApplication.primaryScreen()
        primary_screen_name = primary_screen.name() if primary_screen else None

        available_screens = QApplication.screens()
        available_screen_names = [screen.name() for screen in available_screens]

        # Collect explicitly assigned screens
        assigned_screens: set[str] = set()
        for bar_config in self.config.bars.values():
            if bar_config.screens != ["*"] and bar_config.screens != ["**"]:
                for screen in bar_config.screens:
                    resolved_name = primary_screen_name if screen == "primary" else screen
                    if resolved_name not in available_screen_names:
                        logging.warning("Screen '%s' from config not found among connected screens.", resolved_name)
                        continue
                    assigned_screens.add(resolved_name)

        # Create bars
        initialized_screens: set[str] = set()
        for bar_name, bar_config in self.config.bars.items():
            if bar_config.screens == ["*"]:
                for screen in available_screens:
                    if screen.name() in assigned_screens:
                        continue
                    self.crear_barra(bar_config, bar_name, screen, init)
                    initialized_screens.add(screen.name())
            elif bar_config.screens == ["**"]:
                for screen in available_screens:
                    self.crear_barra(bar_config, bar_name, screen, init)
                    initialized_screens.add(screen.name())
            else:
                for screen_name in bar_config.screens:
                    resolved_name = primary_screen_name if screen_name == "primary" else screen_name
                    if resolved_name not in available_screen_names:
                        logging.warning("Screen '%s' from config not found among connected screens.", resolved_name)
                        continue
                    screen = obtener_pantalla_por_nombre(resolved_name)
                    if screen:
                        self.crear_barra(bar_config, bar_name, screen, init)
                        initialized_screens.add(screen.name())

        self._initialized_screens = initialized_screens
        self._recopilar_combinaciones_teclas()
        self._iniciar_escucha_teclas_acceso()
        self.iniciar_oyentes_en_hilos()
        self._widget_builder.mostrar_alertas_si_hay_errores()

    def _recopilar_combinaciones_teclas(self) -> None:
        """Collect keybindings from widget configurations used in enabled bars."""
        self._collected_keybindings.clear()
        seen_hotkeys: dict[str, str] = {}

        active_widget_names: set[str] = set()
        for bar_config in self.config.bars.values():
            if bar_config.enabled:
                widgets = bar_config.widgets
                active_widget_names.update(widgets.left + widgets.center + widgets.right)

        pending = list(active_widget_names)
        while pending:
            configuracion_widget = self.config.widgets.get(pending.pop(), {})
            if not isinstance(configuracion_widget, dict):
                continue
            if configuracion_widget.get("type", "").endswith("grouper.GrouperWidget"):
                for child in configuracion_widget.get("options", {}).get("widgets", []):
                    if child not in active_widget_names:
                        active_widget_names.add(child)
                        pending.append(child)

        for widget_name, configuracion_widget in self.config.widgets.items():
            if widget_name not in active_widget_names or not isinstance(configuracion_widget, dict):
                continue

            options = configuracion_widget.get("options", {})
            keybindings = options.get("keybindings", [])

            if not keybindings:
                continue

            bindings = collect_widget_keybindings(widget_name, keybindings)

            for binding in bindings:
                # Check for conflicts
                hotkey_lower = binding.hotkey.lower()
                if hotkey_lower in seen_hotkeys:
                    existing_widget = seen_hotkeys[hotkey_lower]
                    logging.warning(
                        "Hotkey conflict: '%s' is already assigned to '%s', overriding with '%s'",
                        binding.hotkey,
                        existing_widget,
                        widget_name,
                    )
                    # Remove the old binding so the new one actually takes effect
                    self._collected_keybindings = [
                        b for b in self._collected_keybindings if b.hotkey.lower() != hotkey_lower
                    ]
                seen_hotkeys[hotkey_lower] = widget_name
                self._collected_keybindings.append(binding)

    def _iniciar_escucha_teclas_acceso(self) -> None:
        """Start the hotkey listener if keybindings are configured."""
        if not self._collected_keybindings:
            return

        self._hotkey_dispatcher = HotkeyDispatcher()
        self._hotkey_listener = HotkeyListener(
            self._collected_keybindings,
            self._hotkey_dispatcher,
            self._initialized_screens,
        )
        self._hotkey_listener.start()
        logging.info("Starting HotkeyListener...")

    def crear_barra(self, config: ConfiguracionBarra, name: str, screen: QScreen, init: bool = False) -> None:
        screen_name = screen.name().replace("\\", "").replace(".", "")
        bar_id = f"{name}_{screen_name}_{str(uuid.uuid4())[:8]}"
        bar_widgets, widget_event_listeners = self._widget_builder.construir_widgets(config.widgets.model_dump())

        # Set screen_name on all widgets and disable duplicate hotkey handlers
        widgets_with_keybindings = {
            name
            for name, cfg in self.config.widgets.items()
            if isinstance(cfg, dict) and cfg.get("options", {}).get("keybindings")
        }
        for widget_list in bar_widgets.values():
            for widget in widget_list:
                widget.screen_name = screen.name()
                if widget.widget_name in widgets_with_keybindings:
                    key = (widget.widget_name, screen.name())
                    if key in self._registered_hotkey_widgets:
                        widget.hotkey_enabled = False
                        logging.info(
                            "%s on screen %s already has hotkey handler registered from another bar.",
                            widget.widget_name,
                            screen.name(),
                        )
                    else:
                        self._registered_hotkey_widgets.add(key)

        self.widget_event_listeners = self.widget_event_listeners.union(widget_event_listeners)
        self.bars.append(
            Barra(
                bar_id=bar_id,
                bar_name=name,
                bar_screen=screen,
                stylesheet=self.stylesheet,
                widgets=bar_widgets,
                config=config,
                init=init,
            )
        )
