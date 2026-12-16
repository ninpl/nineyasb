# Configuración del widget: GPU

Muestra uso, temperatura y memoria de la GPU.

| Opción | Tipo | Predeterminado | Descripción |
|-----------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`               | string  | `"{info[utilization]}%"`                                                | Formato de la etiqueta principal.                                                   |
| `label_alt`           | string  | `"{info[mem_used]}/{info[mem_total]}"`                                    | Formato de la etiqueta alternativa.                                               |
| `class_name`          | string  | `""`                                                                    | Clase CSS adicional del widget.                                   |
| `gpu_index`           | integer | `0`                                                                     | Índice de la GPU que se supervisa (`0` para la primera, `1` para la segunda, etc.). |
| `update_interval`     | integer | `2000`                                                                  | Intervalo en milisegundos para actualizar el widget (2000–60000).             |
| `histogram_icons`     | list    | [Ver más abajo](#histogram-icons) | Exactamente 9 iconos que representan el uso de la GPU.                    |
| `histogram_num_columns` | integer | `10`                                                                  | Cantidad de columnas del histograma (1–128).                             |
| `callbacks`           | dict    | [Ver más abajo](#callbacks) | Funciones asociadas a los botones del ratón.                      |
| `gpu_thresholds`      | dict    | `{'low': 30, 'medium': 60, 'high': 90}`                                 | Umbrales de uso de la GPU.                                      |
| `progress_bar`       | dict    | [Ver más abajo](#progress-bar-options) | Ajustes de la barra de progreso.    |
| `hide_decimal`        | bool    | `false`                                                                 | Oculta los decimales del uso, la temperatura y el consumo energético.    |
| `units`               | string  | `"metric"`                                                              | Unidad de temperatura: `"metric"` para Celsius o `"imperial"` para Fahrenheit.     |
| `menu`                | dict    | [Ver más abajo](#menu-options) | Configuración del menú emergente con gráfico y estadísticas. |
| `keybindings`         | list    | `[]`                                                                    | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                         |

> **Acerca de `gpu_index`:** si tienes varias GPU, indica cuál quieres supervisar. Crea varios widgets GPU con distintos valores de `gpu_index` (por ejemplo, `0`, `1`, `2`) para ver las estadísticas de cada tarjeta por separado.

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
gpu:
  type: "yasb.gpu.GpuWidget"
  options:
    label: "<span>\uf4bc</span> {info[utilization]}%"
    label_alt: "<span>\uf4bc</span> {info[temp]}°C | {info[mem_used]} / {info[mem_total]}"
    update_interval: 2000
    gpu_thresholds:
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

- **label**: Formato de texto de la etiqueta de uso de GPU. Puedes usar marcadores como `{info[utilization]}` y `{info[temp]}` para insertar datos de GPU dinámicamente.
- **label_alt**: Formato alternativo de la etiqueta de uso de GPU, útil para mostrar más información, como un histograma.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **gpu_index**: Índice de la GPU que se supervisa (`0` corresponde a la primera). Predeterminado: `0`.
- **units**: Unidad de temperatura: `metric` para Celsius o `imperial` para Fahrenheit. Predeterminado: `metric`.
- **update_interval**: Intervalo de actualización, en milisegundos. Debe estar entre 2000 y 60000.
- **gpu_thresholds:** Diccionario con los umbrales de uso de GPU. Las claves son `low`, `medium` y `high`; sus valores indican porcentajes.
- **hide_decimal**: Indica si se ocultan los decimales en el widget de GPU.
- **histogram_icons**: Lista de iconos que representan distintos niveles de uso de GPU en el histograma. Se requieren exactamente 9 iconos, correspondientes a valores desde el 0 % hasta más del 80 %.
- **histogram_num_columns**: Número de columnas del histograma de uso de GPU (1–128).
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **progress_bar**: Diccionario con los ajustes de la barra de progreso. Incluye:
  - **enabled**: Indica si la barra de progreso está activada.
  - **progress_type**: Tipo de barra: `"circular"`, `"linear_horizontal"` o `"linear_vertical"`.
  - **position**: Posición de la barra: `"left"` o `"right"`.
  - **size**: Longitud de la barra (o diámetro si es circular). El mínimo es 1 y el máximo, 200.
  - **thickness**: Grosor de la barra. El mínimo es 1 y el máximo, 100.
  - **radius**: Radio de las esquinas de la barra lineal. El mínimo es 0 y el máximo, 100.
  - **color**: Color de la barra. Puede ser un color único o un degradado. Por ejemplo: `color: "#57948a"` o `color: ["#57948a", "#ff0000"]`.
  - **background_color**: Color de fondo de la barra.
  - **animation**: Si se debe activar smooth change of el progress bar value.
- **menu**: Configuración del menú emergente con un gráfico del historial de uso y estadísticas detalladas de GPU. Incluye:
  - **enabled**: Indica si la barra de progreso está activada.
  - **blur**: Indica si se aplica un efecto de desenfoque al fondo del menú. Predeterminado: `true`.
  - **round_corners**: Indica si el menú tiene esquinas redondeadas. Predeterminado: `true`.
  - **round_corners_type**: Tipo de esquinas (`normal` o `small`). Predeterminado: `normal`.
  - **border_color**: Color del borde del menú. Predeterminado: `System`.
  - **alignment**: Alineación horizontal del menú respecto al widget (`left`, `center` o `right`). Predeterminado: `right`.
  - **direction**: Dirección de apertura (`up` o `down`). Predeterminado: `down`.
  - **offset_top**: Desplazamiento vertical del widget, en píxeles. Predeterminado: `6`.
  - **offset_left**: Desplazamiento horizontal del widget, en píxeles. Predeterminado: `0`.
  - **show_graph**: Indica si se muestra el gráfico del historial de uso. Predeterminado: `true`.
  - **show_graph_grid**: Indica si se superpone una cuadrícula al gráfico. Predeterminado: `false`.
  - **graph_history_size**: Número de puntos conservados en el historial del gráfico. Debe estar entre 10 y 180. Predeterminado: `60`.
  - **pin_icon**: Icono del botón para fijar el menú cuando está desbloqueado. Predeterminado: `"\ue718"`.
  - **unpin_icon**: Icono del botón para desbloquear el menú cuando está fijado. Predeterminado: `"\ue77a"`.

## Marcadores disponibles
| Placeholder | Descripción |
|-------------|-------------|
| `{info[index]}` | GPU index (starting de 0) |
| `{info[name]}` | GPU name |
| `{info[utilization]}` | GPU utilization (%) |
| `{info[mem_total]}` | Total dedicated VRAM |
| `{info[mem_used]}` | Dedicated VRAM in use |
| `{info[mem_free]}` | Dedicated VRAM free |
| `{info[mem_shared_total]}` | Total shared system memory available to el GPU (useful para integrated GPUs) |
| `{info[mem_shared_used]}` | Shared system memory currently in use by el GPU |
| `{info[temp]}` | GPU temperature (°C o °F depending en `units`) |
| `{info[fan_speed]}` | Fan speed (%, 0 if unavailable) |
| `{info[power_draw]}` | Power draw (W, 0 if unavailable) |
| `{info[histograms][utilization]}` | Utilization history histogram |
| `{info[histograms][mem_used]}` | Memory usage history histogram |

> **Note en `mem_shared_*`:** Integrated GPUs (e.g., Intel HD Graphics, AMD Radeon integrated) have little o no dedicated VRAM y use system RAM instead. For these GPUs use `mem_shared_total` / `mem_shared_used` to see el actual memory usage.


## Ejemplo de estilos

```css
.gpu-widget {}
.gpu-widget.your_class {} /* If you are using class_name option */
.gpu-widget .widget-container {}
.gpu-widget .widget-container .label {}
.gpu-widget .widget-container .label.alt {}
.gpu-widget .widget-container .icon {}
.gpu-widget .label.status-low {}
.gpu-widget .label.status-medium {}
.gpu-widget .label.status-high {}
.gpu-widget .label.status-critical {}
/* GPU progress bar styles if enabled */
.gpu-widget .progress-container {}
```

<a id="popup-menu-styles"></a>
### Estilos del menú emergente
```css
.gpu-popup {
    background-color: rgba(28, 28, 28, 0.7);
    min-width: 400px;
}

.gpu-popup .header {
    background: transparent;
    padding: 12px 16px;
}
.gpu-popup .header .text {
    font-size: 16px;
    font-family: "Segoe UI";
    color: rgb(255, 255, 255);
}
.gpu-popup .header .pin-btn {
    font-size: 14px;
    background: transparent;
    font-family: "Segoe Fluent Icons";
    border: none;
    padding: 6px;
    color: rgba(255, 255, 255, 0.6);
}
.gpu-popup .header .pin-btn:hover {
    color: rgba(255, 255, 255, 0.6);
}
.gpu-popup .header .pin-btn.pinned {
    color: #ffffff;
}
/* Graph area */
.gpu-popup .graph-container {
    background:  transparent;
    min-height: 64px;
}
.gpu-popup .gpu-graph {
    color: #0f6bff;   /* set the graph line/fill color */
}
.gpu-popup .gpu-graph-grid {
    color: rgba(255, 255, 255, 0.05);  /* set the grid line color */
}
.gpu-popup .gpu-temp-graph {
    color: #ff6b35;  /* orange for temperature */
}
.gpu-popup .gpu-temp-graph-grid {
    color: rgba(255, 255, 255, 0.05);  /* set the grid line color */
}
.gpu-popup .graph-title {
    font-size: 12px;
    color: rgba(255, 255, 255, 0.5);
    font-family: 'Segoe UI';
    padding: 0px 0px 4px 14px;
    margin-top: 12px; /* Add top margin to separate from 2nd graph */
}
.gpu-popup .graph-title.first {
    margin-top: 0px; /* Remove top margin for the first graph title */
}
/* Stats grid */
.gpu-popup .stats {
    background: transparent;
    padding: 16px;
}
.gpu-popup .stats .stat-item {
    background-color: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.04);
    border-radius: 8px;
    padding: 8px 12px;
    margin: 8px;
}
.gpu-popup .stats .stat-label {
    font-size: 13px;
    color: rgba(255, 255, 255, 0.65);
    font-family: 'Segoe UI';
    font-weight: 400;
    padding: 6px 4px 2px 4px;
}
.gpu-popup .stats .stat-value {
    font-size: 20px;
    font-weight: 700;
    color: #ffffff;
    font-family: 'Segoe UI';
    padding: 0 4px 12px 4px;
}
```
