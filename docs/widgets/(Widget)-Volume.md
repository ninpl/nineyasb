# Opciones del widget: Volumen

Consulta y controla el volumen del sistema.

| Opción | Tipo | Predeterminado | Descripción |
|--------------|--------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`      | string | `'{icon} {level}'`                                                         | Formato de la etiqueta. `{icon}` inserta el icono y `{level}` el nivel de volumen. |
| `label_alt`  | string | `'{icon} {level}'`                                                         | Formato alternativo de la etiqueta para mostrar más información sobre el volumen. |
| `class_name`      | string | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `scroll_step`     | int     | `2`                  | Incremento del volumen al desplazar la rueda, en puntos porcentuales (1-100). |
| `invert_wheel`     | boolean     | `false`                  | Invierte la dirección de la rueda, útil en los paneles táctiles de portátiles. |
| `slider_beep`   | boolean | `true`              | Reproduce un sonido al soltar el control deslizante del volumen. |
| `mute_text` | string  | `'silenciado'` | Texto que muestra `{level}` cuando el volumen está silenciado. |
| `tooltip`  | boolean  | `true`        | Muestra información emergente al pasar el cursor. |
| `icons` | dict  | [Ver más abajo](#icons-options) | Diccionario de iconos para los distintos niveles de volumen. |
| `callbacks`  | dict   | [Ver más abajo](#callbacks) | Acciones asociadas a los eventos del ratón en el widget. |
| `audio_menu` | dict | [Ver más abajo](#audio-menu-options)  | Ajustes del menú de audio. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `progress_bar`       | dict    | [Ver más abajo](#progress-bar-options) | Ajustes de la barra de progreso.    |


<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_volume_menu"
  on_middle: "do_nothing"
  on_right: "toggle_mute"
```

Acciones disponibles:

- `toggle_label`: alterna entre `label` y `label_alt`.
- `update_label`: actualiza la etiqueta ahora.
- `toggle_mute`: silencia o activa el sonido de los altavoces.
- `toggle_volume_menu`: abre o cierra el menú de audio.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="icons-options"></a>
## Opciones de iconos

La opción `icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
icons:
  muted: "\ueee8"
  10: "\uf026"
  30: "\uf027"
  60: "\uf027"
  100: "\uf028"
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
volume:
  type: "yasb.volume.VolumeWidget"
  options:
    label: "<span>{icon}</span> {level}"
    label_alt: "{level}"
    icons:
      "muted": "\ueee8" # Icono de volumen silenciado
      "10": "\uf026"  # Icono para 0-10 % de volumen
      "30": "\uf027"  # Icono para 11-30 % de volumen
      "60": "\uf027"  # Icono para 31-60 % de volumen
      "100": "\uf028" # Icono para 61-100 % de volumen
    audio_menu:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
      alignment: "right"
      direction: "down"
    callbacks:
      on_left: "toggle_volume_menu"
      on_right: "toggle_mute"
```
<a id="audio-menu-options"></a>
## Opciones del menú de audio
```yaml
    audio_menu:
      blur: true # Enable blur effect for the menu
      round_corners: true # Enable round corners for the menu (not supported on Windows 10)
      round_corners_type: "normal" # Set the type of round corners for the menu (normal, small) (not supported on Windows 10)
      border_color: "system" # Set the border color for the menu, "system", Hex color or None
      alignment: "right" # Set the alignment of the menu (left, right, center)
      direction: "down" # Set the direction of the menu (up, down)
      offset_top: 6 # Set the top offset of the menu
      offset_left: 0 # Set the left offset of the menu
      show_apps: true # Whether to show the list of applications with audio sessions (default: false)
      show_app_labels: false # Whether to show application labels in the audio menu
      show_app_icons: true # Whether to show application icons in the audio menu
      show_apps_expanded: false # Whether application volumes are expanded by default when opening the menu
      app_icons: # Icons for the toggle button to expand/collapse application volumes
        toggle_down: "\uf078" # Icon for btn collapsed state
        toggle_up: "\uf077" # Icon for btn expanded state
```
<a id="description-of-options"></a>
## Descripción de las opciones

- **label**: formato de la etiqueta. `{icon}` inserta el icono y `{level}` el porcentaje o el texto de silencio.
- **label_alt**: formato alternativo de la etiqueta.
- **class_name**: clase CSS adicional para personalizar el widget.
- **mute_text**: texto de `{level}` cuando el volumen está silenciado. Predeterminado: `"silenciado"`.
- **tooltip**: muestra información emergente al pasar el cursor.
- **scroll_step**: incremento del volumen al desplazar la rueda, en puntos porcentuales (1-100).
- **invert_wheel**: invierte la dirección de la rueda, útil en paneles táctiles.
- **slider_beep**: reproduce un sonido al soltar el control de volumen.
- **icons**: diccionario de iconos para los niveles de volumen. Las claves indican el límite superior (por ejemplo, `"10"`, `"30"`). `"muted"` define el icono de silencio. Con un volumen del 25 %, se usa el icono de `"30"`.
- **audio_menu**: diccionario con los ajustes del menú:
  - **blur**: activa el desenfoque del menú.
  - **round_corners**: redondea las esquinas (no compatible con Windows 10).
  - **round_corners_type**: tipo de esquina: `normal` o `small`.
  - **border_color**: color del borde; admite `system`, un valor hexadecimal o `None`.
  - **alignment**: alineación horizontal: `left`, `right` o `center`.
  - **direction**: dirección de apertura: `up` o `down`.
  - **offset_top**: desplazamiento vertical superior.
  - **offset_left**: desplazamiento horizontal.
  - **show_apps**: muestra las aplicaciones con sesiones de audio.
  - **show_app_labels**: muestra los nombres de las aplicaciones.
  - **show_app_icons**: muestra los iconos de las aplicaciones.
  - **show_apps_expanded**: expande los controles de volumen al abrir el menú. Si es `false` (predeterminado), quedan contraídos hasta pulsar el botón.
  - **app_icons**: iconos del botón que expande o contrae los controles:
    - **toggle_down**: icono cuando los controles están contraídos.
    - **toggle_up**: icono cuando están expandidos.
- **keybindings**: lista de atajos de teclado globales. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks**: acciones asociadas a los botones del ratón. Consulta [Acciones de retorno](#callbacks).
- **progress_bar**: ajustes de la barra de progreso:
  - **enabled**: activa o desactiva la barra.
  - **progress_type**: tipo: `circular`, `linear_horizontal` o `linear_vertical`.
  - **position**: posición: `left` o `right`.
  - **size**: longitud (o diámetro si es circular), entre 1 y 200.
  - **thickness**: grosor, entre 1 y 100.
  - **radius**: radio de las esquinas de las barras lineales, entre 0 y 100.
  - **color**: Color de la barra de progreso. Puede ser un color único o un degradado. Por ejemplo: `color: "#57948a"` o `color: ["#57948a", "#ff0000"]`.
  - **background_color**: Color de fondo de la barra de progreso.
  - **animation**: Indica si se debe activar la transición suave del valor de la barra de progreso.

## Estilos disponibles
```css
.volume-widget {}
.volume-widget.your_class {} /* If you are using class_name option */
.volume-widget .widget-container {}
.volume-widget .label {}
.volume-widget .label.alt {}
.volume-widget .icon {}
.volume-widget .label.muted {} /* Applied when audio is muted */
.volume-widget .icon.muted {} /* Applied when audio is muted */
.volume-widget .label.no-device {} /* Applied when no audio device is connected */
.volume-widget .icon.no-device {} /* Applied when no audio device is connected */
/* Volume progress bar styles if enabled */
.volume-widget .progress-container {}
/* Audio menu styles */
.volume-widget .audio-menu {}
/* System volume */
.audio-menu .system-volume-container .volume-slider {}
.audio-menu .system-volume-container .volume-slider::groove {}
.audio-menu .system-volume-container .volume-slider::handle{}
/* Device list styles */
.audio-menu .audio-container .device {}
.audio-menu .audio-container .device.selected {}
.audio-menu .audio-container .device:hover {}
/* Toggle button for application volumes (if is enabled) */
.audio-menu .toggle-apps {}
.audio-menu .toggle-apps.expanded {}
.audio-menu .toggle-apps:hover {}
/* Container for application volumes (if is enabled) */
.audio-menu .apps-container {} /* Individual application volume container */
.audio-menu .apps-container .app-volume {} /* Individual application volume container */
.audio-menu .apps-container .app-volume:hover {}
.audio-menu .apps-container .app-volume .app-label {} /* Application label */
.audio-menu .apps-container .app-volume .app-icon-container .app-icon {} /* Application icon */
.audio-menu .apps-container .app-volume .app-slider {} /* Application volume slider */
```

## Ejemplo de estiloss
```css
.volume-widget .icon {
	color: #74b0ff;;
	margin:0 2px 0 0;
}
.audio-menu {
    background-color:rgba(17, 17, 27, 0.4);
    min-width: 300px;
}
/* System volume */
.audio-menu .system-volume-container .volume-slider {
    border: none;
}
/* Device list styles */
.audio-menu .audio-container .device {
    background-color:transparent;
    border: none;
    padding:6px 8px 6px 4px;
    margin: 2px 0;
    font-size: 12px;
    border-radius: 4px;
}
.audio-menu .audio-container .device.selected {
    background-color: rgba(255, 255, 255, 0.085);

}
.audio-menu .audio-container .device:hover {
    background-color: rgba(255, 255, 255, 0.06);
}
/* Toggle button for application volumes (if is enabled) */
.audio-menu .toggle-apps {
    background-color: transparent;
    border: none;
    padding: 0;
    margin: 0;
    min-height: 24px;
    min-width: 24px;
    border-radius: 4px;
}
.audio-menu .toggle-apps.expanded {
    background-color: rgba(255, 255, 255, 0.1);
}
.audio-menu .toggle-apps:hover {
    background-color: rgba(255, 255, 255, 0.15);

}
/* Container for application volumes (if is enabled) */
.audio-menu .apps-container {
    padding: 8px;
    margin-top:20px;
    border-radius: 8px;
    background-color:rgba(255, 255, 255, 0.062)
}
.audio-menu .apps-container .app-volume .app-icon-container {
    min-width: 40px;
    min-height: 40px;
    max-width: 40px;
    max-height: 40px;
    border-radius: 6px;
    margin-right: 8px;
}
.audio-menu .apps-container .app-volume .app-icon-container:hover {
    background-color: rgba(255, 255, 255, 0.1);
}
```

## Vista previa del widget
![Volume YASB Widget](../assets/119849t2-ty6f89d1-as5e-9982-t6d7ddbdda70.png)
