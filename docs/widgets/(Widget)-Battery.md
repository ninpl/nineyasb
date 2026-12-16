# Configuración del widget: Batería

Muestra el estado y la carga de la batería.

| Opción                  | Tipo    | Predeterminado                                      | Descripción |
|-------------------------|---------|----------------------------------------------|-----------------------------------------------------------------------------|
| `label`                 | string  | `{icon}`                                     | Formato de la etiqueta principal.                                                   |
| `label_alt`             | string  | `{percent}% \| restante: {time_remaining}` | Formato de la etiqueta alternativa.                                               |
| `class_name`            | string  | `""`                                         | Clase CSS adicional del widget.                                    |
| `update_interval`       | integer | `5000`                                       | Intervalo en milisegundos para actualizar el widget (0–60000).                |
| `time_remaining_natural`| boolean | `False`                                      | Indica si el tiempo restante se muestra en formato natural.                  |
| `time_remaining_unlimited_icon`| string | `ilimitado`                                      | Texto para indicar que el tiempo restante es ilimitado.                  |
| `hide_unsupported`| boolean | `True`                                      | Indica si se oculta el widget cuando el sistema no proporciona información de batería.                  |
| `charging_options`      | dict    | [Ver más abajo](#charging-options) | Opciones para mostrar el estado de carga.                                         |
| `status_thresholds`     | dict    | [Ver más abajo](#status-thresholds-options) | Umbrales para los distintos estados de la batería.                                  |
| `status_icons`          | dict    | [Ver más abajo](#status-icons-options) | Iconos para los distintos estados de la batería.                                       |
| `keybindings`           | list    | `[]`                                         | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                         |
| `callbacks`             | dict    | [Ver más abajo](#callbacks) | Funciones asociadas a los botones del ratón.                      |
| `progress_bar`          | dict    | [Ver más abajo](#progress-bar-options) | Ajustes de la barra de progreso.                                      |

<a id="charging-options"></a>
## Opciones de carga

La opción `charging_options` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
charging_options:
  icon_format: "{charging_icon} {icon}"
  blink_charging_icon: true
  blink_interval: 500
```

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_label"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `update_label`: actualiza la etiqueta ahora.
- `toggle_label`: alterna entre `label` y `label_alt`.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="status-thresholds-options"></a>
## Umbrales de estado

La opción `status_thresholds` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
status_thresholds:
  critical: 10
  low: 25
  medium: 75
  high: 95
  full: 100
```

<a id="status-icons-options"></a>
## Iconos de estado

La opción `status_icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
status_icons:
  icon_charging: "\uf0e7"
  icon_critical: "\uf244"
  icon_low: "\uf243"
  icon_medium: "\uf242"
  icon_high: "\uf241"
  icon_full: "\uf240"
```

<a id="progress-bar-options"></a>
## Opciones de la barra de progreso

La opción `progress_bar` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
progress_bar:
  enabled: false
  progress_type: "circular"
  size: 18
  thickness: 3
  radius: 0
  color: "#00C800"
  background_color: "#3C3C3C"
  position: "left"
  animation: true
```

## Marcadores de etiquetas

| Placeholder           | Descripción | Example Output |
|-----------------------|--------------------------------------------------|----------------|
| `{icon}`              | Battery icon based en current status             | `{icon}`       |
| `{percent}`           | Current battery percentage                       | `75`           |
| `{time_remaining}`    | Time remaining (or "unlimited"/"unknown")        | `2:30:00`      |
| `{is_charging}`       | Whether battery es charging                      | `yes` o `no`  |
| `{power}`             | Power drain/charge rate in watts                 | `15.5`         |
| `{voltage}`           | Current voltage in volts                         | `12.45`        |
| `{capacity}`          | Current capacity in mWh                          | `45000`        |
| `{full_capacity}`     | Full charge capacity in mWh                      | `60000`        |
| `{designed_capacity}` | Original design capacity in mWh                  | `62000`        |
| `{temperature}`       | Battery temperature in Celsius                   | `35.5`         |
| `{cycle_count}`       | Battery charge cycle count                       | `250`          |
| `{health}`            | Battery health percentage                        | `96.8`         |
| `{chemistry}`         | Battery chemistry type                           | `LiP`          |

> **Nota:** La información ampliada de la batería (`{power}`, `{voltage}`, `{temperature}`, etc.) requiere compatibilidad del hardware. Si no está disponible, se muestra `N/A`.

<a id="example-configuration"></a>
## Ejemplo de configuración
```yaml
battery:
  type: "yasb.battery.BatteryWidget"
  options:
    label: "<span>{icon}</span> {percent}%"
    label_alt: "<span>{icon}</span> {percent}% | {power}W | {time_remaining}"
    update_interval: 5000
    time_remaining_natural: False
    hide_unsupported: True
    charging_options:
      icon_format: "{charging_icon} {icon}"
      blink_charging_icon: true
      blink_interval: 500
    status_thresholds:
      critical: 10
      low: 25
      medium: 75
      high: 95
      full: 100
    status_icons:
      icon_charging: "\uf0e7"
      icon_critical: "\uf244"
      icon_low: "\uf243"
      icon_medium: "\uf242"
      icon_high: "\uf241"
      icon_full: "\uf240"
```


<a id="description-of-options"></a>
## Descripción de las opciones

- **label**: Plantilla de la etiqueta principal del widget. Puedes usar marcadores como `{icon}` para insertar el icono de batería.
- **label_alt**: Plantilla alternativa de la etiqueta, útil para mostrar más información de la batería, como `{percent}%` y `tiempo restante: {time_remaining}`.
- **class_name**: Clase CSS adicional para aplicar estilos personalizados al widget.
- **update_interval**: Intervalo en milisegundos para actualizar el widget.
- **time_remaining_natural**: Indica si el tiempo restante se muestra en formato natural.
- **time_remaining_unlimited_icon**: Texto que se muestra cuando el tiempo restante es ilimitado.
- **hide_unsupported**: Indica si se oculta el widget cuando el sistema no proporciona información de batería.
- **charging_options**: Diccionario de opciones para mostrar el estado de carga. Incluye:
  - **icon_format**: Plantilla de texto del icono de carga. Puedes usar los marcadores `{charging_icon}` e `{icon}`.
  - **blink_charging_icon**: Indica si el icono de carga parpadea mientras se carga la batería. Para crear el efecto, aplica la clase CSS `blink`.
  - **blink_interval**: Intervalo del parpadeo en milisegundos (de 100 a 5000).
- **status_thresholds**: Diccionario con los umbrales de los distintos estados de la batería. Incluye:
  - **critical**: Umbral del porcentaje de batería para el estado crítico.
  - **low**: Umbral del porcentaje de batería para el estado bajo.
  - **medium**: Umbral del porcentaje de batería para el estado medio.
  - **high**: Umbral del porcentaje de batería para el estado alto.
  - **full**: Umbral del porcentaje de batería para el estado de carga completa.
- **status_icons**: Diccionario con los iconos de los distintos estados de la batería. Incluye:
  - **icon_charging**: Icono del estado de carga.
  - **icon_critical**: Icono del estado crítico.
  - **icon_low**: Icono del estado de batería baja.
  - **icon_medium**: Icono del estado de batería media.
  - **icon_high**: Icono del estado de batería alta.
  - **icon_full**: Icono del estado de carga completa.
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **progress_bar**: Diccionario con los ajustes de la barra de progreso. Incluye:
  - **enabled**: Indica si se activa la barra de progreso.
  - **progress_type**: Tipo de barra de progreso: `"circular"`, `"linear_horizontal"` o `"linear_vertical"`.
  - **position**: Posición de la barra de progreso: `"left"` o `"right"`.
  - **size**: Longitud de la barra de progreso (o diámetro si es circular). El valor mínimo es `1` y el máximo, `200`.
  - **thickness**: Grosor de la barra de progreso. El valor mínimo es `1` y el máximo, `100`.
  - **radius**: Radio de las esquinas de la barra lineal. El valor mínimo es `0` y el máximo, `100`.
  - **color**: Color de la barra de progreso. Puede ser un color único o un degradado. Por ejemplo: `color: "#57948a"` o `color: ["#57948a", "#ff0000"]`.
  - **background_color**: Color de fondo de la barra de progreso.
  - **animation**: Indica si se debe activar la transición suave del valor de la barra de progreso.

## Estilos
```css
.battery-widget {}
.battery-widget .widget-container {}
.battery-widget .widget-container .label {}
.battery-widget .widget-container .label.alt {}
.battery-widget .widget-container .icon {}
/* Status classes */
.battery-widget .widget-container .label.status-critical {}
.battery-widget .widget-container .label.status-low {}
.battery-widget .widget-container .label.status-medium {}
.battery-widget .widget-container .label.status-high {}
.battery-widget .widget-container .label.status-full {}
.battery-widget .widget-container .label.status-charging {}
.battery-widget .widget-container .icon.status-critical {}
.battery-widget .widget-container .icon.status-low {}
.battery-widget .widget-container .icon.status-medium {}
.battery-widget .widget-container .icon.status-high {}
.battery-widget .widget-container .icon.status-full {}
.battery-widget .widget-container .icon.status-charging {}
.battery-widget .widget-container .icon.status-charging.blink {}
/* Progress bar styles */
.battery-widget .progress-container {}
```

<a id="estilos-example"></a>
## Ejemplo de estilos
```css
.battery-widget {
    padding: 0 8px;
}
.battery-widget .label {
    font-size: 13px;
    color: #e0e0e0;
}
.battery-widget .icon {
    font-size: 14px;
    margin-right: 6px;
}
/* Critical - red */
.battery-widget .icon.status-critical {
    color: #ff4444;
}
.battery-widget .label.status-critical {
    color: #ff6b6b;
}
/* Low - orange */
.battery-widget .icon.status-low {
    color: #ff9800;
}
.battery-widget .label.status-low {
    color: #ffb74d;
}
/* Medium - yellow */
.battery-widget .icon.status-medium {
    color: #ffc107;
}
/* High - light green */
.battery-widget .icon.status-high {
    color: #8bc34a;
}
/* Full - green */
.battery-widget .icon.status-full {
    color: #4caf50;
}
/* Charging - cyan */
.battery-widget .icon.status-charging {
    color: #00bcd4;
}
.battery-widget .label.status-charging {
    color: #4dd0e1;
}
```
