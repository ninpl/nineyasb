# Opciones del widget: Wallpapers

Administra los fondos de pantalla.

| Opción | Tipo | Predeterminado | Descripción |
|----------------------|----------|----------------|-----------------------------------------------------------------------------|
| `label`           | string   | `"{icon}"`     | Plantilla de texto de la etiqueta del widget de fondos de pantalla. |
| `tooltip`  | boolean  | `true`        | Si se debe mostrar el tooltip al pasar el cursor. |
| `update_interval`  | integer  | 60        | Intervalo en segundos para actualizar el fondo (de 60 a 86 400). |
| `change_automatically` | boolean | `false`       | Indica si el fondo se cambia automáticamente. |
| `image_path`      | string/list   | Required    | Ruta o rutas de las carpetas con imágenes para los fondos. Acepta una cadena o una lista. Este campo es obligatorio. |
| `engine`          | object   | `{}`        | Opciones del motor de transición de fondos. |
| `gallery`         | object   | `{}`        | Opciones de la galería de fondos. |
| `run_after`       | list     | `[]`        | Lista de comandos que se ejecutan después de cambiar el fondo. |
| `keybindings`     | list     | `[]`        | Atajos de teclado que abren la galería sin hacer clic en el widget. |
| `callbacks`         | dict   | [Ver más abajo](#callbacks) | Acciones que se ejecutan al hacer clic en el widget.                 |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_gallery"
  on_middle: "do_nothing"
  on_right: "change_wallpaper"
```

Acciones disponibles:

- `toggle_gallery` - Open o close el wallpaper gallery.
- `change_wallpaper` - Change el wallpaper to another image de `image_path`.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="minimal-configuration"></a>
## Configuración mínima
```yaml
wallpapers:
  type: "yasb.wallpapers.WallpapersWidget"
  options:
    label: "<span>\ue7aa</span>"
    # Example path to folder with images. Can be a single string or a list of strings.
    image_path: "C:\\Users\\{Username}\\Images"
    gallery:
      image_width: 220
      image_corner_radius: 8
```

<a id="advanced-configuration"></a>
## Configuración avanzada
```yaml
wallpapers:
  type: "yasb.wallpapers.WallpapersWidget"
  options:
    label: "<span>\ue7aa</span>"
    # Example path to folder with images. Can be a single string or a list of strings.
    # image_path: "C:\\Users\\{Username}\\Images"
    image_path:
      - "C:\\Users\\{Username}\\Images"
      - "D:\\Wallpapers\\Nature"
    change_automatically: false # Automatically change wallpaper
    update_interval: 60 # If change_automatically is true, update interval in seconds
    engine:
      enabled: true
      animation: "circle" # circle/slide_top/diamond/split
    gallery:
      type: "default" # default/magnified/strip/slide - see "Gallery types" below
      image_width: 220
      orientation: "portrait" # landscape/portrait
      image_corner_radius: 12
      accent_color: "auto" # the Windows accent, or a hex such as "#89b4fa", currently used for images border
    keybindings:
      - keys: "ctrl+alt+w"
        action: "toggle_gallery"
        screen: "cursor" # active/cursor/primary
    # Note: do not use run_after: command if you don't know what it does
    run_after: # List of commands to run after wallpaper is changed
      - "wal -s -t -e -q -n -i {image}" # {image} is auto replaced with the new wallpaper path
    callbacks:
      on_left: "toggle_gallery"
      on_middle: "do_nothing"
      on_right: "change_wallpaper"
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** Plantilla de texto de la etiqueta del widget de fondos de pantalla.
- **update_interval:** Intervalo en segundos para actualizar el fondo (de 60 a 86 400).
- **tooltip:** Si se debe mostrar el tooltip al pasar el cursor.
- **change_automatically:** Indica si el fondo se cambia automáticamente.
- **image_path:** Ruta o rutas de las carpetas con imágenes para los fondos. Acepta una cadena o una lista. Este campo es obligatorio.
- **engine:** Opciones del motor de transición de fondos de YASB. Es experimental y puede cambiar.
  - **enabled:** Indica si se activan las animaciones del motor de transición al cambiar de fondo.
  - **animation:** Estilo de transición entre fondos: `circle`, `slide_top`, `diamond` o `split`. Predeterminado: `circle`.
- **gallery:** Opciones de la galería de fondos.
  - **type:** Forma de mostrar los fondos (`default`, `magnified`, `strip` o `slide`). Predeterminado: `default`. Consulta [Tipos de galería](#gallery-types).
  - **image_width:** Ancho de cada miniatura en píxeles (32–640). Predeterminado: `100`.
  - **orientation:** Orientación de las miniaturas: `landscape` (predeterminada) o `portrait`.
  - **image_corner_radius:** Radio de las esquinas de las miniaturas (0–50). Predeterminado: `0`. No es lo mismo que la propiedad CSS `border-radius`.
  - **accent_color:** Color del borde de selección. `auto` (predeterminado) usa el color de énfasis de Windows; también se puede indicar un color hexadecimal como `#89b4fa`. No se aplica a `slide`.
- **run_after:** Lista de comandos que se ejecutan después de cambiar el fondo. `{image}` se sustituye por la ruta del fondo nuevo.
- **keybindings:** Atajos que abren la galería. Cada entrada incluye `keys`, `action` (`toggle_gallery`) y `screen`, que puede ser `active` (predeterminado), `cursor` o `primary`.
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).


## Motor de transición

El motor dibuja la animación en la ventana que Windows utiliza para pintar el fondo del escritorio. Esa ventana solo existe cuando las animaciones de Windows están activadas.

Si desactivas **Configuración > Accesibilidad > Efectos visuales > Efectos de animación**, Windows deja de crear esa ventana. El motor no tiene dónde dibujar, por lo que omite la animación y cambia el fondo de inmediato. El mismo ajuste también elimina el breve fundido que Windows aplica al cambiar el fondo; ambos efectos dependen de la misma opción.

<a id="known-issues"></a>
### Problemas conocidos

**Parpadeo con imágenes grandes.**

El problema puede aparecer con imágenes de 4K o superiores, aunque no en todos los cambios. Las imágenes más pequeñas se aplican lo bastante rápido como para que la ventana del motor siga cubriendo la pantalla. Por ahora no hay una solución; así aplica Windows los fondos. Desactivar `engine.enabled` o los efectos de animación de Windows evita el parpadeo.

**La animación no funciona** si desactivas **Configuración > Accesibilidad > Efectos visuales > Efectos de animación**.

## Tipos de galería

La galería se abre en una sola fila en el centro de la pantalla; el escritorio permanece visible alrededor. Configura `gallery.type`:

| Tipo | Aspecto |
|------|------------|
| `default` | Miniaturas de tamaño fijo, con un borde alrededor de la seleccionada. |
| `magnified` | Fila compacta. La miniatura seleccionada aumenta de tamaño y desplaza a las contiguas. |
| `strip` | Miniaturas contiguas con bordes inclinados. La seleccionada permanece iluminada y las demás se oscurecen. |
| `slide` | Miniaturas verticales que se reducen y desvanecen hacia los extremos. |

```yaml
wallpapers:
  type: "yasb.wallpapers.WallpapersWidget"
  options:
    image_path: "C:\\Users\\amnw\\Pictures\\Wallpapers"
    gallery:
      type: "strip"
      image_width: 220
      orientation: "portrait"
      image_corner_radius: 8
      accent_color: "auto"
```

### Controls

| Input | Action |
|-------|--------|
| Left / Right | Move el selection |
| Page Up / Page Down | Select el last thumbnail visible en el left / right |
| Home / End | First / last wallpaper |
| Enter | Set el selected wallpaper |
| Escape | Close |
| Mouse wheel | Move el selection |
| Double click | Set el wallpaper under el cursor |
| Right click | Menu to set el wallpaper en one screen o all screens |

Single clicking does nothing, so double click y right click always act en el wallpaper you pointed at.

La fila se desplaza en lugar de avanzar por páginas: `Page Up` y `Page Down` no sustituyen todo lo que aparece en pantalla, sino que llevan la selección a la miniatura del extremo opuesto. En una pantalla de 1920 px y con `image_width: 220`, se recorren unas seis miniaturas; en pantallas más anchas o con miniaturas más pequeñas, serán más.

Al hacer clic fuera de la galería, esta se cierra.

La galería se abre en el fondo configurado para la pantalla en la que aparece. Si cada pantalla tiene un fondo distinto, cada galería comienza en el suyo. Los fondos se ordenan por nombre, igual que en el Explorador de archivos.

Las miniaturas se guardan en caché en `%LOCALAPPDATA%\YASB\wallpaper_thumbnails`, por lo que al reabrir la galería no hay que volver a decodificar todas las imágenes. La caché se limita a 100 MB y elimina las miniaturas de más de 30 días. Puedes borrar la carpeta cuando quieras.


## Ejemplo de estilos
```css
.wallpapers-widget {
    padding: 0 6px 0 6px;
}
.wallpapers-widget .widget-container {}
.wallpapers-widget .widget-container .label {}
.wallpapers-widget .widget-container .icon {
    font-size: 16px;
    font-weight: 400;
    font-family: "Segoe Fluent Icons"
}
```

La galería no se personaliza con CSS. En su lugar, usa `image_width`, `image_corner_radius` y `accent_color`.

Si tu hoja de estilos contiene `.wallpapers-gallery-window`, `.wallpapers-gallery-image` o `.wallpapers-gallery-buttons`, esas clases ya no tienen efecto y puedes eliminarlas.

<a id="using-pywal-with-wallpapers"></a>
## Uso de Pywal con Wallpapers
Puedes usar [pywal](https://github.com/eylles/pywal16) para cambiar los colores de `YASB` a partir de tu fondo de pantalla. También puedes cambiar el fondo directamente con pywal.

<a id="installation"></a>
### Instalación
1. Instala [ImageMagick](https://imagemagick.org/) desde su sitio web o con winget si quieres usar el backend `wal` predeterminado:
```powershell
winget install ImageMagick.ImageMagick
```
2. Instala [pywal](https://github.com/eylles/pywal16) mediante pip
```powershell
pip install pywal16
```
Después de instalarlo, Pywal estará listo para usarse.

<a id="usage"></a>
### Uso
Ejecuta `wal` e indica una carpeta (`wal -i "path/to/dir"`) o una imagen (`wal -i "/path/to/img.jpg"`). `wal` cambiará el fondo de pantalla por ti.

- Para obtener más información, consulta la [guía de inicio de pywal](https://github.com/eylles/pywal16/wiki/Getting-Started).

wal guarda los esquemas de color en `C:\Users\YOURUSERNAME\.cache\wal\` y las plantillas en `C:\Users\YOURUSERNAME\.config\wal\templates\`.

- Consulta la [documentación oficial para crear archivos de plantilla](https://github.com/eylles/pywal16/wiki/User-Template-Files).

### Uso de los colores en YASB
wal genera `colors.css` en `C:\Users\YOURUSERNAME\.cache\wal\`. Impórtalo al principio de `styles.css` y usa los colores como variables CSS:

```css
@import "../../.cache/wal/colors.css";

.yasb-bar {
    background-color: var(--background);
}
* {
    color: var(--foreground);
}
.widget {
    background-color: var(--color1);
}
```

La ruta es relativa a la carpeta que contiene `styles.css` (de forma predeterminada, `C:\Users\YOURUSERNAME\.config\yasb\`), por lo que `../../.cache/wal/colors.css` apunta a `.cache\wal\colors.css` dentro de tu carpeta de usuario. También puedes usar una ruta absoluta.

El archivo `colors.css` predeterminado de wal define `--background`, `--foreground`, `--cursor` y las variables desde `--color0` hasta `--color15`. Abre el archivo generado para consultar los nombres exactos; pueden variar si usas una plantilla propia.

Cuando `watch_stylesheet` está activado (de forma predeterminada), YASB también supervisa los archivos importados. Al generar wal un nuevo `colors.css`, la barra recarga automáticamente sus estilos y no hace falta reiniciar.

### Backends disponibles

`pywal` admite varios backends de color:

- [colorz](https://github.com/metakirby5/colorz)

`pip install colorz`
- [colorthief](https://github.com/fengsp/color-thief-py)

`pip install colorthief`
- [haishoku](https://github.com/LanceGin/haishoku)

`pip install haishoku`
- [schemer2](https://github.com/thefryscorer/schemer2) (requires [Go](https://golang.org/doc/install))

`go install github.com/thefryscorer/schemer2@latest`

Después, puedes usar el argumento `--backend [backend]` para elegir uno en concreto.
