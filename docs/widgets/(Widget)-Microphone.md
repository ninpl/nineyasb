# Configuración del widget: Micrófono

Muestra y controla el micrófono.

| Opción            | Tipo    | Predeterminado                                                                 | Descripción |
|-------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`           | string  | `'{icon}'`                        | Formato de la etiqueta del micrófono. Muestra el icono o el nivel. |
| `label_alt`       | string  | `'{icon} {level}%'`       | Formato alternativo de la etiqueta del micrófono. |
| `class_name`      | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `mute_text` | string  | `'silenciado'` | Texto de `{level}` cuando el micrófono está silenciado. |
| `tooltip`  | boolean  | `true`        | Muestra información emergente al pasar el cursor. |
| `scroll_step`     | int     | `2`                  | Incremento del volumen al desplazar la rueda, en puntos porcentuales (1-100). |
| `invert_wheel`     | boolean     | `false`                  | Invierte la dirección de la rueda, útil en los paneles táctiles de portátiles. |
| `icons`       | dict    | `{'normal': '\uf130', 'muted': '\uf131'}` | Iconos del micrófono. |
| `callbacks`       | dict    | [Ver más abajo](#callbacks) | Acciones asociadas a los eventos del ratón en el widget. |
| `keybindings`     | list    | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `mic_menu` | dict | [Ver más abajo](#mic-menu-options) | Ajustes del menú del micrófono. |
| `progress_bar`       | dict    | [Ver más abajo](#progress-bar-options) | Ajustes de la barra de progreso.    |


<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_mic_menu"
  on_middle: "toggle_label"
  on_right: "toggle_mute"
```

Acciones disponibles:

- `toggle_label`: alterna entre `label` y `label_alt`.
- `toggle_mute`: silencia o activa el micrófono.
- `toggle_mic_menu`: abre o cierra el menú del micrófono.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="mic-menu-options"></a>
## Opciones del menú del micrófono

La opción `mic_menu` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
mic_menu:
  blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "system"
  alignment: "right"
  direction: "down"
  offset_top: 6
  offset_left: 0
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
microphone:
  type: "yasb.microphone.MicrophoneWidget"
  options:
    label: "<span>{icon}</span>"
    label_alt: "<span>{icon}</span> {level}"
    mute_text: "mute"
    icons:
      normal: "\uf130"
      muted: "\uf131"
    mic_menu:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
      alignment: "right"
      direction: "down"
    callbacks:
      on_left: "toggle_mic_menu"
      on_middle: "toggle_label"
      on_right: "toggle_mute"
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Formato de texto del widget de micrófono. Muestra el icono o el nivel del micrófono.
- **label_alt:** Formato alternativo del widget de micrófono. Muestra el icono o el nivel del micrófono.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **tooltip:** Indica si se muestra una ayuda emergente al pasar el cursor.
- **mute_text:** Texto que representa el volumen silenciado en `{level}`.
- **scroll_step:** Tamaño del incremento de volumen al usar la rueda del ratón, en puntos porcentuales (1–100).
- **invert_wheel:** Invierte la dirección de la rueda del ratón (útil en paneles táctiles de portátiles).
- **icons:** Diccionario con los iconos del widget. Las claves son `normal` y `muted`; los valores son los caracteres Unicode de los iconos.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **mic_menu:** Diccionario con las opciones del menú del widget:
  - **blur:** Activa el efecto de desenfoque del menú.
  - **round_corners:** Activa las esquinas redondeadas. (No se admite en Windows 10.)
  - **round_corners_type:** Define el tipo de esquinas (`normal` o `small`). (No se admite en Windows 10.)
  - **border_color:** Define el color del borde del menú. Admite `system`, un valor hexadecimal o `None`. (No se admite en Windows 10.)
  - **alignment:** Alineación del menú (`left` o `right`).
  - **direction:** Dirección de apertura (`up` o `down`).
  - **offset_top:** Desplazamiento superior del menú.
  - **offset_left:** Desplazamiento izquierdo del menú.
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

## Estilos disponibles
```css
.microphone-widget {}
.microphone-widget.your_class {} /* If you are using class_name option */
.microphone-widget .widget-container {}
.microphone-widget .label {}
.microphone-widget .label.alt {}
.microphone-widget .icon {}
.microphone-widget .label.muted {} /* Applied when microphone is muted */
.microphone-widget .icon.muted {} /* Applied when microphone is muted */
.microphone-widget .label.no-device {} /* Applied when no microphone device is connected */
.microphone-widget .icon.no-device {} /* Applied when no microphone device is connected */
/* Microphone progress bar styles if enabled */
.microphone-widget .progress-container {}
/* Microphone menu styles */
.microphone-widget .microphone-menu {}
/* System microphone volume */
.microphone-menu .system-volume-container .volume-slider {}
.microphone-menu .system-volume-container .volume-slider::groove {}
.microphone-menu .system-volume-container .volume-slider::handle{}
/* Device list styles (if multiple microphones) */
.microphone-menu .microphone-container .device {}
.microphone-menu .microphone-container .device.selected {}
.microphone-menu .microphone-container .device:hover {}
```

## Ejemplo de estiloss
```css
.microphone-widget .icon {
    color: #ff6b6b;
    margin: 0 2px 0 0;
}
.microphone-menu {
    background-color: rgba(17, 17, 27, 0.4);
    min-width: 300px;
}
/* System microphone volume */
.microphone-menu .system-volume-container .volume-slider {
    border: none;
}
/* Device list styles */
.microphone-menu .microphone-container .device {
    background-color: transparent;
    border: none;
    padding: 6px 8px 6px 4px;
    margin: 2px 0;
    font-size: 12px;
    border-radius: 4px;
}
.microphone-menu .microphone-container .device.selected {
    background-color: rgba(255, 255, 255, 0.085);
}
.microphone-menu .microphone-container .device:hover {
    background-color: rgba(255, 255, 255, 0.06);
}
```
