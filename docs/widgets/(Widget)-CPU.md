# Configuración del widget: CPU

Muestra el uso y la información del procesador.

| Opción | Tipo | Predeterminado | Descripción |
|-----------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`               | string  | `"\uf200 {info[histograms][cpu_percent]}"`                              | Formato de la etiqueta principal.                                                   |
| `label_alt`           | string  | `"\uf200 CPU: {info[percent][total]}% \| freq: {info[freq][current]:.2f} Mhz"` | Formato de la etiqueta alternativa.                                               |
| `class_name`        | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `update_interval`     | integer | `1000`                                                                  | Intervalo en milisegundos para actualizar el widget (1000–60000).             |
| `histogram_icons`     | list    | [Ver más abajo](#histogram-icons) | Exactamente 9 iconos que representan el uso de la CPU.                          |
| `histogram_num_columns` | integer | `10`                                                                    | Cantidad de columnas del histograma (0–128).                             |
| `callbacks`           | dict    | [Ver más abajo](#callbacks) | Funciones asociadas a los botones del ratón.                      |
| `cpu_thresholds` | dict  | `{'low': 25, 'medium': 50, 'high': 90}`                                 | Umbrales de uso de la CPU. |
| `progress_bar`       | dict    | [Ver más abajo](#progress-bar-options) | Ajustes de la barra de progreso.    |
| `hide_decimal`       | bool    | `false`                                                                 | Indica si se ocultan los decimales en el widget de CPU.                          |
| `menu`               | dict    | [Ver más abajo](#menu-options) | Configuración del menú emergente con gráfico y estadísticas. |
| `keybindings`        | list    | `[]`                                                                    | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                         |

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

- `toggle_label`: alterna entre `label` y `label_alt`.
- `toggle_menu`: abre o cierra el menú emergente.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="menu-options"></a>
## Opciones del menú

La opción `menu` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
menu:
  enabled: false
  blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "System"
  alignment: "right"
  direction: "down"
  offset_top: 6
  offset_left: 0
  graph_history_size: 60
  show_graph: true
  show_graph_grid: false
  pin_icon: "\ue718"
  unpin_icon: "\ue77a"
```

<a id="histogram-icons"></a>
## Iconos del histograma

El valor predeterminado de `histogram_icons` es:

```yaml
histogram_icons:
  - "\u2581"
  - "\u2581"
  - "\u2582"
  - "\u2583"
  - "\u2584"
  - "\u2585"
  - "\u2586"
  - "\u2587"
  - "\u2588"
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

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
cpu:
  type: "yasb.cpu.CpuWidget"
  options:
    label: "<span>\uf4bc</span> {info[percent][total]}%"
    label_alt: "<span>\uf437</span> {info[freq][current]} MHz"
    update_interval: 2000
    cpu_thresholds:
      low: 25
      medium: 50
      high: 90
    histogram_icons:
      - "\u2581" # 0%
      - "\u2581" # 10%
      - "\u2582" # 20%
      - "\u2583" # 30%
      - "\u2584" # 40%
      - "\u2585" # 50%
      - "\u2586" # 60%
      - "\u2587" # 70%
      - "\u2588" # 80%+
    histogram_num_columns: 8
    callbacks:
      on_left: "toggle_label"
      on_right: "toggle_menu"
    menu:
      enabled: true
      show_graph: true
      show_graph_grid: true
      graph_history_size: 60
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label**: Formato de texto de la etiqueta de uso de CPU. Puedes usar marcadores como `{info[percent][total]}` para insertar datos de CPU dinámicamente.
- **label_alt**: El formato alternativo para el CPU usage label. Useful para mostrar additional CPU details.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **update_interval**: El intervalo en milisegundos at which el widget updates its information. Must be between 1000 y 60000 ms.
- **cpu_thresholds:** Diccionario que define los umbrales de uso de CPU. Las claves son `low`, `medium` y `high`; sus valores indican porcentajes.
- **hide_decimal**: Indica si se ocultan los decimales en el widget de CPU.
- **histogram_icons**: Lista de iconos que representan distintos niveles de uso de CPU en el histograma. Se requieren exactamente 9 iconos, correspondientes a valores desde el 0 % hasta más del 80 %.
- **histogram_num_columns**: La cantidad de columns to display in el CPU usage histogram (0–128).
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Mouse event callbacks. See [Callbacks](#callbacks).
- **progress_bar**: Diccionario con los ajustes de la barra de progreso. Incluye:
  - **enabled**: Whether el progress bar es enabled.
  - **progress_type**: Tipo de barra de progreso. Las opciones son `"circular"`, `"linear_horizontal"` o `"linear_vertical"`.
  - **position**: Posición de la barra de progreso: `"left"` o `"right"`.
  - **size**: Longitud de la barra de progreso (o diámetro si es circular). El mínimo es 1 y el máximo, 200.
  - **thickness**: Grosor de la barra de progreso. El mínimo es 1 y el máximo, 100.
  - **radius**: Radio de las esquinas de la barra lineal. El mínimo es 0 y el máximo, 100.
  - **color**: Color de la barra de progreso. Puede ser un color único o un degradado. Por ejemplo: `color: "#57948a"` o `color: ["#57948a", "#ff0000"]`.
  - **background_color**: Color de fondo de la barra de progreso.
  - **animation**: Si se debe activar smooth change of el progress bar value.
- **menu**: Configuration para el popup menu that displays a usage graph y detailed CPU statistics. It includes:
  - **enabled**: Indica si el menú emergente está activado. Predeterminado: `false`.
  - **blur**: Indica si se aplica un efecto de desenfoque al fondo del menú. Predeterminado: `true`.
  - **round_corners**: Indica si el menú tiene esquinas redondeadas. Predeterminado: `true`.
  - **round_corners_type**: Tipo de esquinas redondeadas: `"normal"` o `"small"`. Predeterminado: `"normal"`.
  - **border_color**: Color del borde del menú. Predeterminado: `"System"`.
  - **alignment**: Alineación horizontal del menú respecto al widget: `"left"`, `"center"` o `"right"`. Predeterminado: `"right"`.
  - **direction**: Dirección de apertura del menú: `"up"` o `"down"`. Predeterminado: `"down"`.
  - **offset_top**: Desplazamiento vertical respecto al widget. Predeterminado: `6`.
  - **offset_left**: Desplazamiento horizontal respecto al widget. Predeterminado: `0`.
  - **show_graph**: Indica si se muestra el gráfico del historial de uso. Predeterminado: `true`.
  - **show_graph_grid**: Indica si se superpone una cuadrícula al gráfico. Predeterminado: `false`.
  - **graph_history_size**: Número de puntos que se conservan en el historial del gráfico. Debe estar entre 10 y 180. Predeterminado: `60`.
  - **pin_icon**: Icono del botón para fijar el menú cuando está desbloqueado. Predeterminado: `"\ue718"`.
  - **unpin_icon**: Icono del botón para desbloquear el menú cuando está fijado. Predeterminado: `"\ue77a"`.

## Marcadores disponibles
### Core Information
- `{info[cores][physical]}` - Number of physical CPU cores
- `{info[cores][total]}` - Total number of CPU cores (including logical/hyperthreaded cores)

### Frequency Information
- `{info[freq][current]}` - Current CPU frequency in MHz (includes turbo boost, matches Windows Task Manager)
- `{info[freq][max]}` - Base/nominal CPU frequency in MHz

<a id="usage-percentages"></a>
### Porcentajes de uso
- `{info[percent][total]}` - Total CPU usage percentage (0-100)
- `{info[percent][core]}` - List of per-core CPU usage percentages

### Histograms
- `{info[histograms][cpu_freq]}` - CPU frequency histogram using configured icons
- `{info[histograms][cpu_percent]}` - CPU percentage histogram using configured icons
- `{info[histograms][cores]}` - Per-core usage histogram using configured icons

> **Nota:** El widget de CPU utiliza la API Windows Performance Data Helper (PDH) para obtener métricas precisas en tiempo real. Si los contadores PDH están dañados, el widget mostrará valores predeterminados. Para repararlos, ejecuta `lodctr /r` como administrador.

## Ejemplo de estilos
```css
.cpu-widget {}
.cpu-widget .widget-container {}
.cpu-widget .widget-container .label {}
.cpu-widget .widget-container .label.alt {}
.cpu-widget .widget-container .icon {}

/* Status classes based on cpu_thresholds */
.cpu-widget .widget-container .label.status-low {}
.cpu-widget .widget-container .label.status-medium {}
.cpu-widget .widget-container .label.status-high {}
.cpu-widget .widget-container .label.status-critical {}

/* Icon status classes */
.cpu-widget .widget-container .icon.status-low {}
.cpu-widget .widget-container .icon.status-medium {}
.cpu-widget .widget-container .icon.status-high {}
.cpu-widget .widget-container .icon.status-critical {}

/* Progress bar styles (if enabled) */
.cpu-widget .progress-container {}

/* Custom class styling */
.cpu-widget.your-class-name {}
.cpu-widget.your-class-name .label {}
```

<a id="popup-menu-styles"></a>
### Estilos del menú emergente
```css
.cpu-popup {
    background-color: rgba(28, 28, 28, 0.7);
    min-width: 400px;
}

.cpu-popup .header {
    background: transparent;
    padding: 12px 16px;
}
.cpu-popup .header .text {
    font-size: 16px;
    font-family: "Segoe UI";
    color: rgb(255, 255, 255);
}
.cpu-popup .header .pin-btn {
    font-size: 14px;
    background: transparent;
    font-family: "Segoe Fluent Icons";
    border: none;
    padding: 6px;
    color: rgba(255, 255, 255, 0.6);
}
.cpu-popup .header .pin-btn:hover {
    color: rgba(255, 255, 255, 0.6);
}
.cpu-popup .header .pin-btn.pinned {
    color: #ffffff;
}
/* Graph area */
.cpu-popup .graph-container {
    background:  transparent;
    min-height: 64px;
}
.cpu-popup .cpu-graph {
    color: #0f6bff;   /* <-- set the graph line/fill color */
}
.cpu-popup .cpu-graph-grid {
    color: rgba(255, 255, 255, 0.05);  /* set the grid line color */
}
.cpu-popup .graph-title {
    font-size: 12px;
    color: rgba(255, 255, 255, 0.5);
    font-family: 'Segoe UI';
    padding: 0px 0px 4px 14px;
}
/* Stats grid */
.cpu-popup .stats {
    background: transparent;
    padding: 16px;
}
.cpu-popup .stats .stat-item {
    background-color: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.04);
    border-radius: 8px;
    padding: 8px 12px;
    margin: 8px;
}
.cpu-popup .stats .stat-label {
    font-size: 13px;
    color: rgba(255, 255, 255, 0.65);
    font-family: 'Segoe UI';
    font-weight: 400;
    padding: 6px 4px 2px 4px;
}
.cpu-popup .stats .stat-value {
    font-size: 20px;
    font-weight: 700;
    color: #ffffff;
    font-family: 'Segoe UI';
    padding: 0 4px 12px 4px;
}
```

<a id="full-css-example"></a>
## Ejemplo completo de CSS
```css
.cpu-widget {
    padding: 0 8px;
}

.cpu-widget .widget-container .label {
    font-size: 13px;
    color: #cdd6f4;
}

.cpu-widget .widget-container .icon {
    font-size: 14px;
    color: #89b4fa;
}

.cpu-widget .widget-container .label.status-low {
    color: #a6e3a1; /* Green */
}

.cpu-widget .widget-container .label.status-medium {
    color: #f9e2af; /* Yellow */
}

.cpu-widget .widget-container .label.status-high {
    color: #fab387; /* Orange */
}

.cpu-widget .widget-container .label.status-critical {
    color: #f38ba8; /* Red */
}

/* Progress bar customization */
.cpu-widget .progress-container {
    margin-right: 6px;
}
```
