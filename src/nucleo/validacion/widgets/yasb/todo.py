from typing import Literal

from pydantic import Field

from nucleo.validacion.widgets.base_model import (
    CallbacksConfig,
    CustomBaseModel,
    KeybindingConfig,
)


class CategoryConfig(CustomBaseModel):
    label: str


class TodoIconsConfig(CustomBaseModel):
    add: str = "Nueva tarea"
    edit: str = "Editar"
    delete: str = "Eliminar"
    date: str = "\ue641"
    category: str = "\uf412"
    checked: str = "\udb80\udd34"
    unchecked: str = "\udb80\udd30"
    sort: str = "\ueab4"
    no_tasks: str = "\uf4a0"


class TodoMenuConfig(CustomBaseModel):
    blur: bool = True
    round_corners: bool = True
    round_corners_type: Literal["normal", "small"] = "normal"
    border_color: str = "system"
    alignment: str = "left"
    direction: str = "down"
    offset_top: int = 6
    offset_left: int = 0


class CallbacksTodoConfig(CallbacksConfig):
    on_left: str = "toggle_menu"
    on_middle: str = "do_nothing"
    on_right: str = "toggle_label"


class TodoConfig(CustomBaseModel):
    label: str = "\uf4a0 {count}/{completed}"
    label_alt: str = "\uf4a0 Tareas: {count}"
    data_path: str = ""
    menu: TodoMenuConfig = TodoMenuConfig()
    icons: TodoIconsConfig = TodoIconsConfig()
    categories: dict[str, CategoryConfig] = Field(
        default={
            "default": CategoryConfig(label="General"),
            "urgent": CategoryConfig(label="Urgente"),
            "important": CategoryConfig(label="Importante"),
            "soon": CategoryConfig(label="Completar pronto"),
            "today": CategoryConfig(label="Fin del día"),
        }
    )
    keybindings: list[KeybindingConfig] = []
    callbacks: CallbacksTodoConfig = CallbacksTodoConfig()
