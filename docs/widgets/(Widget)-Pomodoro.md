# Widget: Temporizador Pomodoro

Temporizador Pomodoro.

| Opción | Tipo | Predeterminado | Descripción |
|------------|--------|---------|-----------------------------------------------------------------------------|
| `label`   | string | `\uf252 {remaining}` | Plantilla de la etiqueta para mostrar la información del temporizador. |
| `label_alt`   | string | `{session}/{total_sessions} - {remaining}` | Formato alternativo de la etiqueta que se puede activar. |
| `class_name`      | string  | `""` | Clase CSS adicional del widget. |
| `work_duration` | integer | `25` | Duración de las sesiones de trabajo, en minutos. |
| `break_duration` | integer | `5` | Duración de los descansos normales, en minutos. |
| `long_break_duration` | integer | `15` | Duración de los descansos largos, en minutos. |
| `long_break_interval` | integer | `4` | Cantidad de sesiones de trabajo antes de un descanso largo. |
| `auto_start_breaks` | boolean | `true` | Inicia automáticamente el temporizador del descanso al terminar una sesión de trabajo. |
| `auto_start_work` | boolean | `true` | Inicia automáticamente el temporizador de trabajo al terminar el descanso. |
| `sound_notification` | boolean | `true` | Reproduce un sonido al terminar el temporizador. |
| `show_notification` | boolean | `true` | Muestra una notificación de Windows al terminar el temporizador. |
| `session_target` | integer | `0` | Cantidad de sesiones objetivo (`0` significa que no hay límite). |
| `hide_on_break` | boolean | `false` | Oculta el widget durante los descansos. |
| `icons` | dict | [Ver más abajo](#icons-options) | Iconos para los distintos estados del temporizador. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks` | dict | [Ver más abajo](#available-callbacks) | Configura las acciones de interacción del widget. |
| `menu` | dict | [Ver más abajo](#menu-options) | Configura el aspecto y el comportamiento del menú del temporizador. |
| `progress_bar`       | dict    | [Ver más abajo](#progress-bar-options) | Ajustes de la barra de progreso.    |

<a id="icons-options"></a>
## Opciones de iconos

La opción `icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
icons:
  work: "\uf252"
  break_: "\uf253"
  paused: "\uf254"
```

<a id="menu-options"></a>
## Opciones del menú

La opción `menu` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
menu:
  blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "System"
  alignment: "right"
  direction: "down"
  offset_top: 6
  offset_left: 0
  circle_background_color: "#09ffffff"
  circle_work_progress_color: "#a6e3a1"
  circle_break_progress_color: "#89b4fa"
  circle_thickness: 8
  circle_size: 160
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
pomodoro:
  type: "yasb.pomodoro.PomodoroWidget"
  options:
    label: "<span>{icon}</span> {remaining}"
    label_alt: "<span>{icon}</span> {session}/{total_sessions} - {status}"
    work_duration: 25
    break_duration: 5
    long_break_duration: 15
    long_break_interval: 4
    auto_start_breaks: true
    auto_start_work: true
    sound_notification: true
    show_notification: true
    hide_on_break: false
    session_target: 8
    icons:
      work: "\uf252"
      break: "\uf253"
      paused: "\uf254"
    menu:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "System"
      alignment: "right"
      direction: "down"
      offset_top: 6
      offset_left: 0
      circle_background_color: "#09ffffff"
      circle_work_progress_color: "#88c0d0"
      circle_break_progress_color: "#a3be8c"
      circle_thickness: 8
      circle_size: 160
    callbacks:
      on_left: "toggle_menu"
      on_middle: "reset_timer"
      on_right: "toggle_label"
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label**: Format para mostrar timer information. Available variables: `{remaining}`, `{elapsed}`, `{session}`, `{total_sessions}`, `{status}`, `{icon}`.
  - `{remaining}` - Time left in el current phase (work o break), counting down. Example: `24:15`
  - `{elapsed}` - Total accumulated **work** time across all completed sessions plus el current work session progress. Break time es excluded. Holds steady during breaks. Example: after 2 full 25-min sessions y 10 min into el 3rd -> `01:00:00`
  - `{session}` - Current session number (1-based).
  - `{total_sessions}` - Target number of sessions, o `∞` if unlimited (`session_target: 0`).
  - `{status}` - Current timer state: `Work`, `Break`, o `Paused`.
  - `{icon}` - Icon para el current state, as configured in el `icons` option.
- **label_alt**: Formato alternativo de la etiqueta que se activa con el clic derecho (o mediante la acción configurada). Admite las mismas variables que `label`.
- **class_name**: Clase CSS adicional para aplicar estilos personalizados al widget.
- **work_duration**: Duración de las sesiones de trabajo en minutos (mínimo: 1).
- **break_duration**: Duración de los descansos normales en minutos (mínimo: 1).
- **long_break_duration**: Duración de los descansos largos en minutos (mínimo: 1).
- **long_break_interval**: Número de sesiones de trabajo antes de tomar un descanso largo (mínimo: 1).
- **auto_start_breaks**: Inicia automáticamente el temporizador del descanso cuando termina una sesión de trabajo.
- **auto_start_work**: Inicia automáticamente el temporizador de trabajo cuando termina un descanso.
- **sound_notification**: Reproduce una notificación sonora cuando termina el temporizador.
- **show_notification**: Muestra una notificación de Windows cuando termina el temporizador.
- **session_target**: Número objetivo de sesiones completadas (0 significa ilimitadas).
- **hide_on_break**: Oculta el widget durante los descansos.
- **icons**: Personaliza los iconos de los distintos estados del temporizador.
    - **work**: Icono de las sesiones de trabajo.
    - **break**: Icono de las sesiones de descanso.
    - **paused**: Icono del temporizador pausado.
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones disponibles](#available-callbacks).
- **menu**: Configura la apariencia y el comportamiento del menú del temporizador, incluido el indicador circular de progreso.
    - **blur:** Activa el efecto de desenfoque.
    - **round_corners:** Activa las esquinas redondeadas.
    - **round_corners_type:** Tipo de redondeado (`Normal` o `Small`).
    - **border_color:** Color del borde (`System`, `None` o hexadecimal).
    - **alignment:** Alineación del menú (`left`, `right` o `center`).
    - **direction:** Dirección de apertura (`up` o `down`).
    - **offset_top:** Desplazamiento superior del menú.
    - **offset_left:** Desplazamiento izquierdo del menú.
    - **circle_background_color:** Color de fondo del indicador circular.
    - **circle_work_progress_color:** Color del progreso de trabajo en el indicador circular.
    - **circle_break_progress_color:** Color del progreso del descanso en el indicador circular.
    - **circle_thickness:** Grosor del indicador circular.
    - **circle_size:** Tamaño del indicador circular.
- **progress_bar**: Diccionario con los ajustes de la barra de progreso. Incluye:
  - **enabled**: Indica si la barra de progreso está activada.
  - **progress_type**: Tipo de barra: `"circular"`, `"linear_horizontal"` o `"linear_vertical"`.
  - **position**: Posición de la barra: `"left"` o `"right"`.
  - **size**: Longitud de la barra (o diámetro si es circular). El mínimo es 1 y el máximo, 200.
  - **thickness**: Grosor de la barra. El mínimo es 1 y el máximo, 100.
  - **radius**: Radio de las esquinas de la barra lineal. El mínimo es 0 y el máximo, 100.
  - **color**: Color de la barra. Puede ser un color único o un degradado. Por ejemplo: `color: "#57948a"` o `color: ["#57948a", "#ff0000"]`.
  - **background_color**: Color de fondo de la barra.
  - **animation**: Indica si se activa la transición suave del valor de la barra de progreso.

<a id="available-callbacks"></a>
## Acciones disponibles
La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_timer"
  on_middle: "reset_timer"
  on_right: "toggle_label"
```

Acciones disponibles:

- **toggle_timer**: Start o pause el timer.
- **reset_timer**: Reset el current timer.
- **toggle_label**: Switch between main y alternative label format.
- **toggle_menu**: Show el timer management menu.


## Estilos disponibles
```css
.pomodoro-widget {} /*Style for widget.*/
.pomodoro-widget.your_class {} /* If you are using class_name option */
.pomodoro-widget .widget-container {} /*Style for widget container.*/
.pomodoro-widget .label {} /*Style for label.*/
.pomodoro-widget .icon {} /*Style for icon.*/
.pomodoro-widget .label.paused {} /*Style for label when timer is paused.*/
.pomodoro-widget .label.work {} /*Style for label during work sessions.*/
.pomodoro-widget .label.break {} /*Style for label during breaks.*/
.pomodoro-widget .icon.paused {} /*Style for icon when timer is paused.*/
.pomodoro-widget .icon.work {} /*Style for icon during work sessions.*/
.pomodoro-widget .icon.break {} /*Style for icon during breaks.*/
/* Pomodoro menu */
.pomodoro-menu {} /*Style for menu background.*/
.pomodoro-menu .header {} /*Style for menu header.*/
.pomodoro-menu .status {} /*Style for status text.*/
.pomodoro-menu .session {} /*Style for session counter.*/
.pomodoro-menu .boton {} /*Style for buttons.*/
.pomodoro-menu .boton.start {} /*Style for start button.*/
.pomodoro-menu .boton.reset {} /*Style for reset button.*/
.pomodoro-menu .boton.pause {} /*Style for pause button.*/
.pomodoro-menu .boton:hover {} /*Style for button hover effect.*/
.pomodoro-menu .boton:pressed {} /*Style for button pressed effect.*/

/* Pomodoro progress bar styles if enabled */
.pomodoro-widget .progress-container {}
```

## Ejemplo de CSS
```css
.pomodoro-widget {
    padding: 0 6px 0 6px;
}
.pomodoro-widget .icon {
    font-size: 12px;
    padding-right: 4px;
}
.pomodoro-widget .label.paused,
.pomodoro-widget .icon.paused {
    color: #7d7e8b;
}
.pomodoro-widget .label.work,
.pomodoro-widget .icon.work {
    color: #a6e3a1;
}
.pomodoro-widget .label.break,
.pomodoro-widget .icon.break {
    color: #89b4fa;
}
/* Pomodoro menu styling */
.pomodoro-menu {
    background-color: rgba(17, 17, 27, 0.2);
    border-radius: 8px;
}
.pomodoro-menu .header {
    font-size: 16px;
    font-weight: 600;
    max-height: 0px;
    color: #ffffff;
}
.pomodoro-menu .status {
    font-size: 18px;
    font-weight: 600;
    color: #cdd6f4;
}
.pomodoro-menu .session {
    font-size: 12px;
    color: #a6adc8;
}
.pomodoro-menu .boton {
    background-color: #3f4053;
    color: #cdd6f4;
    border: none;
    border-radius: 4px;
    padding: 6px 12px;
}
.pomodoro-menu .boton.start {
    background-color: #3f4053;
}
.pomodoro-menu .boton.reset {
    background-color: #3f4053;
}
.pomodoro-menu .boton:hover {
    background-color: rgba(255, 255, 255, 0.158);
}
.pomodoro-menu .boton.pause {
    background-color: #a6e3a1;
    color: #1e1e2e;
}
.pomodoro-menu .boton:pressed {
    background-color: #5a5b6e;
}
```

## Vista previa del widget
![Pomodoro YASB Widget](../assets/864209753-d1e2f3a4-b5c6-7890-1234-5678defabc90.png)
