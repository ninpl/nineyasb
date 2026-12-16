# Configuración del widget: Reloj

Muestra la hora, la fecha, alarmas y temporizadores.

| Opción | Tipo | Predeterminado | Descripción |
| ------------------- | ------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `label`             | string  | `'\uf017 {%H:%M:%S}'`                                                                 | Plantilla de texto del reloj. Puedes usar marcadores como `{%H:%M:%S}`, `{icon}` o `{alarm}` para insertar datos de hora. |
| `label_alt`         | string  | `'\uf017 {%d-%m-%y %H:%M:%S}'`                                                        | Plantilla alternativa del reloj, útil para mostrar más información de hora.                         |
| `class_name`        | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `tooltip`           | boolean | `true`                                                                                | Si se debe mostrar el tooltip al pasar el cursor.                                                                               |
| `locale`            | string  | `""`                                                                                  | Configuración regional del reloj. Si no se indica, se deja vacía.                                  |
| `update_interval`   | integer | `1000`                                                                                | Intervalo en milisegundos para actualizar el reloj (de 0 a 60 000).                                      |
| `timezones`         | list    | `[]`                                                                                  | Lista de zonas horarias que se recorren. Cada zona debe ser un identificador válido.                              |
| `icons`         | dict    | `{}`                                                                                      | Diccionario de iconos para las distintas horas del día. Las claves deben seguir el formato `clock_HH`, donde HH va de `00` a `23`. |
| `alarm_icons`       | dict    | [Ver más abajo](#alarm-icons-options) | Iconos para los estados de alarma (activada, desactivada y pospuesta).                                                                  |
| `calendar` | dict | [Ver más abajo](#calendar-options) | Ajustes del calendario del widget. |
| `keybindings`       | list    | `[]`                                                                                  | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                                                                 |
| `callbacks`         | dict    | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el reloj.                                                                     |

<a id="alarm-icons-options"></a>
## Opciones de iconos de alarma

La opción `alarm_icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
alarm_icons:
  enabled: "\uf0f3"
  disabled: "\uf0a2"
  snooze: "\uf1f6"
```

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_calendar"
  on_middle: "next_timezone"
  on_right: "toggle_label"
```

Acciones disponibles:

- `toggle_label`: alterna entre `label` y `label_alt`.
- `update_label`: actualiza la etiqueta ahora.
- `next_timezone` - Switch to el next timezone in `timezones`.
- `toggle_calendar` - Open o close el calendar popup.
- `context_menu` - Show el context menu.
- `toggle_timer` - Open el timer dialog.
- `toggle_alarm` - Open el alarm dialog.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="calendar-options"></a>
## Opciones del calendario

La opción `calendar` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
calendar:
  blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "System"
  alignment: "right"
  direction: "down"
  offset_top: 6
  offset_left: 0
  country_code: null
  subdivision: null
  show_holidays: false
  holiday_color: "#FF6464"
  show_week_numbers: false
  show_years: false
  extended: false
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
clock:
  type: "yasb.clock.ClockWidget"
  options:
    label: "<span>{icon}</span> <span>{alarm}</span> {%H:%M:%S}"
    label_alt: "\uf017 {%d-%m-%y %H:%M:%S}"
    locale: ""
    update_interval: 1000
    timezones: []
    icons:
      clock_01 : "\udb85\udc3f"
      clock_02 : "\udb85\udc40"
      clock_03 : "\udb85\udc41"
      clock_04 : "\udb85\udc42"
      clock_05 : "\udb85\udc43"
      clock_06 : "\udb85\udc44"
      clock_07 : "\udb85\udc45"
      clock_08 : "\udb85\udc46"
      clock_09 : "\udb85\udc47"
      clock_10 : "\udb85\udc48"
      clock_11 : "\udb85\udc49"
      clock_12 : "\udb85\udc4a"
      clock_16 : "SNACK TIME !"
      clock_21 : "Zzz..."
      clock_22 : "Zzz..."
      clock_23 : "Zzz..."
    alarm_icons:
      enabled: "\uf0f3"
      disabled: "\uf0a2"
      snooze: "\uf1f6"
    calendar:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
      alignment: "center"
      direction: "down"
      offset_top: 6
      offset_left: 0
      show_holidays: false
      show_week_numbers: true
      show_years: true
      country_code: "AR"
      holiday_color: "#FF6464"
      extended: false
    callbacks:
      on_left: "toggle_calendar"
      on_middle: "next_timezone"
      on_right: "toggle_label"
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Formato de texto del reloj. Puedes usar marcadores como `{%H:%M:%S}`, `{icon}` o `{alarm}` para insertar la hora y los iconos dinámicamente.
- **label_alt:** Plantilla alternativa del reloj, útil para mostrar más información de hora.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **locale:** Configuración regional del reloj. Si no se indica, se deja vacía.
- **tooltip:** Indica si se muestra una ayuda emergente al pasar el cursor. Si está activada, muestra la fecha, la hora, la zona horaria y las alarmas activas.
- **update_interval:** Intervalo en milisegundos para actualizar el reloj (de 0 a 60 000).
- **timezones:** Lista de zonas horarias que se pueden recorrer. Si está vacía, YASB obtiene la información de zonas horarias del Registro de Windows.
- **icons:** Diccionario que asigna iconos a las horas del reloj. Las claves usan el formato `clock_HH`, donde `HH` es la hora en formato de 24 horas (00-23). De forma predeterminada, `clock_13` a `clock_23` reutilizan los iconos de `clock_01` a `clock_11`, salvo que se definan explícitamente.
- **alarm_icons:** Diccionario con los iconos de los estados de alarma:
  - **enabled:** Icono que se muestra cuando una alarma está activada.
  - **disabled:** Icono que se muestra cuando una alarma está desactivada o en la ventana emergente de alarma activa.
  - **snooze:** Icono que se muestra cuando una alarma está pospuesta.
- **calendar:** Diccionario con las opciones del calendario del widget. Incluye:
  - **blur:** Activa el efecto de desenfoque del calendario.
  - **round_corners:** Activa las esquinas redondeadas del calendario. (No se admite en Windows 10.)
  - **round_corners_type:** Define el tipo de esquinas redondeadas (`normal` o `small`). (No se admite en Windows 10.)
  - **border_color:** Define el color del borde del calendario. (No se admite en Windows 10.)
  - **alignment:** Alineación del calendario: `left`, `right` o `center`.
  - **direction:** Dirección de apertura del calendario: `up` o `down`.
  - **offset_top:** Desplazamiento desde la parte superior del contenedor del widget.
  - **offset_left:** Desplazamiento desde el lado izquierdo del contenedor del widget.
  - **country_code:** Código de país para los festivos (por ejemplo, `US` o `AR`).
  - **subdivision:** Código de subdivisión para los festivos (por ejemplo, `CA` para California o `Z` para Buenos Aires).
  - **show_holidays:** Indica si se muestran los festivos en el calendario.
  - **holiday_color:** Color para resaltar los festivos en el calendario (formato hexadecimal, por ejemplo, `#00A300`).
  - **show_week_numbers:** Indica si se muestran los números de semana.
  - **show_years:** Indica si se muestra la etiqueta del año en el calendario.
  - **extended:** Muestra un calendario ampliado con controles de alarmas y temporizadores, y los próximos festivos.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

Formato de reloj: https://docs.python.org/3/library/time.html#time.strftime

**Nota sobre los festivos:**
- `country_code` indica el país cuyos festivos se muestran (por ejemplo, `US` o `AR`). Si no se especifica, YASB intentará usar el código de país predeterminado según la configuración del sistema.
- `subdivision` permite seleccionar una región o estado concreto dentro del país (por ejemplo, `CA` para California o `Z` para Buenos Aires).
- Consulta la [lista de países y subdivisiones admitidos](https://github.com/vacanza/holidays?tab=readme-ov-file#available-countries).

## Ejemplo de estilos

```css
/* Clock widget base styles */
.clock-widget {}
/* If you are using class_name option, you can add custom styles here */
.clock-widget.your_class {}
.clock-widget .widget-container {}
.clock-widget .icon {}
.clock-widget .icon.clock_02 {}
.clock-widget .label {}
.clock-widget .label.clock_15 {}
.clock-widget .label.timer {}
.clock-widget .label.alarm {}
.clock-widget .label.alarm.snooze {}
.clock-widget .icon.alarm {}
.clock-widget .icon.alarm.snooze {}

/* All popup window in this widget share the .clock-popup base class */
/* Calendar popup styles */
.clock-popup.calendar {}
.clock-popup.calendar .calendar-layout {}
.clock-popup.calendar .calendar-table {}
.clock-popup.calendar .calendar-table::item {}
.clock-popup.calendar .calendar-table::item:selected {}
.clock-popup.calendar .day-label {}
.clock-popup.calendar .year-label {}
.clock-popup.calendar .month-label {}
.clock-popup.calendar .date-label {}
.clock-popup.calendar .week-label {}
.clock-popup.calendar .holiday-label {}
.clock-popup.calendar .extended-container {}
.clock-popup.calendar .upcoming-events-item {}
.clock-popup.calendar .upcoming-events-header {}

/* Alarm/Timer dialog styles */
.clock-popup {}
.clock-popup.alarm {}
.clock-popup.timer {}
.clock-popup .clock-popup-container {}
.clock-popup .clock-popup-footer {}
.clock-popup .clock-label-timer {}
.clock-popup .clock-input-time {}
.clock-popup .clock-input-time.colon {}
.clock-popup .alarm-input-title {}
.clock-popup .boton {}
.clock-popup .boton.day {}
.clock-popup .boton.quick-option {}
.clock-popup .boton.is-alarm-enabled {}
.clock-popup .boton.is-alarm-disabled {}
.clock-popup .boton.save {}
.clock-popup .boton.cancel {}
.clock-popup .boton.delete {}
.clock-popup .boton.start {}
.clock-popup .boton.alarm.small {}
.clock-popup .boton.timer.small {}

/* Active alarm popup styles */
.active-alarm-window {}
.active-alarm-window .alarm-title-icon {}
.active-alarm-window .alarm-title {}
.active-alarm-window .alarm-info {}
.active-alarm-window .boton {}

/* Context menu styles use global styles. For more info, see ../Styling.md#context-menu-styling */
```

## Ejemplo de estilos para el Calendar

```css
/* Clock Widget Styles */
.clock-widget {
    padding: 0 4px 0 0px;
}
.clock-widget .icon {
    color: #89dceb;
    font-size: 14px;
    padding-right: 4px;
}
.clock-widget .icon.alarm {
    color: #f38ba8;
    margin-left: 4px;
}
.clock-widget .label {
    color: #89dceb;
}
.clock-widget .label.alarm {
    color: #74b0ff;
    margin-left: 4px;
}

/* Calendar, Alarm, and Timer Popups */
.clock-popup.alarm,
.clock-popup.timer,
.clock-popup.calendar {
    min-width: 460px;
    background-color: rgba(17, 17, 27, 0.4);
}

.clock-popup.calendar .calendar-table,
.clock-popup.calendar .calendar-table::item {
    background-color: rgba(17, 17, 27, 0);
    color: rgba(162, 177, 196, 0.85);
    font-family: 'Segoe UI';
    margin: 0;
    padding: 0;
    border: none;
    outline: none;
}
.clock-popup.calendar .calendar-table::item:selected {
    color: #282936;
    font-weight: bold;
    background-color: #74b0ff;
    border-radius: 12px;
}
.clock-popup.calendar .day-label {
    margin-top: 20px;
}
.clock-popup.calendar .day-label,
.clock-popup.calendar .month-label,
.clock-popup.calendar .year-label,
.clock-popup.calendar .date-label {
    font-family: 'Segoe UI';
    font-size: 16px;
    color: #fff;
    font-weight: 700;
    min-width: 180px;
    max-width: 180px;
}
.clock-popup.calendar .month-label {
    font-weight: normal;
}
.clock-popup.calendar .year-label {
    font-weight: normal;
}
.clock-popup.calendar .date-label {
    font-size: 88px;
    font-weight: 900;
    color: rgb(255, 255, 255);
    margin-top: -20px;
}
.clock-popup.calendar .extended-container {
    border-left: 1px solid rgba(255, 255, 255, 0.2);
    background-color: transparent;
    padding-left: 16px;
}
.clock-popup.calendar .extended-container .boton.alarm.small,
.clock-popup.calendar .extended-container .boton.timer.small {
    min-width: 32px;
    min-height: 16px;
    font-size: 12px;
    padding: 4px 8px;
    border-radius: 2px;
}
.clock-popup.calendar .extended-container .upcoming-events-header {
    font-size: 12px;
    font-family: 'Segoe UI';
    font-weight: 600;
    margin: 4px 0 8px 0;
    color: #d2d6e2;
}
.clock-popup.calendar .extended-container .upcoming-events-item {
    font-size: 12px;
    font-family: 'Segoe UI';
    font-weight: 600;
    padding: 3px 0;
    color: #b2b6c0;
}
.clock-popup.calendar .extended-container .upcoming-events-item:hover {
    color: #ced1d8;
}

/* Alarm and Timer Dialog Containers */
.clock-popup.timer .clock-popup-container,
.clock-popup.alarm .clock-popup-container {
    padding: 16px;
}
.clock-popup.timer .clock-popup-footer,
.clock-popup.alarm .clock-popup-footer {
    padding: 16px;
    border-top: 1px solid rgb(0, 0, 0);
    background-color: rgba(0, 0, 0, 0.3);
}
.clock-popup .clock-label-timer {
    font-size: 13px;
    font-family: 'Segoe UI';
    font-weight: 600;
    color: #8d9196;
}
.clock-popup .clock-input-time {
    font-size: 48px;
    background-color: transparent;
    border: none;
    font-family: monospace, "Tahoma", "Segoe UI";
    font-weight: 600;
    color: #ced3d8;
}
.clock-popup .clock-input-time.colon {
    padding-bottom: 8px;
}

/* Dialog Buttons */
.clock-popup .boton {
    border-radius: 4px;
    font-family: 'Segoe UI';
    font-weight: 600;
    font-size: 13px;
    min-height: 28px;
    min-width: 64px;
    margin: 4px 0;
    background-color: rgba(255, 255, 255, 0.1);
}
.clock-popup .boton.save,
.clock-popup .boton.start,
.clock-popup .boton.delete,
.clock-popup .boton.cancel {
    min-width: 120px;
}

.clock-popup .boton.save,
.clock-popup .boton.start {
    background-color: rgba(0, 110, 255, 0.5);
    margin-right: 8px;
}

.clock-popup .boton.save:hover,
.clock-popup .boton.start:hover {
    background-color: rgba(0, 110, 255, 0.7);
}
.clock-popup .boton.delete {
    background-color: rgba(255, 80, 80, 0.5);
}
.clock-popup .boton.delete:hover {
    background-color: rgba(255, 80, 80, 0.7);
}
.clock-popup .boton.is-alarm-enabled {
    background-color: rgba(0, 110, 255, 0.5);
}
.clock-popup .boton.is-alarm-enabled:hover {
    background-color: rgba(0, 110, 255, 0.7);
}
.clock-popup .boton.is-alarm-disabled {
    background-color: rgba(255, 255, 255, 0.2);
}
.clock-popup .boton.day {
    background-color: rgba(255, 255, 255, 0.1);
    max-height: 20px;
    min-height: 20px;
}
.clock-popup .boton.day:checked {
    background-color: rgba(0, 110, 255, 0.5);
}
.clock-popup .boton.quick-option {
    background-color: rgba(255, 255, 255, 0.1);
}
.clock-popup .boton.quick-option:checked {
    background-color: rgba(0, 110, 255, 0.5);
}
.clock-popup .boton:hover {
    background-color: rgba(255, 255, 255, 0.2);
}
.clock-popup .boton:disabled {
    background-color: rgba(100, 100, 100, 0.2);
    color: rgba(150, 150, 150, 0.7);
}
.clock-popup .alarm-input-title {
    font-size: 14px;
    font-family: 'Segoe UI';
    font-weight: 600;
    color: #d2d6e2;
    background-color: rgba(255, 255, 255, 0.1);
    border: 1px solid transparent;
    border-radius: 4px;
    padding: 4px 8px;
    margin-top: 8px;
    outline: none;
    min-width: 300px;
}

.clock-popup .alarm-input-title:focus {
    border: 1px solid #0078D4;
}

/* Active Alarm Popup Window */
.active-alarm-window {
    background-color: rgba(255, 255, 255, 0.048);
    max-width: 500px;
    min-width: 500px;
    padding: 32px;
}
.active-alarm-window .alarm-title-icon {
    font-size: 64px;
    color: #ffffff;
    margin-bottom: 16px;
}
.active-alarm-window .alarm-title {
    font-size: 24px;
    font-family: 'Segoe UI';
    font-weight: 600;
    color: #ffffff;
    max-width: 500px;
    min-width: 500px;
}
.active-alarm-window .alarm-info {
    font-size: 16px;
    font-family: 'Segoe UI';
    font-weight: 600;
    color: #b2b6c0;
    margin-bottom: 32px;
}
.active-alarm-window .boton {
    border-radius: 4px;
    font-family: 'Segoe UI';
    font-weight: 600;
    font-size: 14px;
    min-height: 36px;
    min-width: 100px;
    margin: 0 4px;
    background-color: rgba(255, 255, 255, 0.1);
}
.active-alarm-window .boton:hover {
    background-color: rgba(255, 255, 255, 0.3);
}
```

## Vista previa del widget
![Clock YASB Widget](../assets/792254956-fr651bd1-gtdc-8966-e89a5edca704.png)
