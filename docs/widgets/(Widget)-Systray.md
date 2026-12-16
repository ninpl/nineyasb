# Widget: Bandeja del sistema
Muestra iconos del área de notificación.

| Opción | Tipo | Predeterminado | Descripción |
| --------------------------- | --------- | ------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `class_name`                | string    | `'systray'`   | Nombre de clase del widget principal.                                                                                           |
| `label_collapsed`           | string    | `'▼'`         | Etiqueta del botón para contraer cuando el contenedor de iconos sin fijar está oculto.                                                         |
| `label_expanded`            | string    | `'▶'`         | Etiqueta del botón para contraer cuando el contenedor de iconos sin fijar está visible.                                                          |
| `label_position`            | string    | `'left'`      | Posición del botón que contrae el contenedor de iconos sin fijar: `"left"` o `"right"`.                                       |
| `icon_size`                 | integer   | `16`          | Tamaño de los iconos de la bandeja del sistema (de 8 a 64).                                                    |
| `pin_click_modifier`        | string    | `'alt'`       | Tecla modificadora para fijar o liberar iconos: `"ctrl"`, `"alt"` o `"shift"`.                                                    |
| `show_unpinned`             | boolean   | `true`        | Indica si se muestra al iniciar el contenedor de iconos sin fijar.                                                                                |
| `show_unpinned_button`      | boolean   | `true`        | Indica si se muestra el botón para contraer los iconos sin fijar.                                                                           |
| `show_in_popup`             | boolean   | `false`       | Muestra los iconos sin fijar en una cuadrícula emergente en vez de en la barra.                                                             |
| `icons_per_row`             | integer   | `5`           | Cantidad de columnas de iconos en la cuadrícula emergente (de 1 a 12). Solo se usa si `show_in_popup` está activado.                                      |
| `popup`                     | dict      | [Ver más abajo](#popup-options) | Ajustes de apariencia de la ventana emergente. Solo se usan si `show_in_popup` está activado.                                                           |
| `show_battery`              | boolean   | `false`       | Indica si se muestra el icono de batería de la bandeja original.                                                                     |
| `show_volume`               | boolean   | `false`       | Indica si se muestra el icono de volumen de la bandeja original.                                                                      |
| `show_network`              | boolean   | `false`       | Indica si se muestra el icono de red de la bandeja original.                                                                     |
| `hide_icons`                | list      | `[]`          | Lista de procesos que se ocultan de la bandeja. La coincidencia es exacta y no distingue mayúsculas.                                               |
| `tooltip`                   | boolean   | `true`        | Indica si se muestra una ayuda emergente al pasar el cursor sobre un icono.                                                                    |
| `use_hook`                  | boolean   | `true`       | Indica si se usa el enganche de la bandeja del sistema. Con `false` se utiliza el monitor anterior; con `true`, el nuevo enganche. |


<a id="popup-options"></a>
## Opciones de la ventana emergente
| Opción | Tipo | Predeterminado | Descripción |
| ---------------------- | --------- | ------------ | ---------------------------------------------------------------------------- |
| `blur`                 | boolean   | `true`       | Aplica desenfoque o efecto acrílico al fondo de la ventana emergente.                           |
| `round_corners`        | boolean   | `true`       | Redondea las esquinas de la ventana emergente.                                       |
| `round_corners_type`   | string    | `'normal'`   | Tipo de redondeado: `"normal"` o `"small"`.                               |
| `border_color`         | string    | `'System'`   | Color del borde de la ventana emergente. Usa `"System"` para el color del sistema.        |
| `alignment`            | string    | `'right'`    | Alineación de la ventana respecto al botón: `"left"`, `"right"` o `"center"`. |
| `direction`            | string    | `'down'`     | Dirección de apertura: `"up"` o `"down"`.                                      |
| `offset_top`           | integer   | `6`          | Desplazamiento vertical en píxeles.                                                   |
| `offset_left`          | integer   | `0`          | Horizontal offset en píxeles.                                                 |


<a id="example-configuration"></a>
## Ejemplo de configuración
```yaml
systray:
  type: "yasb.systray.SystrayWidget"
  options:
    class_name: "systray"
    label_collapsed: "▼"
    label_expanded: "▶"
    label_position: "left" # Can be "left" or "right"
    icon_size: 16 # Can be any integer between 8 and 64
    pin_click_modifier: "alt" # Can be "ctrl", "alt" or "shift"
    show_unpinned: true
    show_unpinned_button: true
    show_battery: false
    show_volume: false
    show_network: false
    use_hook: true # Whether to use the new systray hook instead of the legacy systray monitor
    hide_icons: [] # Optional, list of process names to hide (e.g. ["discord"])
```

## Ejemplo de configuración del modo emergente

Cuando `show_in_popup` está activado, los iconos sin fijar se muestran en una cuadrícula emergente, como en Windows, en vez de aparecer en línea en la barra. Los iconos fijados permanecen en la barra.
```yaml
systray:
  type: "yasb.systray.SystrayWidget"
  options:
    class_name: "systray"
    label_collapsed: "▼"
    label_expanded: "▶"
    label_position: "right"
    icon_size: 16
    pin_click_modifier: "alt"
    show_in_popup: true
    icons_per_row: 4
    popup:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: None
      alignment: "center"
      direction: "down"
      offset_top: 6
      offset_left: 0
```

<a id="systray-widget-limitations"></a>
## Limitaciones de la bandeja del sistema
El widget de bandeja del sistema tiene algunas limitaciones:
- El widget no muestra los iconos de las aplicaciones que ignoran el mensaje `TaskbarCreated`. En ese caso, tampoco se mostrarán sus iconos en la bandeja del sistema. Es poco frecuente, pero ocurre, por ejemplo, con NVIDIA App. No es un error de YASB.
- En raras ocasiones, el icono puede ignorar los clics si la aplicación ya estaba en ejecución antes de iniciar YASB. Ocurre, por ejemplo, con Epic Games Launcher. Por ahora no hay una solución.

## Hook de bandeja frente a monitor
El hook de bandeja es una forma más fiable y eficiente de supervisar los iconos. Sin embargo, al conectarse al proceso `explorer.exe` mediante inyección de DLL, puede causar problemas con Defender u otros antivirus. Si estableces `use_hook: false`, se desactiva este método y se vuelve al método original de supervisión de la ventana de bandeja, menos intrusivo pero con más problemas de compatibilidad. Si el antivirus bloquea o elimina la DLL, el widget cambia automáticamente al modo heredado.

<a id="description-of-options"></a>
## Descripción de las opciones
- **class_name:** Nombre de clase del widget principal. Puedes cambiarlo si varias instancias de la bandeja necesitan estilos distintos.
- **label_collapsed:** Etiqueta del botón para contraer cuando el contenedor de iconos sin fijar está oculto.
- **label_expanded:** Etiqueta del botón para contraer cuando el contenedor de iconos sin fijar está visible.
- **label_position:** Posición del botón que contrae el contenedor de iconos sin fijar.
- **icon_size:** Tamaño de los iconos de la bandeja del sistema (de 8 a 64).
- **pin_click_modifier:** Tecla modificadora para fijar o liberar iconos: `"ctrl"`, `"alt"` o `"shift"`.
- **show_unpinned:** Indica si se muestra al iniciar el contenedor de iconos sin fijar.
- **show_unpinned_button:** Indica si se muestra el botón para contraer los iconos sin fijar.
- **show_in_popup:** Si está activado, los iconos sin fijar se muestran en una cuadrícula emergente (como el desbordamiento de la bandeja de Windows) en lugar de aparecer en línea. El botón de expansión o contracción abre el menú. Los iconos fijados permanecen en la barra.
- **icons_per_row:** Número de columnas de la cuadrícula emergente. Solo se usa cuando `show_in_popup` es `true`. Admite valores de 1 a 12.
- **popup:** Apariencia de la ventana emergente. Solo se usa cuando `show_in_popup` es `true`. Consulta la tabla de opciones de ventanas emergentes.
- **show_battery:** Indica si se muestra el icono de batería de la bandeja original.
- **show_volume:** Indica si se muestra el icono de volumen de la bandeja original.
- **show_network:** Indica si se muestra el icono de red de la bandeja original.
- **hide_icons:** Lista de nombres de procesos cuyos iconos se ocultarán. Cada nombre se compara exactamente (sin distinguir mayúsculas) con el nombre del ejecutable sin extensión. Por ejemplo, `hide_icons: ["discord"]` coincide con `Discord.exe`.
- **tooltip:** Indica si se muestra una ayuda emergente al pasar el cursor sobre un icono.
- **use_hook:** Indica si se usa el hook de bandeja del sistema. El valor predeterminado es `true`. `false` usa el monitor heredado; `true` usa el nuevo hook.

<a id="debug-options"></a>
## Opciones de depuración
Show unpinned button has a right click menu that allows you to refresh el systray icons.

## Estilos
```css
.systray {} /* The base widget style */
.systray .widget-container {} /* Style for the widget container */
.systray .unpinned-container {} /* Style for container with unpinned systray icons */
.systray .pinned-container {} /* Style for container with pinned systray icons */
.systray .pinned-container[forceshow=true] {} /* Style for pinned container when it is forced to show during dragging operation */
.systray .boton {} /* Style for the individual systray buttons/icons */
.systray .boton.dragging {} /* Style for the icon currently being dragged */
.systray .boton.drag-over {} /* Style for the icon being hovered over during a drag */
.systray .pinned-container.drop-target {} /* Style for the pinned container when it is an empty drop target */
.systray .unpinned-visibility-btn {} /* Style for the 'collapse unpinned icons' button */
.systray-popup {} /* Style for the popup window (when show_in_popup is true) */
.systray-popup-container {} /* Style for the popup grid container (when show_in_popup is true) */
```

## Ejemplo de CSS
```css
.systray {
    background: transparent;
    border: none;
    margin: 0;
}
.systray .unpinned-container {
    background: transparent;
}
.systray .pinned-container {
    background: transparent;
}
.systray .boton {
    border-radius: 4px;
    padding: 2px;
}

.systray .boton:hover {
    background: rgba(255, 255, 255, 0.2);
}
/* Icon being dragged, we already apply some transparency to it so you don't need to use it */
.systray .boton.dragging {}

.systray .boton.drag-over {
     background: rgba(255, 255, 255, 0.4);
}

.systray .pinned-container.drop-target {
    background: rgba(255, 255, 255, 0.1);
}
.systray .unpinned-visibility-btn {
    border-radius: 4px;
    height: 20px;
    width: 16px;
    border: none;
    outline: none;
}

.systray .unpinned-visibility-btn:checked {
    background: transparent;
}

.systray .unpinned-visibility-btn:hover {
    background: rgba(255, 255, 255, 0.1);
}

/* Popup styles (when show_in_popup is true) */

/* The icon the drag is hovering over (drop target icon) */
.systray-popup .boton.drag-over {
    background-color: rgba(255, 255, 255, 0.2);
}
/* Icon being dragged, we already apply some transparency to it so you don't need to use it */
.systray-popup .boton.dragging {}

.systray .pinned-container.pinned-container.drop-target {
    background-color: rgba(255, 255, 255, 0.1);
}
.systray-popup {
    background-color: rgba(48, 48, 48, 0.6);
    padding: 4px;
}
.systray-popup .boton {
    padding: 10px;
    margin: 0;
    border: 0;
    border-radius: 6px;
}
.systray-popup .boton:hover {
    background-color: rgba(255, 255, 255, 0.05);
}
```
