# Configuración del widget: Bluetooth

Muestra el estado de Bluetooth y los dispositivos.

**Solo necesitas la configuración mínima de abajo.** Todas las opciones tienen un valor predeterminado; omite las que no quieras cambiar. El ejemplo completo posterior sirve como referencia de esos valores y no hace falta copiarlo en tu configuración.

**Iconos:** Los glifos predeterminados (iconos de la barra, `icons`, `device_icons` de la ventana emergente, batería y búsqueda) usan **Segoe Fluent Icons**. Define `font-family: 'Segoe Fluent Icons'` en CSS para esos elementos o cambia las cadenas de iconos en la configuración si prefieres otra fuente.


| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `label` | string | `"\ue702"` | Plantilla de texto del widget de la barra. |
| `label_alt` | string | `"\ue702"` | Plantilla de texto alternativa. |
| `class_name` | string | `""` | Clase CSS adicional del widget. |
| `label_no_device` | string | `"No devices connected"` | Texto de `{device_name}` cuando no hay dispositivos conectados. |
| `label_device_separator` | string | `", "` | Separador entre los nombres de dispositivos. |
| `max_length` | integer | `null` | Longitud máxima de la etiqueta antes de recortarla. |
| `max_length_ellipsis` | string | `"..."` | Texto de puntos suspensivos que se añade al recortar. |
| `tooltip` | boolean | `true` | Muestra la ayuda emergente al pasar el cursor. |
| `icons` | dict | [Ver más abajo](#icons-options) | Iconos de la barra para los estados activado, desactivado y conectado (Segoe Fluent de forma predeterminada; los tres usan `\ue702`). |
| `device_aliases` | list | `[]` | Cambia el nombre de los dispositivos en la etiqueta de la barra. Cada elemento requiere dos claves de texto: `name` (nombre que informa Windows) y `alias` (nombre que se mostrará). |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Atajos de teclado](../Keybindings.md). |
| `callbacks` | dict | [Ver más abajo](#callbacks) | Acciones del ratón (`on_middle` y `on_right` ejecutan `do_nothing` de forma predeterminada). |
| `menu_config` | dict | [Ver más abajo](#menu-config) | Opciones del menú emergente. También puedes definir parcialmente las claves anidadas (`labels`, `device_icons`, etc.) y cambiar solo lo que necesites. |

<a id="icons-options"></a>
## Opciones de iconos

La opción `icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
icons:
  bluetooth_on: "\ue702"
  bluetooth_off: "\ue702"
  bluetooth_connected: "\ue702"
```

<a id="minimal-configuration"></a>
## Configuración mínima

Añade solo las claves que quieras cambiar. Las demás conservan sus valores predeterminados.

```yaml
bluetooth:
  type: "yasb.bluetooth.BluetoothWidget"
  options:
    label: "<span>{icon}</span> {device_count}"
    label_alt: "<span>{icon}</span> {device_name}"
    callbacks:
      on_left: "toggle_menu"
      on_right: "toggle_label"
    menu_config:
      blur: true
      alignment: "center"
```

## Configuración completa

Complete configuration para copy/paste o comparison. You do **not** need this block para a working widget, el minimal config already uses these values.

```yaml
bluetooth:
  type: "yasb.bluetooth.BluetoothWidget"
  options:
    label: "<span>{icon}</span>"
    label_alt: "<span>{icon}</span>"
    class_name: ""
    label_no_device: "No devices connected"
    label_device_separator: ", "
    max_length: null
    max_length_ellipsis: "..."
    tooltip: true
    icons:
      bluetooth_on: "\ue702"
      bluetooth_off: "\ue702"
      bluetooth_connected: "\ue702"
    device_aliases: []
    keybindings: []
    callbacks:
      on_left: "toggle_menu"
      on_middle: "do_nothing"
      on_right: "do_nothing"
    menu_config:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "System"
      alignment: "right"
      direction: "down"
      offset_top: 6
      offset_left: 0
      labels:
        title: "Bluetooth"
        your_devices: "Your devices"
        new_devices: "New devices"
        not_connected: "Not connected"
        connected: "Connected"
        more_settings: "More Bluetooth settings"
        connect: "Connect"
        disconnect: "Disconnect"
        connecting: "Connecting"
        disconnecting: "Disconnecting"
        pair: "Pair"
        manage: "Manage"
        power_on: "On"
        power_off: "Off"
      device_icons:
        headphones: "\ue7f6"
        headset: "\ue95b"
        speaker: "\ue7f5"
        phone: "\ue8ea"
        tablet: "\ue70a"
        laptop: "\ue7f8"
        computer: "\ue950"
        keyboard: "\ue765"
        mouse: "\ue962"
        controller: "\ue7fc"
        watch: "\ue918"
        camera: "\ue722"
        generic: "\ue702"
        battery:
          empty: "\ueba0"
          low: "\ueba2"
          medium: "\ueba5"
          high: "\ueba8"
          full: "\uebaa"
        scan: "\ue72c"
```

### Marcadores de etiquetas

| Placeholder | Descripción |
|-------------|-------------|
| `{icon}` | Bar icon (`bluetooth_on` / `bluetooth_off` / `bluetooth_connected`). |
| `{device_name}` | Connected device names (or `label_no_device`). |
| `{device_count}` | Number of connected devices. |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_menu"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_menu` - open/close el Bluetooth devices popup
- `toggle_label` - switch between `label` y `label_alt`
- `exec cmd.exe /c start ms-settings:bluetooth` - open Windows Bluetooth settings

<a id="menu-config"></a>
## Configuración del menú

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `blur` | boolean | `true` | Acrylic blur en el popup. |
| `round_corners` | boolean | `true` | Rounded popup corners. |
| `round_corners_type` | string | `"normal"` | Corner style. |
| `border_color` | string | `"System"` | Popup border color. |
| `alignment` | string | `"right"` | `left` / `right` / `center`. |
| `direction` | string | `"down"` | `up` / `down`. |
| `offset_top` | integer | `6` | Vertical offset. |
| `offset_left` | integer | `0` | Horizontal offset. |
| `labels` | object | see defaults | Textos de la ventana emergente (`title`, `your_devices`, `new_devices`, `not_connected`, `connected`, `more_settings`, `connect`, `disconnect`, `connecting`, `disconnecting`, `pair`, `manage`, `power_on`, `power_off`). Puedes cambiar solo algunas claves; el resto conserva los valores predeterminados. |
| `device_icons` | dict | see defaults | Iconos según el tipo de dispositivo (`headphones`, `headset`, `speaker`, `phone`, `tablet`, `laptop`, `computer`, `keyboard`, `mouse`, `controller`, `watch`, `camera`, `generic`), el icono `scan` para buscar dispositivos y los iconos `battery` (`empty`, `low`, `medium`, `high`, `full`). Se usa Segoe Fluent Icons de forma predeterminada. |


### Cómo funciona

La barra y la ventana emergente usan las API Bluetooth de Windows para consultar el estado de la radio, los dispositivos emparejados, la conexión y la batería, si está disponible, además de buscar dispositivos nuevos. Al abrir la ventana se actualiza la lista de dispositivos emparejados. El icono de búsqueda inicia una exploración Bluetooth de dispositivos cercanos no emparejados, que puede tardar más.

**Conectar y desconectar** funciona de otra manera y solo se aplica a auriculares, cascos y altavoces Bluetooth clásicos. Windows no ofrece una opción pública y fiable para que las aplicaciones conecten directamente estos dispositivos de audio. El widget solicita la reconexión o desconexión a los puntos de conexión de audio de Core Audio, el mismo sistema que usa la configuración de sonido de Windows, y espera a que se actualice su estado.

Esto **no** carga ni descarga controladores, ni desconecta físicamente el adaptador. No se instala ni sustituye nada: se solicita al filtro de audio Bluetooth ya disponible que conecte o desconecte el dispositivo, igual que hace Windows.

**Limitations worth knowing:**

- Conectar o desconectar solo se aplica a dispositivos de audio clásicos (auriculares, cascos o altavoces). Para teléfonos, teclados, ratones y mandos, usa **Emparejar** o **Administrar**, que abre la configuración Bluetooth de Windows.
- Después de conectar o desconectar, la interfaz puede tardar unos segundos en reflejar el nuevo estado de los dispositivos de audio mientras Windows lo actualiza.
- El estado de la lista sigue los eventos de conexión de Windows. El audio puede aparecer conectado o desconectado antes de que cambie el indicador Bluetooth ACL. El widget prioriza el estado Bluetooth en tiempo real y usa el estado del audio para saber cuándo termina una acción.


## Clases de estilo disponibles

```css
.bluetooth-widget {}
.bluetooth-widget.your_class {}
.bluetooth-widget .widget-container {}
.bluetooth-widget .label {}
.bluetooth-widget .label.alt {}
.bluetooth-widget .icon {}

/* Las clases de estado se aplican a .icon y .label */
.bluetooth-widget .icon.bt-off,
.bluetooth-widget .label.bt-off {}
.bluetooth-widget .icon.bt-on,
.bluetooth-widget .label.bt-on {}
.bluetooth-widget .icon.bt-connected,
.bluetooth-widget .label.bt-connected {}
```

<a id="clases-de-estilo-disponibles-for-the-menu"></a>
## Clases de estilo disponibles para el menú

```css
.bluetooth-menu {}
.bluetooth-menu .header {}
.bluetooth-menu .header .title {}
.bluetooth-menu .header .power-button {}
.bluetooth-menu .header .power-button:checked {}
.bluetooth-menu .header .progress-bar {}
.bluetooth-menu .error-message {}
.bluetooth-menu .bluetooth-list {}
.bluetooth-menu .section {}
.bluetooth-menu .section-title {}
.bluetooth-menu .bluetooth-item {}
.bluetooth-menu .bluetooth-item.active {}
.bluetooth-menu .bluetooth-item .icon {}
.bluetooth-menu .bluetooth-item .name {}
.bluetooth-menu .bluetooth-item .status {}
.bluetooth-menu .bluetooth-item .battery {}
.bluetooth-menu .bluetooth-item .battery-icon {}
.bluetooth-menu .bluetooth-item .battery-icon.empty {}
.bluetooth-menu .bluetooth-item .battery-icon.low {}
.bluetooth-menu .bluetooth-item .battery-icon.medium {}
.bluetooth-menu .bluetooth-item .battery-icon.high {}
.bluetooth-menu .bluetooth-item .battery-icon.full {}
.bluetooth-menu .bluetooth-item .controls-container {}
.bluetooth-menu .bluetooth-item .connect {}
.bluetooth-menu .footer {}
.bluetooth-menu .footer .settings-button {}
.bluetooth-menu .footer .scan-icon {}
```

## Ejemplo de estilos

```css
.bluetooth-widget .icon.bt-off,
.bluetooth-widget .label.bt-off {
    color: #888;
}
.bluetooth-widget .icon.bt-on,
.bluetooth-widget .label.bt-on {
    color: #4cc2ff;
}
.bluetooth-widget .icon.bt-connected,
.bluetooth-widget .label.bt-connected {
    color: #00c800;
}
.bluetooth-menu {
    background: rgba(28, 28, 28, 0.6);
    min-width: 360px;
    min-height: 480px;
}
.bluetooth-menu .header {
    padding: 12px;
    background-color: rgba(0, 0, 0, 0.2);
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.bluetooth-menu .header .title {
    font-size: 14px;
    font-weight: 600;
    color: white;
}
.bluetooth-menu .header .power-button {
    background-color: rgba(255, 255, 255, 0.12);
    border: none;
    border-radius: 4px;
    color: #fff;
    font-size: 11px;
    font-weight: 600;
    padding: 4px 14px;
    margin-left: 8px;
}
.bluetooth-menu .header .power-button:checked {
    background-color: #4cc2ff;
    color: #000;
}
.bluetooth-menu .progress-bar {
    min-height: 2px;
    max-height: 2px;
    color: #4cc2ff;
}
.bluetooth-menu .bluetooth-list {
    background-color: transparent;
}
.bluetooth-menu .section {
    background-color: transparent
}
.bluetooth-menu .section-title {
    font-size: 12px;
    font-weight: 600;
    padding: 10px 12px 4px;
    color: rgba(255, 255, 255, 0.6);
}
.bluetooth-menu .error-message {
    font-size: 12px;
    font-weight: 600;
    padding: 6px 0;
    background-color: #92242d;
    color: #e7bfc2;
}
.bluetooth-menu .bluetooth-item {
    min-height: 44px;
    padding: 6px 12px;
    margin: 2px 4px;
    border-radius: 6px;
}
.bluetooth-menu .bluetooth-item:hover {
    background-color: rgba(255, 255, 255, 0.05);
}
.bluetooth-menu .bluetooth-item.active {
    background-color: rgba(255, 255, 255, 0.1);
    border-radius: 6px;
}
.bluetooth-menu .bluetooth-item .icon {
    font-family: 'Segoe Fluent Icons';
    font-size: 18px;
    margin-right: 12px;
    min-width: 28px;
    font-weight: 400;
}
.bluetooth-menu .bluetooth-item .name {
    font-size: 14px;
    font-weight: 600;
}
.bluetooth-menu .bluetooth-item .status {
    font-size: 12px;
    color: rgba(255, 255, 255, 0.6);
    font-weight: 600;
}
.bluetooth-menu .bluetooth-item .battery {
    font-size: 13px;
    font-weight: 600;
    padding-right: 6px;
}
.bluetooth-menu .bluetooth-item .battery-icon {
    font-size: 18px;
    font-weight: 400;
    font-family: 'Segoe Fluent Icons';
}
.bluetooth-menu .bluetooth-item .controls-container {
    padding-top: 8px;
    padding-bottom: 8px;
}
.bluetooth-menu .bluetooth-item .connect {
    background-color: rgba(255, 255, 255, 0.15);
    padding: 4px 12px;
    border-radius: 4px;
    border: none;
    font-size: 12px;
    font-weight: 600;
}
.bluetooth-menu .bluetooth-item .connect:hover {
    background-color: rgba(255, 255, 255, 0.22);
}
.bluetooth-menu .footer {
    padding: 8px 12px;
    background-color: rgba(0, 0, 0, 0.2);
    border-top: 1px solid rgba(255, 255, 255, 0.1);
}
.bluetooth-menu .footer .settings-button {
    background-color: transparent;
    border: none;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
}
.bluetooth-menu .footer .scan-icon {
    font-family: 'Segoe Fluent Icons';
    background-color: transparent;
    border: none;
    font-weight: 400;
    min-width: 28px;
    min-height: 28px;
    color: #fff;
    border-radius: 4px;
}
.bluetooth-menu .footer .scan-icon:hover {
    background-color: rgba(255, 255, 255, 0.1);
}
```

## Vista previa del widget
![Bluetooth YASB Widget](../assets/0168475d-f51c-4232-b0e7-e89582d21be5.png)
