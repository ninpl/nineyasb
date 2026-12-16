# Opciones del widget: Multimedia Lite

Reproductor multimedia compacto.

| Opción | Tipo | Predeterminado | Descripción |
| --- | --- | --- | --- |
| `class_name` | string | `""` | Clase CSS adicional del widget. |
| `show_thumbnail` | boolean | `true` | Muestra la portada del álbum en la barra. |
| `show_title` | boolean | `true` | Muestra el título de la pista en la barra. Si no está disponible, se usa `Unknown Title`. |
| `show_artist` | boolean | `true` | Muestra el artista debajo del título cuando SMTC lo proporciona; si no, lo oculta y centra verticalmente el título. Si `scrolling_label` está activado, el artista aparece junto al título en una línea desplazable. |
| `scrolling_label` | boolean | `false` | Desplaza el texto de la barra en una línea (clase CSS `label`). Si se muestran el título y el artista, usa el formato `Título - Artista`. El estilo de desplazamiento del widget es fijo. |
| `image_size` | integer | `28` | Tamaño en píxeles de la miniatura en la barra. |
| `thumbnail_corner_radius` | integer | `6` | Radio de las esquinas de la miniatura de la barra. |
| `max_label_size` | integer | `20` | Cantidad máxima de caracteres del título y el artista en la barra. |
| `tooltip` | boolean | `true` | Muestra ayudas emergentes en la barra (título y artista) y en los controles de la ventana emergente. |
| `media_menu` | dict | [Ver más abajo](#media-menu-options) | Opciones del menú emergente. |
| `callbacks` | dict | [Ver más abajo](#available-callbacks) | Acciones asociadas a los eventos del ratón. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
media_lite:
  type: "yasb.media_lite.MediaWidget"
  options:
    show_thumbnail: true
    show_title: true
    show_artist: true
    scrolling_label: false
    image_size: 28
    thumbnail_corner_radius: 6
    max_label_size: 20
    tooltip: true
    callbacks:
      on_left: "toggle_media_menu"
      on_middle: "do_nothing"
      on_right: "do_nothing"
    media_menu:
      blur: true
      artwork_background: true
      artwork_blur_radius: 24
      artwork_dim: 0.55
      round_corners: true
      round_corners_type: "normal"
      border_color: "System"
      alignment: "center"
      direction: "down"
      offset_top: 6
      offset_left: 0
      image_size: 160
      thumbnail_corner_radius: 12
      icons:
        play: "\ue768"
        pause: "\ue769"
        prev_track: "\ue892"
        next_track: "\ue893"
        shuffle: "\ue8b1"
        repeat: "\ue8ee"
        repeat_one: "\ue8ed"
        volume: "\ue767"
        mute: "\ue994"
```

<a id="media-menu-options"></a>
## Opciones del menú multimedia

```yaml
media_menu:
  blur: true                    # Acrylic blur on the popup shell
  artwork_background: true      # Blurred album art behind popup content
  artwork_blur_radius: 24       # Gaussian blur radius for artwork background
  artwork_dim: 0.55             # 0 = opaque art, 1 = fully transparent (menu bg shows)
  round_corners: true
  round_corners_type: "normal"  # "normal" or "small" (Win11 only)
  border_color: "System"        # HEX, None, or "System"
  alignment: "right"            # "left", "center", or "right"
  direction: "down"             # "up" or "down"
  offset_top: 6
  offset_left: 0
  image_size: 160               # Popup hero artwork size
  thumbnail_corner_radius: 12
  icons:
    play: "\ue768"
    pause: "\ue769"
    prev_track: "\ue892"
    next_track: "\ue893"
    shuffle: "\ue8b1"           # Toggle shuffle (greyed when unsupported)
    repeat: "\ue8ee"            # Cycle off -> all -> one; tooltip shows state
    repeat_one: "\ue8ed"        # Shown when repeat one is active
    volume: "\ue767"            # Unmuted; hover = slider, click = mute
    mute: "\ue994"              # Muted; click = unmute
```

En la **barra**, si falta el artista se oculta y el título queda centrado verticalmente junto a la miniatura; si falta el título, se muestra `Unknown Title`. En la **ventana emergente**, los valores ausentes se sustituyen por `Unknown Title` o `Unknown Artist` para mantener estable la disposición. Las etiquetas ocupan una sola línea, están centradas y se recortan automáticamente (no hay opciones para limitar su longitud).

> [!NOTE]
> La línea de tiempo y la búsqueda solo funcionan si el reproductor proporciona la posición y la duración mediante la API multimedia de Windows. Muchos navegadores y algunas aplicaciones no lo hacen o envían valores incorrectos; por eso, el control de búsqueda puede permanecer desactivado, saltar o no moverse. YASB muestra los datos que proporciona el sistema. Si la aplicación de origen no ofrece una línea de tiempo utilizable, el widget no puede mostrarla.

La fuente muestra el **icono de la aplicación a 16 px** (la ayuda emergente indica su nombre). El icono de volumen **siempre permanece en la disposición**. Si no hay una sesión de audio vinculada a una aplicación, recibe la clase `unavailable` (puedes atenuarla con CSS). Si hay una sesión: **pasar el cursor** muestra el control vertical, **hacer clic** silencia o activa el sonido y **usar la rueda** ajusta el volumen.

<a id="available-callbacks"></a>
## Acciones disponibles
La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_media_menu"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

| Callback | Descripción |
| --- | --- |
| `toggle_media_menu` | Open / close el media popup. |
| `toggle_play_pause` | Play o pause el current session. |
| `open_media_source` | Activate el source app. |
| `do_nothing` | No-op. |

<a id="css-classes"></a>
## Clases CSS

```css
.media-lite-widget {}
.media-lite-widget .widget-container {}  /* holds the thumbnail and the text container */
.media-lite-widget .thumbnail {}         /* album art in the bar (show_thumbnail) */
.media-lite-widget .text {}              /* text container: holds .label, or .title and .artist */
.media-lite-widget .label {}             /* one line "title - artist" (scrolling_label: true) */
.media-lite-widget .title {}             /* track title (scrolling_label: false) */
.media-lite-widget .artist {}            /* artist below the title (scrolling_label: false) */

.media-lite-menu {}
.media-lite-menu .header {}
.media-lite-menu .thumbnail {}
.media-lite-menu .controls {}
.media-lite-menu .title {}
.media-lite-menu .artist {}
.media-lite-menu .source {}
.media-lite-menu .volume-hover {}
.media-lite-menu .volume-button {}
.media-lite-menu .volume-button.muted {}
.media-lite-menu .volume-button.unavailable {}
.media-lite-menu .volume-slider-popup {}
.media-lite-menu .volume-slider {}
.media-lite-menu .volume-slider::groove {}
.media-lite-menu .volume-slider::sub-page {}
.media-lite-menu .volume-slider::add-page {}
.media-lite-menu .btn {}
.media-lite-menu .btn.play {}
.media-lite-menu .btn.prev {}
.media-lite-menu .btn.next {}
.media-lite-menu .btn.shuffle {}
.media-lite-menu .btn.repeat {}
.media-lite-menu .btn.active {}   /* shuffle and repeat e.g .btn.repeat.active */
.media-lite-menu .btn.disabled {}
.media-lite-menu .media-timeline-container {}
.media-lite-menu .playback-time {}
.media-lite-menu .playback-time.current {}
.media-lite-menu .playback-time.total {}
.media-lite-menu .progress-slider {}
.media-lite-menu .progress-slider::groove {}
.media-lite-menu .progress-slider::sub-page {}
```

## Ejemplo de CSS
```css
/* Bar */
.media-lite-widget {
    padding: 0;
    margin: 0;
}
.media-lite-widget .text {
    padding: 0;
}
.media-lite-widget .label {
    font-size: 12px;
    font-family: "Segoe UI";
    padding: 0 2px;
}
.media-lite-widget .title {
    font-size: 12px;
    font-weight: 600;
    font-family: "Segoe UI";
    padding: 0 2px;
}
.media-lite-widget .artist {
    font-size: 11px;
    color: #7f849c;
    font-family: "Segoe UI";
    padding: 0 2px;
}

/* Popup */
.media-lite-menu {
    min-width: 280px;
    max-width: 280px;
    background-color: rgba(32, 32, 32, 0.6);
}
.media-lite-menu .header {
    padding: 16px 16px 0 16px;
}
.media-lite-menu .thumbnail {
    cursor: pointer;
}
.media-lite-menu .controls {
    padding: 32px 16px 32px 16px;
}
.media-lite-menu .title {
    font-size: 15px;
    font-weight: 600;
    font-family: "Segoe UI";
}
.media-lite-menu .artist {
    font-size: 12px;
    font-weight: 600;
    color: #a6adc8;
    font-family: "Segoe UI";
    margin-top: 4px;
    margin-bottom: 16px;
}
.media-lite-menu .source {
    min-width: 16px;
    min-height: 16px;
    padding: 0;
    background-color: transparent;
    cursor: pointer;
}
.media-lite-menu .volume-button {
    font-family: "Segoe Fluent Icons";
    font-size: 16px;
    min-width: 24px;
    min-height: 24px;
    color: #cdd6f4;
}
.media-lite-menu .volume-button.muted {
    color: #a0a0a0;
}
.media-lite-menu .volume-button.unavailable {
    color: #4e525c;
}
.media-lite-menu .volume-slider-popup {
    background-color: rgb(32, 32, 32);
    border: 1px solid rgb(54, 54, 54);
    border-radius: 10px;
    padding: 12px 8px;
}
.media-lite-menu .volume-slider {
    min-height: 120px;
    max-height: 120px;
}
.media-lite-menu .volume-slider::groove {
    background: rgba(255, 255, 255, 0.1);
    width: 3px;
    border-radius: 2px;
}
.media-lite-menu .volume-slider::sub-page {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 2px;
}
.media-lite-menu .volume-slider::add-page {
    background: white;
    border-radius: 2px;
}
.media-lite-menu .btn {
    font-family: "Segoe Fluent Icons";
    font-size: 14px;
    font-weight: 400;
    margin: 4px 2px;
    min-width: 40px;
    max-width: 40px;
    min-height: 40px;
    max-height: 40px;
    border-radius: 20px;
    transition: background-color 0.08s, opacity 0.08s;
    opacity: 1;
    cursor: pointer;
}
.media-lite-menu .btn:clicked,
.media-lite-menu .btn:pressed {
    opacity: 0.5;
}
.media-lite-menu .btn:hover {
    color: white;
    background-color: rgba(255, 255, 255, 0.1);
}
.media-lite-menu .btn.play {
    background-color: rgba(255, 255, 255, 0.1);
    font-size: 20px;
}
.media-lite-menu .btn.play {
    background-color:  #ffffff;
    color: #000;
}
.media-lite-menu .btn.shuffle.active,
.media-lite-menu .btn.repeat.active{
    color: #05ec4a;
}
.media-lite-menu .btn.disabled:hover,
.media-lite-menu .btn.disabled {
    color: #999;
    background-color: rgba(0, 0, 0, 0);
    opacity: 1;
    cursor:default;
}
.media-lite-menu .playback-time {
    font-size: 11px;
    font-family: "Segoe UI";
    color: #7f849c;
}
.media-lite-menu .progress-slider {
    height: 10px;
    margin: 2px 0;
    border-radius: 3px;
}
.media-lite-menu .progress-slider::groove {
    background: rgba(255, 255, 255, 0.1);
    height: 2px;
    border-radius: 3px;
}
.media-lite-menu .progress-slider::groove:hover {
    height: 6px;
    background: rgba(255, 255, 255, 0.2);
}
.media-lite-menu .progress-slider::sub-page {
    background: white;
    border-radius: 3px;
}
```

## Vista previa del widget
![Media Lite YASB Widget](../assets/c69d10a8-5a41-4b0a-8ea1-797c8c0b70c1.png)
