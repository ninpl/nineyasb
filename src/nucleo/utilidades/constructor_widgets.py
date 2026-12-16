import logging
from collections.abc import Mapping
from importlib import import_module
from typing import TYPE_CHECKING, Any

from pydantic import BaseModel, ValidationError
from PyQt6.QtCore import QObject, QThread

from nucleo.utilidades.dialogo_alerta import mostrar_alerta_informativa
from nucleo.utilidades.errores_validacion import formatear_errores_pydantic_yaml
from ajustes import DEFAULT_CONFIG_FILENAME

if TYPE_CHECKING:
    from nucleo.widgets.base import BaseWidget


class ConstructorWidgets(QObject):
    def __init__(self, configuraciones_widgets: Mapping[str, Any]):
        super().__init__()
        self._oyentes_evento_widget: set[type[QThread]] = set()
        self._configuraciones_widgets = configuraciones_widgets
        self._tipos_widget_faltantes: set[str] = set()
        self._nombres_widget_invalidos: set[str] = set()
        self._tipos_widget_invalidos: dict[str, str] = {}
        self._opciones_widget_invalidas: dict[str, str] = {}

    def construir_widgets(self, widget_map: dict[str, list[str]]) -> tuple[dict[str, list[BaseWidget]], set[type[QThread]]]:
        bar_widgets: dict[str, list[BaseWidget]] = {}

        for column, widget_names in widget_map.items():
            built_widgets = [self.construir_widget(widget_name) for widget_name in widget_names]
            bar_widgets[column] = [widget for widget in built_widgets if widget is not None]

        return bar_widgets, self._oyentes_evento_widget

    def construir_widget(self, widget_name: str) -> BaseWidget | None:
        configuracion_widget = self._configuraciones_widgets.get(widget_name, None)

        if (widget_name in self._nombres_widget_invalidos) or (widget_name in self._opciones_widget_invalidas):
            logging.warning("Ignoring construction of invalid widget '%s'", widget_name)
        elif not configuracion_widget:
            self._nombres_widget_invalidos.add(widget_name)
            logging.warning("No widget config could be found for widget '%s", widget_name)
        else:
            try:
                widget_module_str, widget_class_str = configuracion_widget["type"].rsplit(".", 1)
                widget_module = import_module(f"nucleo.widgets.{widget_module_str}")
                widget_cls = getattr(widget_module, widget_class_str)
                widget_schema = getattr(widget_cls, "validation_schema")
                widget_event_listener = getattr(widget_cls, "event_listener")

                if not widget_schema:
                    raise Exception(f"The widget {widget_cls.__name__} has no validation_schema")

                if widget_event_listener:
                    self._oyentes_evento_widget.add(widget_event_listener)

                widget_options = configuracion_widget.get("options", {})

                if not (isinstance(widget_schema, type) and issubclass(widget_schema, BaseModel)):
                    raise Exception(
                        f"The widget {widget_cls.__name__} has an invalid validation_schema (must be a Pydantic V2 model)"
                    )

                try:
                    normalized_instance = widget_schema.model_validate(widget_options)
                    normalized_options = normalized_instance.model_dump()
                    pydantic_config = normalized_instance
                except ValidationError as e:
                    validation_errors = formatear_errores_pydantic_yaml(e)
                    indented_validation_errors = f"\n{validation_errors}".replace("\n", "\n      ")
                    self._opciones_widget_invalidas[widget_name] = indented_validation_errors
                    return None

                # If this widget is a Grouper, proactively collect child listeners so AdministradorBarras can manage them
                try:
                    if widget_cls.__name__ == "GrouperWidget" and widget_module.__name__.endswith("yasb.grouper"):
                        child_names: list[str] = normalized_options.get("widgets") or []
                        self._recopilar_oyentes_anidados(child_names)
                except Exception:
                    logging.debug("WidgetBuilder failed to collect nested listeners for Grouper")

                # Pasa las configuraciones de widgets a GrouperWidget
                if widget_cls.__name__ == "GrouperWidget" and widget_module.__name__.endswith("yasb.grouper"):
                    widget = widget_cls(config=pydantic_config, configuraciones_widgets=self._configuraciones_widgets)
                else:
                    widget = widget_cls(config=pydantic_config)
                widget.widget_name = widget_name
                return widget
            except AttributeError, ValueError, ModuleNotFoundError:
                logging.exception("Failed to import widget with type %s", configuracion_widget["type"])
                self._tipos_widget_invalidos[widget_name] = configuracion_widget["type"]
            except KeyError:
                logging.exception("No type specified for widget '%s'", widget_name)
                self._tipos_widget_faltantes.add(widget_name)
            except Exception:
                logging.exception("Failed to import widget '%s'", widget_name)

    def mostrar_alertas_si_hay_errores(self):
        if self._nombres_widget_invalidos:
            undefined_widgets = "\n".join(
                [f' - The widget "{widget_name}" is undefined.' for widget_name in self._nombres_widget_invalidos]
            )
            logging.error("Failed to add undefined widget(s) %s", undefined_widgets)
            mostrar_alerta_informativa(
                title=f"Failed to add undefined widget(s) in {DEFAULT_CONFIG_FILENAME}",
                msg="Failed to add undefined widget(s) to bar.",
                informative_msg="Please click 'Show Details' to find out more.",
                additional_details=undefined_widgets,
            )
        if self._opciones_widget_invalidas:
            additional_details = "\n".join(
                [
                    (f" - {widget_name}{validation_errors}")
                    for widget_name, validation_errors in self._opciones_widget_invalidas.items()
                ]
            )
            logging.error("Failed to validate widget(s) due to invalid options %s", additional_details)
            mostrar_alerta_informativa(
                title=f"Failed to validate widget(s) in {DEFAULT_CONFIG_FILENAME}",
                msg="Failed to validate widget(s) due to invalid options",
                informative_msg="Please click 'Show Details' to find out more.",
                additional_details=additional_details,
            )

        if self._tipos_widget_invalidos:
            widget_names_and_types = "\n".join(
                [
                    f' - {widget_name} has unknown type "{widget_type}"'
                    for widget_name, widget_type in self._tipos_widget_invalidos.items()
                ]
            )
            logging.error("Failed to build widget(s) due to unknown widget type(s) %s", widget_names_and_types)
            mostrar_alerta_informativa(
                title=f"Failed to build widget(s) in {DEFAULT_CONFIG_FILENAME}",
                msg="Failed to build widget(s) of unknown widget type(s)",
                informative_msg="Click 'Show Details' to find out more.",
                additional_details=widget_names_and_types,
            )
        if self._tipos_widget_faltantes:
            widget_names = "\n".join([f" - {widget_name}" for widget_name in self._tipos_widget_faltantes])
            logging.error("Failed to import widget(s) due to missing widget type(s) %s", widget_names)
            mostrar_alerta_informativa(
                title=f"Failed to import widget(s) in {DEFAULT_CONFIG_FILENAME}",
                msg="Failed to import widget(s) with missing widget type(s)",
                informative_msg="Please click 'Show Details' to find out more.",
                additional_details=f"The following widget(s) have no widget type defined:\n{widget_names}",
            )

    def _recopilar_oyentes_anidados(self, widget_names: list[str]) -> None:
        """Recursively collect event listeners from nested widgets."""
        for name in widget_names:
            try:
                cfg = self._configuraciones_widgets.get(name)
                if not cfg or "type" not in cfg:
                    continue
                module_str, class_str = cfg["type"].rsplit(".", 1)
                mod = import_module(f"nucleo.widgets.{module_str}")
                cls = getattr(mod, class_str)
                listener = getattr(cls, "event_listener", None)
                if listener:
                    self._oyentes_evento_widget.add(listener)
                # If nested grouper, recurse into its configured child names
                if cls.__name__ == "GrouperWidget" and mod.__name__.endswith("yasb.grouper"):
                    child_opts = cfg.get("options", {})
                    child_names: list[str] = child_opts.get("widgets") or []
                    if child_names:
                        self._recopilar_oyentes_anidados(child_names)
            except Exception:
                logging.debug("WidgetBuilder skipped collecting listener for nested widget '%s'", name)
