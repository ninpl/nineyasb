# Configuración del widget: Memoria

Muestra el uso de memoria.

| Opción            | Tipo    | Predeterminado                                                                 | Descripción |
|-------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`           | string  | `'\uf4bc {virtual_mem_free}/{virtual_mem_total}'`                        | Plantilla de texto del widget de memoria. Muestra la memoria virtual libre y total. |
| `label_alt`       | string  | `'\uf4bc VIRT: {virtual_mem_percent}% SWAP: {swap_mem_percent}%'`        | Plantilla alternativa del widget de memoria. Muestra los porcentajes de memoria virtual y de intercambio. |
| `class_name`        | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `update_interval` | integer | `5000`                                                                  | Intervalo en milisegundos para actualizar el widget (de 1000 a 60000). |
| `callbacks`       | dict    | [Ver más abajo](#callbacks) | Acciones asociadas a los eventos del ratón. |
| `histogram_icons`     | list    | [Ver más abajo](#histogram-icons) | Exactamente 9 iconos que representan el uso de la memoria RAM.                                    |
| `memory_thresholds` | dict  | `{'low': 25, 'medium': 50, 'high': 90}`                                 | Umbrales de uso de la memoria. |
| `progress_bar`       | dict    | [Ver más abajo](#progress-bar-options) | Ajustes de la barra de progreso.    |
| `hide_decimal`       | boolean    | `false`                                                                 | Indica si se ocultan los decimales en el widget de memoria. |
| `menu`               | dict    | [Ver más abajo](#menu-options) | Configuración del menú emergente con gráfico y estadísticas. |
| `keybindings`        | list    | `[]`                                                                    | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |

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
- `toggle_menu` - Open o close el popup menu.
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
memory:
  type: "yasb.memory.MemoryWidget"
  options:
    label: "<span>\uf4bc</span> {virtual_mem_free}/{virtual_mem_total}"
    label_alt: "<span>\uf4bc</span> VIRT: {virtual_mem_percent}% SWAP: {swap_mem_percent}%"
    update_interval: 5000
    callbacks:
      on_left: "toggle_label"
      on_right: "toggle_menu"
    memory_thresholds:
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
    menu:
      enabled: true
      show_graph: true
      show_graph_grid: true
      graph_history_size: 60
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Plantilla de texto del widget de memoria. Muestra la memoria virtual libre y total.
- **label_alt:** Plantilla alternativa del widget de memoria. Muestra los porcentajes de memoria virtual y de intercambio.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **update_interval:** Intervalo en milisegundos para actualizar el widget (de 1000 a 60000).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **memory_thresholds:** Diccionario que define los umbrales de uso de memoria. Las claves son `low`, `medium` y `high`; sus valores indican porcentajes.
- **hide_decimal:** Indica si se ocultan los decimales en el widget de memoria.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **histogram_icons**: Lista de iconos que representan distintos niveles de uso de memoria en el histograma. Se requieren exactamente 9 iconos, correspondientes a valores desde el 0 % hasta más del 80 %. Puedes incluir `{histogram}` en la etiqueta.
- **menu**: Configuración del menú emergente con un gráfico del historial de uso y estadísticas de memoria. Incluye:
  - **enabled**: Indica si el menú emergente está activado. Predeterminado: `false`.
  - **blur**: Indica si se aplica un efecto de desenfoque al fondo del menú. Predeterminado: `true`.
  - **round_corners**: Indica si el menú tiene esquinas redondeadas. Predeterminado: `true`.
  - **round_corners_type**: Tipo de esquinas redondeadas: `"normal"` o `"small"`. Predeterminado: `"normal"`.
  - **border_color**: Color del borde del menú. Predeterminado: `"System"`.
  - **alignment**: Alineación horizontal del menú respecto al widget: `"left"`, `"center"` o `"right"`. Predeterminado: `"right"`.
  - **direction**: Dirección de apertura del menú: `"up"` o `"down"`. Predeterminado: `"down"`.
  - **offset_top**: Desplazamiento vertical respecto al widget, en píxeles. Predeterminado: `6`.
  - **offset_left**: Desplazamiento horizontal respecto al widget, en píxeles. Predeterminado: `0`.
  - **show_graph**: Indica si se muestra el gráfico del historial de uso. Predeterminado: `true`.
  - **show_graph_grid**: Indica si se superpone una cuadrícula al gráfico. Predeterminado: `false`.
  - **graph_history_size**: Número de puntos de datos conservados en el historial del gráfico. Debe estar entre 10 y 180. Predeterminado: `60`.
  - **pin_icon**: Icono del botón para fijar el menú cuando está desbloqueado. Predeterminado: `"\ue718"`.
  - **unpin_icon**: Icono del botón para desbloquear el menú cuando está fijado. Predeterminado: `"\ue77a"`.
- **progress_bar**: Diccionario con los ajustes de la barra de progreso. Incluye:
  - **enabled**: Indica si el menú emergente está activado. Predeterminado: `false`.
  - **progress_type**: Tipo de barra de progreso: `"circular"`, `"linear_horizontal"` o `"linear_vertical"`.
  - **position**: Posición de la barra: `"left"` o `"right"`.
  - **size**: Longitud de la barra (o diámetro si es circular). El mínimo es `1` y el máximo, `200`.
  - **thickness**: Grosor de la barra. El mínimo es `1` y el máximo, `100`.
  - **radius**: Radio de las esquinas de la barra lineal. El mínimo es `0` y el máximo, `100`.
  - **color**: Color de la barra de progreso. Puede ser un color único o un degradado. Por ejemplo: `color: "#57948a"` o `color: ["#57948a", "#ff0000"]`.
  - **background_color**: Color de fondo de la barra de progreso.
  - **animation**: Si se debe activar smooth change of el progress bar value.

Las opciones `label` y `label_alt` aceptan marcadores de formato para las métricas de memoria. Estos se sustituyen por valores reales al mostrar el widget. Puedes usar `{virtual_mem_free}`, `{virtual_mem_percent}`, `{virtual_mem_total}`, `{virtual_mem_avail}`, `{virtual_mem_used}`, `{virtual_mem_outof}`, `{swap_mem_free}`, `{swap_mem_percent}` y `{swap_mem_total}`.


## Ejemplo de estilos
```css
.memory-widget {}
.memory-widget .widget-container {}
.memory-widget .widget-container .label {}
.memory-widget .widget-container .label.alt {}
.memory-widget .widget-container .icon {}

/* Status classes based on memory_thresholds */
.memory-widget .widget-container .label.status-low {}
.memory-widget .widget-container .label.status-medium {}
.memory-widget .widget-container .label.status-high {}
.memory-widget .widget-container .label.status-critical {}

/* Icon status classes */
.memory-widget .widget-container .icon.status-low {}
.memory-widget .widget-container .icon.status-medium {}
.memory-widget .widget-container .icon.status-high {}
.memory-widget .widget-container .icon.status-critical {}

/* Progress bar styles (if enabled) */
.memory-widget .progress-container {}

/* Custom class styling */
.memory-widget.your-class-name {}
.memory-widget.your-class-name .label {}
```

<a id="popup-menu-styles"></a>
### Estilos del menú emergente
```css
.memory-popup {
    background-color: rgba(28, 28, 28, 0.7);
    min-width: 400px;
}

.memory-popup .header {
    background: transparent;
    padding: 12px 16px;
}
.memory-popup .header .text {
    font-size: 16px;
    font-family: "Segoe UI";
    color: rgb(255, 255, 255);
}
.memory-popup .header .pin-btn {
    font-size: 14px;
    background: transparent;
    font-family: "Segoe Fluent Icons";
    border: none;
    padding: 6px;
    color: rgba(255, 255, 255, 0.6);
}
.memory-popup .header .pin-btn:hover {
    color: rgba(255, 255, 255, 0.6);
}
.memory-popup .header .pin-btn.pinned {
    color: #ffffff;
}
/* Graph area */
.memory-popup .graph-container {
    background:  transparent;
    min-height: 64px;
}
.memory-popup .memory-graph {
    color: #0f6bff;   /* <-- set the graph line/fill color */
}
.memory-popup .memory-graph-grid {
    color: rgba(255, 255, 255, 0.05);  /* set the grid line color */
}
.memory-popup .graph-title {
    font-size: 12px;
    color: rgba(255, 255, 255, 0.5);
    font-family: 'Segoe UI';
    padding: 0px 0px 4px 14px;
}
/* Stats grid */
.memory-popup .stats {
    background: transparent;
    padding: 16px;
}
.memory-popup .stats .stat-item {
    background-color: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.04);
    border-radius: 8px;
    padding: 8px 12px;
    margin: 8px;
}
.memory-popup .stats .stat-label {
    font-size: 13px;
    color: rgba(255, 255, 255, 0.65);
    font-family: 'Segoe UI';
    font-weight: 400;
    padding: 6px 4px 2px 4px;
}
.memory-popup .stats .stat-value {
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
.memory-widget {
    padding: 0 8px;
}

.memory-widget .widget-container .label {
    font-size: 13px;
    color: #cdd6f4;
}

.memory-widget .widget-container .icon {
    font-size: 14px;
    color: #89b4fa;
}

.memory-widget .widget-container .label.status-low {
    color: #a6e3a1; /* Green */
}

.memory-widget .widget-container .label.status-medium {
    color: #f9e2af; /* Yellow */
}

.memory-widget .widget-container .label.status-high {
    color: #fab387; /* Orange */
}

.memory-widget .widget-container .label.status-critical {
    color: #f38ba8; /* Red */
}

/* Progress bar customization */
.memory-widget .progress-container {
    margin-right: 6px;
}
```
