# Opciones del widget: Multimedia

Muestra información y controles multimedia.

> [!NOTE]
> La línea de tiempo y el desplazamiento solo funcionan si el reproductor informa de la posición y la duración mediante la API multimedia de Windows. Muchos navegadores y aplicaciones no proporcionan esos datos o envían valores incorrectos; por eso, el control de búsqueda puede permanecer desactivado o funcionar de forma imprecisa. YASB muestra los datos que proporciona el sistema. Si la aplicación de origen no ofrece una línea de tiempo válida, el widget no puede habilitar esta función.

| Opción | Tipo | Predeterminado | Descripción |
| -------------------------             | --------- | ---------                                                 | -------------------------------------                               |
| `label`                               | string    | `"{title}"`                                               | Plantilla de texto de la etiqueta principal del widget multimedia.                         |
| `label_alt`                           | string    | `"{artist} - {title}"`                                    | Plantilla alternativa de texto del widget multimedia.                  |
| `separator`                           | string    | `" - "`                                                   | Separador dinámico. Se elimina automáticamente cuando no se usa. Consulta más abajo.          |
| `class_name`                          | string    | `""`                                                      | Clase CSS personalizada del widget.                           |
| `max_field_size`                      | dict      |                                                           | Tamaño máximo de los campos de etiqueta.                                     |
| `max_field_size.label`                | integer   | 15                                                        | Tamaño máximo de la etiqueta principal.                                    |
| `max_field_size.label_alt`            | integer   | 30                                                        | Tamaño máximo de la etiqueta alternativa.                             |
| `max_field_size.truncate_whole_label` | boolean   | true                                                      | Indica si se recorta toda la etiqueta cuando supera el tamaño máximo. |
| `show_thumbnail`                      | boolean   | true                                                      | Indica si se muestra la miniatura multimedia.                                |
| `controls_only`                       | boolean   | false                                                     | Indica si solo se muestran los controles multimedia.                            |
| `controls_left`                       | boolean   | true                                                      | Indica si los controles se colocan a la izquierda.                       |
| `controls_hide`                       | boolean   | false                                                     | Indica si se ocultan los botones de control multimedia.                          |
| `hide_empty`                          | boolean   | false                                                     | Indica si se oculta el widget cuando no hay información multimedia.      |
| `thumbnail_alpha`                     | integer   | 50                                                        | Nivel de transparencia de la miniatura.                     |
| `thumbnail_padding`                   | integer   | 8                                                         | Margen interior alrededor de la miniatura.                                   |
| `thumbnail_corner_radius`             | integer   | 0                                                         | Radio de las esquinas de la miniatura.                                |
| `symmetric_corner_radius`             | boolean   | false                                                     | Indica si se usa el mismo radio en todas las esquinas de la miniatura.           |
| `thumbnail_edge_fade`                 | boolean   | false                                                     | Indica si se aplica un fundido en los bordes de la miniatura.              |
| `icons`                               | dict      |                                                           | Iconos de los controles multimedia.                                           |
| `icons.prev_track`                    | string    | `\uf048`                                                  | Icono del botón de pista anterior.                                 |
| `icons.next_track`                    | string    | `\uf051`                                                  | Icono del botón de pista siguiente.                                     |
| `icons.play`                          | string    | `\uf04b`                                                  | Icono del botón de reproducción.                                           |
| `icons.pause`                         | string    | `\uf04c`                                                  | Icono del botón de pausa.                                          |
| `media_menu`                          | dict      | [Ver más abajo](#media-menu-options)                          | Menú multimedia emergente.                                                   |
| `media_menu_icons`                    | dict      | [Ver más abajo](#media-menu-icons)                            | Iconos del menú multimedia emergente.                                         |
| `scrolling_label`                     | dict      | [Ver más abajo](#scrolling-label-options)                             | Opciones de desplazamiento de la etiqueta del widget.                                      |
| `progress_bar`                        | dict      | [Ver más abajo](#widget-progress-bar)                                | Opciones de la barra de progreso del widget.                                     |
| `keybindings`                         | list      | `[]`                                                      | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                 |
| `callbacks`                           | dict      | [Ver más abajo](#available-callbacks) | Acciones para los eventos del ratón en el widget.                           |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
media:
  type: "yasb.media.MediaWidget"
  options:
    label: "{title}{s}{artist}"
    label_alt: "{title}"
    separator: " - "
    hide_empty: true
    callbacks:
      on_left: "toggle_label"
      on_middle: "do_nothing"
      on_right: "do_nothing"
    max_field_size:
      label: 20
      label_alt: 30
    show_thumbnail: true
    controls_only: false
    controls_left: true
    controls_hide: false
    thumbnail_alpha: 80
    thumbnail_padding: 8
    thumbnail_corner_radius: 16
    icons:
      prev_track: "\ue892"
      next_track: "\ue893"
      play: "\ue768"
      pause: "\ue769"
    media_menu:
      blur: false
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
      alignment: "right"
      direction: "down"
      offset_top: 6
      offset_left: 0
      thumbnail_corner_radius: 8
      thumbnail_size: 120
      max_title_size: 60
      max_artist_size: 20
      max_source_size: 16
      show_source: true
      show_volume_slider: true
    media_menu_icons:
      play: "\ue768"
      pause: "\ue769"
      prev_track: "\ue892"
      next_track: "\ue893"
    scrolling_label:
      enabled: false
      update_interval_ms: 33
      style: "left"  # can be "left", "right", "bounce", "bounce-ease"
      separator: " | "
      label_padding: 0
      always_scroll: false
      # Easing curve params: https://www.desmos.com/calculator/j7eamemxzi
      ease_slope: 20
      ease_pos: 0.8
      ease_min: 0.5
```
<a id="media-menu-options"></a>
## Opciones del menú multimedia
```yaml
    media_menu:
      blur: false                  # Whether to apply a blur effect to the popup background.
      round_corners: true          # Whether to round the corners of the popup.
      round_corners_type: "normal" # "normal" or "small" (Win11 only)
      border_color: "system"       # The border color of the popup. Can be a HEX, None or "system".
      alignment: "right"           # The alignment of the popup relative to the widget. Can be "left", "center", or "right".
      direction: "down"            # The direction in which the popup opens. Can be "up" or "down".
      offset_top: 6                # The vertical offset of the popup from the widget.
      offset_left: 0               # The horizontal offset of the popup from the widget.
      thumbnail_corner_radius: 8   # The corner radius for the thumbnail in the popup.
      thumbnail_size: 120          # The size of the thumbnail in the popup.
      max_title_size: 60           # The maximum size for the title in the popup.
      max_artist_size: 20          # The maximum size for the artist name in the popup.
      max_source_size: 16          # The maximum size for the source app name in the popup.
      show_source: true            # Whether to show the media source app name in the popup (resolved from OS/app metadata).
      show_volume_slider: false    # Whether to show the volume slider in the popup. Volume control per application.
```

<a id="media-menu-icons"></a>
## Iconos del menú multimedia
```yaml
    media_menu_icons:
      play: "\ue768"        # Icon for the play button in the popup.
      pause: "\ue769"       # Icon for the pause button in the popup.
      prev_track: "\ue892"  # Icon for the previous track button in the popup.
      next_track: "\ue893"  # Icon for the next track button in the popup.
      mute: "\ue994"        # Icon for the mute button in the popup.
      unmute: "\ue74f"      # Icon for the unmute button in the popup.
```

<a id="scrolling-label-options"></a>
## Opciones de desplazamiento de etiquetas
```yaml
    scrolling_label:
      enabled: false          # Whether to enable the scrolling label.
      update_interval_ms: 33  # The update interval for the scrolling label in milliseconds.
      style: "left"           # The style of the scrolling label. Can be "left", "right", "bounce", or "bounce-ease".
      always_scroll: false    # Whether to always scroll the label regardless of the text length in "left" or "right" style.
      separator: " | "        # The separator between repeating text in "left" or "right" scrolling style.
      label_padding: 1        # The padding around the label in "bounce" and "bounce-ease" style. By default it's one character on each side.
      ease_slope: 20          # The easing slope for the bounce effect. Easing curve params: https://www.desmos.com/calculator/j7eamemxzi
      ease_pos: 0.8           # The easing curve position for the bounce effect.
      ease_min: 0.5           # The minimum value for the bounce effect easing curve.
```

<a id="widget-progress-bar"></a>
## Barra de progreso del widget
```yaml
    progress_bar:
      enabled: false       # Whether to enable the progress bar on the widget.
      alignment: "bottom"  # The alignment of the progress bar inside the widget container. Can be "top", "bottom", or "center".
```

<a id="available-callbacks"></a>
## Acciones disponibles
La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "do_nothing"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_label`: Toggles el visibility of el label.
- `toggle_play_pause`: Toggles between play y pause states.
- `toggle_media_menu`: Toggles el visibility of el media menu popup.
- `open_media_source`: Opens el source that es playing el media.
- `do_nothing`: A placeholder callback that does nothing when triggered.

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** Formato de texto de la etiqueta multimedia. Puedes usar `{title}` y `{artist}` para insertar información multimedia.
- **label_alt:** Formato alternativo de la etiqueta multimedia, útil para mostrar información adicional.
- **separator:** Separador dinámico `{s}` que se elimina si queda al principio o al final de la etiqueta. Resulta útil cuando faltan algunos datos en el origen y evita que aparezca un separador sobrante.
- **class_name:** Nombre de clase CSS del widget para aplicar estilos personalizados (opcional).
- **hide_empty:** Indica si se oculta el widget cuando no hay información multimedia disponible.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **max_field_size:** Longitud máxima de los campos de la etiqueta.
  - **label:** Longitud máxima de la etiqueta principal. Si se supera, se recorta.
  - **label_alt:** Longitud máxima de la etiqueta alternativa. Si se supera, se recorta.
  - **truncate_whole_label:** Indica si se recorta toda la etiqueta o por separado `{title}` y `{artist}`. Si es `false`, solo se recorta la parte que supera el límite.
- **show_thumbnail:** Indica si se muestra la miniatura multimedia.
- **controls_only:** Indica si solo se muestran los controles multimedia.
- **controls_left:** Indica si los controles multimedia se colocan a la izquierda.
- **controls_hide:** Indica si se ocultan los botones de control multimedia..
- **thumbnail_alpha:** Nivel de transparencia de la miniatura multimedia.
- **thumbnail_padding:** Relleno alrededor de la miniatura.
- **thumbnail_corner_radius:** Radio de las esquinas de la miniatura. Usa `0` para esquinas rectas.
- **symmetric_corner_radius:** Indica si se aplica el mismo radio a las cuatro esquinas.
- **thumbnail_edge_fade:** Indica si se aplica un fundido en los bordes de la miniatura para suavizar la transición con el fondo.
- **icons:** Iconos de los controles multimedia.
  - **prev_track:** Icono del botón de pista anterior.
  - **next_track:** Icono del botón de pista siguiente.
  - **play:** Icono del botón de reproducción.
  - **pause:** Icono del botón de pausa.
- **media_menu:** Diccionario con las opciones del menú multimedia emergente.
  - **blur:** Indica si se aplica desenfoque al fondo del menú.
  - **round_corners:** Indica si se redondean las esquinas del menú.
  - **round_corners_type:** Estilo de las esquinas (`normal` o `small`; no se admite en Windows 10).
  - **border_color:** Color del borde del menú (hexadecimal, `None` o `system`).
  - **alignment:** Alineación del menú respecto al widget: `left`, `center` o `right`.
  - **direction:** Dirección de apertura del menú: `up` o `down`.
  - **offset_top:** Desplazamiento vertical del menú respecto al widget.
  - **offset_left:** Desplazamiento horizontal del menú respecto al widget.
  - **thumbnail_corner_radius:** Radio de las esquinas de la miniatura del menú.
  - **thumbnail_size:** Tamaño de la miniatura del menú.
  - **max_title_size:** Longitud máxima del título del menú.
  - **max_artist_size:** Longitud máxima del nombre del artista.
  - **max_source_size:** Longitud máxima del nombre de la aplicación de origen.
  - **show_source:** Indica si se muestra el origen multimedia en el menú. El nombre se obtiene de los metadatos de Windows o de la aplicación (por ejemplo, Spotify o Firefox).
  - **show_volume_slider:** Si se debe mostrar el volume slider in el popup. Volume control per application.
- **media_menu_icons:** Diccionario con los iconos del menú multimedia emergente. Incluye:
  - **play:** Icon para el play button in el popup.
  - **pause:** Icon para el pause button in el popup.
  - **prev_track:** Icon para el previous track button in el popup.
  - **next_track:** Icon para el next track button in el popup.
  - **mute:** Icon para el mute button in el popup.
  - **unmute:** Icon para el unmute button in el popup.
- **scrolling_label:** Diccionario con las opciones de la etiqueta desplazable:
  - **enabled:** Si se debe activar el scrolling label.
  - **update_interval_ms:** Intervalo de actualización de la etiqueta desplazable, en milisegundos. Mínimo: 4; máximo: 1000.
  - **style:** Estilo de desplazamiento: `left`, `right`, `bounce` o `bounce-ease`.
  - **separator:** Separador entre repeticiones del texto en los estilos `left` o `right`.
  - **label_padding:** Relleno alrededor de la etiqueta en los estilos `bounce` y `bounce-ease`. De forma predeterminada, se añade un carácter a cada lado.
  - **always_scroll:** Whether to always scroll el label regardless of el text length in `left` o `right` style.
  - **ease_slope:** Pendiente de la curva de aceleración del efecto de rebote. Consulta https://www.desmos.com/calculator/j7eamemxzi.
  - **ease_pos:** Posición de la curva de aceleración del efecto de rebote.
  - **ease_min:** Valor mínimo de la curva de aceleración del efecto de rebote.
- **progress_bar:** Diccionario con las opciones de la barra de progreso del widget.
  - **enabled:** Si se debe activar el progress bar en el widget.
  - **alignment:** Alineación del menú respecto al widget: `left`, `center` o `right`.

## Notas sobre las etiquetas desplazables
- La etiqueta desplazable utiliza `max_field_size` para limitar su longitud.
- La etiqueta desplazable desactiva `thumbnail_padding`. En su lugar, utiliza `.media-widget .label { margin: ... }`.

## Estilos disponibles
```css
.media-widget {}
.media-widget .widget-container {}
.media-widget .label {}
.media-widget .label.alt {}
.media-widget .btn.play {}
.media-widget .btn.prev {}
.media-widget .btn.next {}
.media-widget .btn.disabled {}
.media-widget .progress-bar { }
.media-widget .progress-bar::chunk {}

.media-menu {}
.media-menu .no-media {}
.media-menu .title {}
.media-menu .artist {}
.media-menu .source {}
.media-menu .btn.play {}
.media-menu .btn.prev {}
.media-menu .btn.next {}
.media-menu .btn.disabled {}
.media-menu .thumbnail {}
.media-menu .media-timeline-container {}
.media-menu .playback-time {}
.media-menu .playback-time.current {}
.media-menu .playback-time.total {}
.media-menu .progress-slider {}
.media-menu .progress-slider::groove {}
.media-menu .progress-slider::sub-page {}
.media-menu .progress-slider::handle {}
.media-menu .progress-slider::handle:hover {}
.media-menu .app-volume-container {}

.media-menu .app-volume-container .volume-slider {}
.media-menu .app-volume-container .volume-slider::groove {}
.media-menu .app-volume-container .volume-slider::sub-page {}
.media-menu .app-volume-container .volume-slider::handle {}
.media-menu .app-volume-container .volume-slider::handle:hover {}
.media-menu .app-volume-container .mute-button {}

```

## Ejemplo de estilos
```css
.media-widget {
    padding: 0;
    margin: 0;
}
.media-widget .label {
    color: #d2d6e2;
    padding: 0px;
    padding-right: 4px;
    font-size: 12px;
}
.media-widget .btn {
    color: #9498a8;
    padding: 0 4px;
    margin: 0;
    font-family: "Segoe Fluent Icons";
    font-weight: 400;
}
.media-widget .btn:hover {
    color: #babfd3;
}
.media-widget .btn.play {
    font-size: 16px;
}
.media-widget .btn.disabled:hover,
.media-widget .btn.disabled {
    color: #4e525c;
    font-size: 12px;
    background-color: rgba(0, 0, 0, 0);
}
.media-widget .progress-bar {
    max-height: 2px;
    background-color: transparent;
    margin-left: 5px;
    border: none;
}

.media-widget .progress-bar::chunk {
    background-color: #0078D4ee;
    border-radius: 2px;
}
```

## Ejemplo de estilos de la ventana emergente
```css
.media-menu {
    min-width: 440px;
    max-width: 440px;
    background-color: rgba(31, 39, 49, 0.5);
}
.media-menu .title,
.media-menu .artist,
.media-menu .source {
    font-size: 14px;
    font-weight: 600;
    margin-left: 10px;
    font-family: 'Segoe UI';
}
.media-menu .artist {
    font-size: 13px;
    color: #6c7086;
    margin-top: 0px;
}
.media-menu .source {
    font-size: 11px;
    color: #000;
    border-radius: 3px;
    background-color: #bac2de;
    padding: 2px 4px;
    font-weight: 600;
    font-family: 'Segoe UI';
    margin-top: 10px;
}
/* The source class name is the same as what you see in the media widget; just replace spaces with dashes and convert it to lowercase.
Example: "Windows Media" becomes "windows-media" */
.media-menu .source.aimp {
    background-color: #6f42c1;
    color: #ffffff;
}
.media-menu .source.apple-music {
    background-color: #fa2b56;
    color: #ffffff;
}
.media-menu .source.brave {
    background-color: #fb542b;
    color: #ffffff;
}
.media-menu .source.chrome {
    background-color: #4285f4;
    color: #ffffff;
}
.media-menu .source.edge {
    background-color: #0078d4;
    color: #ffffff;
}
.media-menu .source.firefox {
    background-color: #ff7139;
    color: #ffffff;
}
.media-menu .source.foobar2000 {
    background-color: #444444;
    color: #ffffff;
}
.media-menu .source.media-player {
    background-color: #0078d4;
    color: #ffffff;
}
.media-menu .source.murglar {
    background-color: #8a8a8a;
    color: #ffffff;
}
.media-menu .source.musicbee {
    background-color: #ffcc00;
    color: #000000;
}
.media-menu .source.nsmusics {
    background-color: #e64a19;
    color: #ffffff;
}
.media-menu .source.opera {
    background-color: #ff1b2d;
    color: #ffffff;
}
.media-menu .source.qobuz {
    background-color: #003a6f;
    color: #ffffff;
}
.media-menu .source.spotify {
    background-color: #1db954;
    color: #ffffff;
}
.media-menu .source.tidal {
    background-color: #000000;
    color: #ffffff;
}
.media-menu .source.winamp {
    background-color: #f1a11b;
    color: #000000;
}
.media-menu .source.youtube {
    background-color: #ff0000;
    color: #ffffff;
}
.media-menu .source.youtube-music {
    background-color: #c51f1f;
    color: #ffffff;
}
.media-menu .source.zen {
    background-color: #2ecc71;
    color: #000000;
}
.media-menu .btn {
    font-family: "Segoe Fluent Icons";
    font-size: 14px;
    font-weight: 400;
    margin: 10px 2px 0px 2px;
    min-width: 40px;
    max-width: 40px;
    min-height: 40px;
    max-height: 40px;
    border-radius: 20px;
}
.media-menu .btn.prev {
    margin-left: 10px;
}
.media-menu .btn:hover {
    color: white;
    background-color: rgba(255, 255, 255, 0.1);
}
.media-menu .btn.play {
    background-color: rgba(255, 255, 255, 0.1);
    font-size: 20px
}
.media-menu .btn.disabled:hover,
.media-menu .btn.disabled {
    color: #4e525c;
    background-color: rgba(0, 0, 0, 0);
}

.media-menu .playback-time {
    font-size: 13px;
    font-family: 'Segoe UI';
    color: #7f849c;
    margin-top: 20px;
    min-width: 100px;
}
.media-menu .progress-slider {
    height: 10px;
    margin: 5px 4px;
    border-radius: 3px;
}
.media-menu .progress-slider::groove {
    background: transparent;
    height: 2px;
    border-radius: 3px;
    background: rgba(255, 255, 255, 0.1);

}
.media-menu .progress-slider::groove:hover {
    background: transparent;
    height: 6px;
    border-radius: 3px;
    background: rgba(255, 255, 255, 0.2);
}
.media-menu .progress-slider::sub-page {
    background: white;
    border-radius: 3px;
    height: 4px;
}

.media-menu .app-volume-container {
    background-color: rgba(255, 255, 255, 0.05);
    padding: 8px 6px;
    border-radius: 16px;
    margin-left: 10px;
}
.media-menu .app-volume-container .volume-slider::groove {
    background: rgba(255, 255, 255, 0.1);
    width: 2px;
    border-radius: 3px;
}
.media-menu .app-volume-container .volume-slider::add-page {
    background: white;
    border-radius: 3px;
}
.media-menu .app-volume-container .volume-slider::groove:hover {
    background: rgba(255, 255, 255, 0.1);
    width:  6px;
    border-radius: 3px;
}
.media-menu .app-volume-container .volume-slider::sub-page {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 3px;
}
.media-menu .app-volume-container .mute-button,
.media-menu .app-volume-container .unmute-button {
    font-size: 16px;
    color: #ffffff;
    font-family: "Segoe Fluent Icons";
    margin-top: 4px;
}
.media-menu .app-volume-container .unmute-button {
    color: #a0a0a0;
}
```

> [!NOTE]
> El ejemplo de estilo anterior utiliza la fuente Segoe Fluent Icons para los botones. Puedes usar otra fuente de iconos o iconos personalizados según tus preferencias.


## Vista previa del widget
![Media YASB Widget](../assets/f1c8a395-6b4e7d21-8a5c-9f3b-4d7e2a9c5f8b.png)
