# Configuración del widget: Brillo de pantalla

Consulta y ajusta el brillo de las pantallas.

| Opción | Tipo | Predeterminado | Descripción |
|-----------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`         | string  | `"{icon}"`                                                   | Plantilla de texto del widget de brillo. |
| `label_alt`     | string  | `"Brillo {percent}%"`                                          | Plantilla de texto alternativa del widget de brillo. |
| `tooltip`  | boolean  | `True`        | Si se debe mostrar el tooltip al pasar el cursor. |
| `scroll_step`   | integer | `1`                                                                       | Incremento del brillo al desplazar la rueda. Debe estar entre 1 y 100. |
| `invert_wheel`     | boolean     | `false`                  | Indica si se invierte el sentido de desplazamiento de la rueda; puede ser útil en paneles táctiles de portátiles. |
| `brightness_icons` | list  | [Ver más abajo](#brightness-icons) | Lista de iconos para los distintos niveles de brillo. Se elige el icono según el porcentaje actual. |
| `brightness_toggle_level` | list | `[]` | Niveles de brillo que se recorren al hacer clic en el widget. |
| `ddc_poll_interval` | integer | `60` | Segundos entre consultas DDC/CI en segundo plano para monitores externos (de `0` a `600`). Con `0` se desactivan; la ventana emergente se actualiza al abrirse. Las pantallas de portátiles usan eventos de energía. |
| `auto_light` | boolean | `False` | Indica si el icono cambia automáticamente según el nivel de brillo actual. |
| `auto_light_icon` | string | `"\udb80\udce1"` | Icono que se muestra cuando `auto_light` está activado. |
| `auto_light_night_level` | int | `50` | Nivel de brillo a partir del cual el widget cambia al modo nocturno. |
| `auto_light_day_level` | int | `100` | Nivel de brillo a partir del cual el widget cambia al modo diurno. |
| `auto_light_night_start_time` | string | `"20:00"` | Hora de inicio del periodo nocturno. |
| `auto_light_night_end_time` | string | `"06:30"` | Hora de fin del periodo nocturno. |
| `brightness_menu` | dict | [Ver más abajo](#brightness-menu-options) | Ajustes del menú del widget. |
| `callbacks`     | dict    | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el brillo. |
| `progress_bar`       | dict    | [Ver más abajo](#progress-bar-options) | Ajustes de la barra de progreso.    |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |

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
- `toggle_level_next` - Set el next brightness level de `brightness_toggle_level`.
- `toggle_level_prev` - Set el previous brightness level de `brightness_toggle_level`.
- `toggle_brightness_menu` - Open o close el brightness menu.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

## Iconos de brillo

El valor predeterminado de `brightness_icons` es:

```yaml
brightness_icons:
  - "\udb80\udcde"  # Icon for 0-25% brightness
  - "\udb80\udcdd"  # Icon for 26-50% brightness
  - "\udb80\udcdf"  # Icon for 51-75% brightness
  - "\udb80\udce0"  # Icon for 76-100% brightness
```

<a id="brightness-menu-options"></a>
## Opciones del menú de brillo

La opción `brightness_menu` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
brightness_menu:
  blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "System"
  alignment: "right"
  direction: "down"
  offset_top: 6
  offset_left: 0
  contrast_icon: "\ue7a1"
  brightness_icon: "\ue706"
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
  brightness:
    type: "yasb.brightness.BrightnessWidget"
    options:
      label: "<span>{icon}</span>"
      label_alt: "Brillo {percent}%"
      tooltip: true
      brightness_toggle_level: [0, 50, 100]
      auto_light: false
      auto_light_icon: "\udb80\udce1"
      auto_light_night_level: 35
      auto_light_night_start_time: "19:00"
      auto_light_night_end_time: "06:45"
      auto_light_day_level: 75
      brightness_icons: [
        "\udb80\udcde",  # Icon for 0-25% brightness
        "\udb80\udcdd",  # Icon for 26-50% brightness
        "\udb80\udcdf",  # Icon for 51-75% brightness
        "\udb80\udce0"   # Icon for 76-100% brightness
      ]
      brightness_menu:
        blur: true
        round_corners: true
        round_corners_type: "normal"
        border_color: "System"
        alignment: "right"
        direction: "down"
        brightness_icon: "\ue706"
        contrast_icon: "\ue7a1"
      callbacks:
        on_left: "toggle_brightness_menu"
        on_right: "toggle_label"
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** Formato de texto de la etiqueta. Puedes usar marcadores como `{icon}` o `{percent}` para insertar información dinámicamente.
- **label_alt:** Formato alternativo de la etiqueta de brillo, útil para mostrar información adicional, como el porcentaje.
- **tooltip:** Indica si se muestra una ayuda emergente al pasar el cursor.
- **scroll_step:** Incremento del brillo al desplazar la rueda. Debe estar entre 1 y 100.
- **brightness_icons:** Lista de iconos para los distintos niveles de brillo. Se elige el icono según el porcentaje actual.
- **brightness_toggle_level:** Lista de niveles de brillo (porcentaje) que se recorren con las acciones `toggle_level_next` y `toggle_level_prev`. Está vacía de forma predeterminada, lo que desactiva esta función.
- **ddc_poll_interval:** Frecuencia, en segundos, con la que se consultan en segundo plano los monitores DDC/CI externos. Rango: `0`–`600`; predeterminado: `60`. Usa `0` para desactivar las consultas en segundo plano. Al abrir el menú de brillo se actualizan igualmente. El brillo de las pantallas de portátiles no usa esta consulta.
- **brightness_menu**: Diccionario con las opciones del menú. Incluye:
  - **blur**: Activa el efecto de desenfoque del menú.
  - **round_corners**: Activa las esquinas redondeadas del menú. (No se admite en Windows 10.)
  - **round_corners_type**: Define el tipo de esquinas redondeadas (`normal` o `small`). (No se admite en Windows 10.)
  - **border_color**: Define el color del borde del menú. (No se admite en Windows 10.)
  - **alignment**: Alineación del menú: `left` o `right`.
  - **direction**: Dirección de apertura del menú: `up` o `down`.
  - **offset_top**: Desplazamiento superior del menú.
  - **offset_left**: Desplazamiento izquierdo del menú.
  - **brightness_icon**: Icono del control deslizante de brillo.
  - **contrast_icon**: Icono del control deslizante de contraste.
- **auto_light:** Indica si el icono cambia automáticamente según el nivel de brillo actual.
- **auto_light_icon:** Icono que se muestra cuando `auto_light` está activado.
- **auto_light_night_level:** Nivel de brillo a partir del cual el widget cambia al modo nocturno.
- **auto_light_day_level:** Nivel de brillo a partir del cual el widget cambia al modo diurno.
- **auto_light_night_start_time:** Hora de inicio del periodo nocturno.
- **auto_light_night_end_time:** Hora de fin del periodo nocturno.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **progress_bar**: Diccionario con los ajustes de la barra de progreso. Incluye:
  - **enabled**: Indica si la barra de progreso está activada.
  - **progress_type**: Tipo de barra de progreso: `"circular"`, `"linear_horizontal"` o `"linear_vertical"`.
  - **position**: Posición de la barra: `"left"` o `"right"`.
  - **size**: Longitud de la barra (o diámetro si es circular). El mínimo es 1 y el máximo, 200.
  - **thickness**: Grosor de la barra. El mínimo es 1 y el máximo, 100.
  - **radius**: Radio de las esquinas de la barra lineal. El mínimo es 0 y el máximo, 100.
  - **color**: Color de la barra. Puede ser un color único o un degradado. Por ejemplo: `color: "#57948a"` o `color: ["#57948a", "#ff0000"]`.
  - **background_color**: Color de fondo de la barra de progreso.
  - **animation**: Indica si se activa la transición suave del valor de la barra de progreso.

## Ejemplo de estilos
```css
.brightness-widget {}
.brightness-widget .widget-container {}
.brightness-widget .widget-container .label {}
.brightness-widget .widget-container .icon {}
```

## Estilos para el brightness popup menu
```css
.brightness-menu {
    background-color: rgba(36, 36, 36, 0.75);
    min-width: 300px;
}
/* Grouping for monitor rows including title and sliders */
.brightness-menu .monitor-row {
    background-color: rgba(139, 69, 19, 0);
    margin: 12px;
}
/*
.monitor-0 is indexed as the first monitor row,
adjust if you have multiple monitors and want to style them differently correctly.
*/
.brightness-menu .monitor-row.monitor-0 {
    margin-bottom: 0;
}
.brightness-menu .monitor-title  {
    font-size: 13px;
    font-weight: 600;
    color: #ffffff;
    margin-top: 4px;
}
.brightness-menu .monitor-subtitle {
    font-size: 11px;
    color: #a6adc8;
    margin-top: 2px;
    margin-bottom: 8px;
}
/* Container for the sliders to create a grouped appearance including icons and sliders */
.brightness-menu .deslizador-rows {
    background-color: rgba(255, 255, 255, 0.05);
    border-radius: 8px;
    padding: 16px;
}
.brightness-menu .deslizador-icon {
    font-family: "Segoe Fluent Icons";
}
.brightness-menu .deslizador-row {
    margin: 4px 0;
    padding: 8px 0px;
}
/* optional styles for the brightness and contrast sliders */
.brightness-slider::groove {}
.contrast-slider::groove {}
.brightness-slider::handle{}
.contrast-slider::handle{}

/* Brightness progress bar styles if enabled */
.brightness-widget .progress-container {}
```
## Vista previa del widget
![Brightness YASB Widget](../assets/97267927-44d7-4cf5-8c93-b2cff8c40817.png)
