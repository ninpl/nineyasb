from typing import Any

WIDGET_REGISTRY: dict[str, Any] = {}


def register_widget_class(cls: type[Any]):
    """
    Register a widget class in the global registry.
    The key is generated based on the class module and name.
    """
    module = cls.__module__
    # Remove 'nucleo.widgets.' prefix if present
    if module.startswith("nucleo.widgets."):
        module = module.replace("nucleo.widgets.", "")

    key = f"{module}.{cls.__name__}"
    WIDGET_REGISTRY[key] = cls
