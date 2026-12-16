from nucleo.validacion.widgets.base_model import (
    CallbacksConfig,
    CustomBaseModel,
    KeybindingConfig,
)


class BluetoothIconsConfig(CustomBaseModel):
    bluetooth_on: str = "\ue702"
    bluetooth_off: str = "\ue702"
    bluetooth_connected: str = "\ue702"


class BluetoothBatteryIconsConfig(CustomBaseModel):
    empty: str = "\ueba0"
    low: str = "\ueba2"
    medium: str = "\ueba5"
    high: str = "\ueba8"
    full: str = "\uebaa"


class BluetoothDeviceIconsConfig(CustomBaseModel):
    headphones: str = "\ue7f6"
    headset: str = "\ue95b"
    speaker: str = "\ue7f5"
    phone: str = "\ue8ea"
    tablet: str = "\ue70a"
    laptop: str = "\ue7f8"
    computer: str = "\ue950"
    keyboard: str = "\ue765"
    mouse: str = "\ue962"
    controller: str = "\ue7fc"
    watch: str = "\ue918"
    camera: str = "\ue722"
    generic: str = "\ue702"
    battery: BluetoothBatteryIconsConfig = BluetoothBatteryIconsConfig()
    scan: str = "\ue72c"


class BluetoothDeviceAliasConfig(CustomBaseModel):
    name: str
    alias: str


class BluetoothLabelsConfig(CustomBaseModel):
    title: str = "Bluetooth"
    your_devices: str = "Tus dispositivos"
    new_devices: str = "Nuevos dispositivos"
    not_connected: str = "Desconectado"
    connected: str = "Conectado"
    more_settings: str = "Más opciones de Bluetooth"
    connect: str = "Conectar"
    disconnect: str = "Desconectar"
    connecting: str = "Conectando"
    disconnecting: str = "Desconectando"
    pair: str = "Emparejar"
    manage: str = "Administrar"
    power_on: str = "Activado"
    power_off: str = "Desactivado"


class BluetoothMenuConfig(CustomBaseModel):
    blur: bool = True
    round_corners: bool = True
    round_corners_type: str = "normal"
    border_color: str = "System"
    alignment: str = "right"
    direction: str = "down"
    offset_top: int = 6
    offset_left: int = 0
    labels: BluetoothLabelsConfig = BluetoothLabelsConfig()
    device_icons: BluetoothDeviceIconsConfig = BluetoothDeviceIconsConfig()


class BluetoothCallbacksConfig(CallbacksConfig):
    on_left: str = "toggle_menu"


class BluetoothConfig(CustomBaseModel):
    label: str = "\ue702"
    label_alt: str = "\ue702"
    class_name: str = ""
    label_no_device: str = "No hay dispositivos conectados"
    label_device_separator: str = ", "
    max_length: int | None = None
    max_length_ellipsis: str = "..."
    tooltip: bool = True
    icons: BluetoothIconsConfig = BluetoothIconsConfig()
    device_aliases: list[BluetoothDeviceAliasConfig] = []
    keybindings: list[KeybindingConfig] = []
    callbacks: BluetoothCallbacksConfig = BluetoothCallbacksConfig()
    menu_config: BluetoothMenuConfig = BluetoothMenuConfig()
