<a id="widget-launchpad"></a>
# Widget: Lanzador

Organiza accesos rápidos a aplicaciones.

## Opciones

| Opción | Tipo | Predeterminado | Descripción |
|-----------------------|----------|------------------------|-----------------------------------------------------------------------------|
| `label`               | string   | `'\udb85\udcde'`| Etiqueta o icono que aparece en la barra.                                   |
| `search_placeholder`  | string   | `"Buscar aplicaciones..."`     | Texto de ejemplo del campo de búsqueda.                                      |
| `app_icon_size`       | int      | `64`                   | Tamaño de los iconos de las aplicaciones en píxeles.                                        |
| `window`              | dict     | [Ver más abajo](#window-options) | Tamaño de la ventana emergente y opciones de pantalla completa.                                   |
| `window_style`        | dict     | [Ver más abajo](#window-style-options) | Estilo de la ventana emergente: desenfoque, esquinas, borde, etc.                          |
| `window_animation`    | dict     | `{fade_in_duration: 400, fade_out_duration: 400}`                | Ajustes de animación al mostrar u ocultar la ventana emergente.                            |
| `group_apps`          | bool     | `false`                | Agrupa las aplicaciones por categoría.                               |
| `callbacks`           | dict     | [Ver más abajo](#callbacks) | Acciones asociadas a los eventos del ratón.      |
| `keybindings`         | list     | `[]`                   | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `shortcuts`           | dict     | [Ver más abajo](#shortcuts) | Keyboard shortcuts para popup actions. |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_launchpad"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_launchpad`: abre o cierra el lanzador.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="window-options"></a>
## Opciones de ventana

La opción `window` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
window:
  fullscreen: false
  width: 800
  height: 600
  overlay_block: true
```

<a id="window-style-options"></a>
## Opciones de estilo de ventana

La opción `window_style` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
window_style:
  enable_blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "system"
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
launchpad:
  type: "yasb.launchpad.LaunchpadWidget"
  options:
    label: "<span>\udb85\udcde</span>"
    search_placeholder: "Search apps..."
    app_icon_size: 48
    window:
      fullscreen: false
      width: 1024
      height: 768
      overlay_block: true
    window_style:
      enable_blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
    window_animation:
      fade_in_duration: 120
      fade_out_duration: 100
    group_apps: false
    callbacks:
      on_left: "toggle_launchpad"
```

## Atajos

Puedes personalizar los atajos de teclado de las acciones habituales de la ventana emergente de Launchpad mediante la opción `shortcuts`. De forma predeterminada están disponibles estos atajos:

| Nombre del atajo      | Tecla predeterminada | Acción                                  |
|-----------------------|------------------|---------------------------------------------|
| `add_app`             | `Ctrl+N`         | Añade una aplicación nueva                    |
| `edit_app`            | `F2`             | Edita la aplicación seleccionada              |
| `show_context_menu`   | `Shift+F10`      | Muestra el menú contextual                    |
| `delete_app`          | `Delete`         | Elimina la aplicación seleccionada            |

Puedes cambiar estos valores en la configuración. Por ejemplo:

```yaml
launchpad:
  type: "yasb.launchpad.LaunchpadWidget"
  options:
    shortcuts:
      add_app: "Ctrl+N"
      edit_app: "F2"
      show_context_menu: "Shift+F10"
      delete_app: "Delete"
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Texto o icono de la etiqueta del widget en la barra.
- **search_placeholder:** Texto provisional del campo de búsqueda de la ventana emergente.
- **app_icon_size:** Tamaño de los iconos de las aplicaciones, en píxeles.
- **window:** Tamaño de la ventana emergente y opciones de pantalla completa.
  - ***fullscreen:*** Indica si la ventana emergente ocupa toda la pantalla.
  - ***width:*** Ancho de la ventana emergente.
  - ***height:*** Alto de la ventana emergente.
  - ***overlay_block:*** Indica si la superposición bloquea la interacción con la ventana principal.
- **window_style:** Estilo de la ventana emergente (desenfoque, esquinas redondeadas, borde, etc.).
  - ***enable_blur:*** Indica si se desenfoca el fondo de la ventana emergente.
  - ***round_corners:*** Indica si se redondean las esquinas de la ventana.
  - ***round_corners_type:*** Tipo de esquinas (`normal` o `sharp`).
  - ***border_color:*** Color del borde (`system`, un valor hexadecimal o `None`).
- **window_animation:** Opciones de animación al mostrar u ocultar la ventana emergente.
  - ***fade_in_duration:*** Duración de la animación de aparición, en milisegundos.
  - ***fade_out_duration:*** Duración de la animación de desaparición, en milisegundos.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **shortcuts**: Atajos de teclado para las acciones habituales de la ventana emergente de Launchpad.
  - **Ctrl+N**: Abre el diálogo para añadir una aplicación.
  - **F2**: Edita la aplicación enfocada o seleccionada.
  - **Delete**: Elimina la aplicación enfocada o seleccionada (con confirmación).
  - **Shift+F10**: Abre el menú contextual para ver más acciones.

<a id="widget-description"></a>
## Descripción del widget

Launchpad es un lanzador de aplicaciones que permite acceder rápidamente a tus programas, scripts, archivos y enlaces web favoritos. Muestra las aplicaciones en una cuadrícula organizada e incluye búsqueda, reordenación mediante arrastrar y soltar, agrupación y acciones de menú contextual. Las entradas y sus iconos se guardan en la carpeta de configuración, por lo que es fácil hacer copias de seguridad, migrar o editar la lista manualmente.

**Funciones principales:**
- **Cuadrícula de aplicaciones:** Muestra las aplicaciones como iconos con sus títulos.
- **Inicio rápido:** Haz clic en un icono para iniciar el ejecutable o script asociado, o abrir una URL en el navegador predeterminado.
- **Búsqueda:** Filtra las aplicaciones en tiempo real con la barra de búsqueda. Usa `group:nombre` para filtrar por grupo.
- **Agrupación:** Organiza las aplicaciones en grupos. Haz clic en un grupo para ver su contenido.
- **Arrastrar y soltar:** Añade accesos directos o ejecutables arrastrándolos a la cuadrícula. Reordena aplicaciones de la misma forma; al soltarlas en un grupo, se añaden automáticamente a él.
- **Menú contextual:** Haz clic derecho en una aplicación para editarla, eliminarla, asignarla a un grupo o cambiar el orden (A-Z, Z-A, más recientes o más antiguas). Haz clic derecho en un grupo para cambiarle el nombre.
- **Añadir y editar aplicaciones:** Añade aplicaciones o edita las existentes; puedes definir un icono, título y grupo personalizados.
- **Apariencia personalizable:** Configura el tamaño de los iconos, el desenfoque, las esquinas redondeadas, las sombras y otras opciones.
- **Navegación con teclado:** Recorre la cuadrícula e inicia aplicaciones con las flechas y `Enter`. Pulsa `Backspace` para salir de un grupo.
- **Animaciones:** Fundidos suaves al mostrar y ocultar la ventana emergente.

> **Nota:**
> Launchpad ofrece autocompletado de nombres de aplicaciones al añadirlas o editarlas. Normalmente, el icono se obtiene automáticamente de los ejecutables y accesos directos. En algunas aplicaciones (especialmente ciertas aplicaciones UWP o accesos directos poco habituales), puede que no sea posible extraerlo; en ese caso, puedes seleccionar manualmente un archivo de icono.

> [!IMPORTANT]
> Launchpad utiliza `QMenu` para el menú contextual, que admite varios estilos. Puedes personalizar su apariencia con CSS. Consulta [Estilos del menú contextual](../Styling.md#context-menu-styling) para obtener más información.
Para aplicar estilos distintos al menú contextual, puedes usar el selector `.launchpad .context-menu`.

## Ejemplo de estilos

```css
/* Widget style */
.launchpad-widget {
    padding: 0 6px 0 6px;
}
.launchpad-widget .label {}
.launchpad-widget .icon {
    font-size: 16px;
    color: #89b4fa;
}

/* Launchpad context menu style */
.launchpad .context-menu {
    background-color: #202020;
    border: none;
    border-radius: 6px;
    padding: 4px 0px;
    font-family: 'Segoe UI';
    font-size: 12px;
    color: #FFFFFF;
    font-weight: 600
}
.launchpad .context-menu::item {
    background-color: transparent;
    padding: 6px 12px;
    margin: 2px 6px;
    border-radius: 4px;
    min-width: 100px;
}
.launchpad .context-menu::item:selected {
    background-color: #3a3a3a;
    color: #FFFFFF;
}
.launchpad .context-menu::item:pressed {
    background-color: #3A3A3A;
}
.launchpad .context-menu::separator {
    height: 1px;
    background-color: #404040;
    margin: 4px 8px;
}
.launchpad .context-menu::item:disabled {
    color: #666666;
    background-color: transparent;
}

/* Launchpad App dialog style */
.launchpad .app-dialog {
    font-family: 'Segoe UI';
    background-color: #202020;
}
.launchpad .app-dialog .botons-container {
    background-color: #171717;
    margin-top: 16px;
    border-top: 1px solid #000;
    max-height: 80px;
    min-height: 80px;
    padding: 0 20px 0 20px;
}
.launchpad .app-dialog .message {
    color: #FFFFFF;
    font-family: 'Segoe UI';
    font-size: 12px;
    font-weight: 600;
    padding: 10px 0
}
.launchpad .app-dialog .title-field,
.launchpad .app-dialog .path-field,
.launchpad .app-dialog .icon-field,
.launchpad .app-dialog .group-field{
    background-color: #181818;
    border: 1px solid #303030;
    border-radius: 4px;
    padding: 0 6px;
    font-family: 'Segoe UI';
    font-size: 12px;
    font-weight: 600;
    color: #FFFFFF;
    margin: 10px 0px 5px 0;
    min-height: 30px;
}
.launchpad .app-dialog .title-field:focus,
.launchpad .app-dialog .path-field:focus,
.launchpad .app-dialog .icon-field:focus {
    border-bottom-color: #4cc2ff;
}
.launchpad .app-dialog .boton {
    background-color: #2d2d2d;
    border: none;
    border-radius: 4px;
    font-family: 'Segoe UI';
    font-size: 12px;
    font-weight: 600;
    color: #FFFFFF;
    min-width: 80px;
    padding: 0 6px;
    margin: 10px 0 5px 6px;
    min-height: 28px;
    outline: none;
}
.launchpad .app-dialog .botons-container .boton {
    margin: 10px 0 5px 0px;
    font-size: 13px;
}
.launchpad .app-dialog .boton:focus {
    border: 2px solid #adadad;
}
.launchpad .app-dialog .boton:focus,
.launchpad .app-dialog .boton:hover {
    background-color: #4A4A4A;
}
.launchpad .app-dialog .boton:pressed {
    background-color: #3A3A3A;
}
.launchpad .app-dialog .boton.add,
.launchpad .app-dialog .boton.save {
    background-color: #0078D4;
}
.launchpad .app-dialog .boton.add:focus,
.launchpad .app-dialog .boton.save:focus,
.launchpad .app-dialog .boton.add:hover,
.launchpad .app-dialog .boton.save:hover {
    background-color: #0066B2;
}
.launchpad .app-dialog .boton.add:pressed,
.launchpad .app-dialog .boton.save:pressed {
    background-color: #00509E;
}
.launchpad .app-dialog .boton.delete {
    background-color: #bd2d14;
}
.launchpad .app-dialog .boton.delete:focus,
.launchpad .app-dialog .boton.delete:hover {
    background-color: #b30f00;
}
.launchpad .app-dialog .boton.delete:pressed {
    background-color: #a00b00;
}
.launchpad .app-dialog .warning-message {
    background-color: #2b0b0e;
    border: 1px solid #5a303c;
    border-radius: 4px;
    color: #cc9b9f;
    font-family: 'Segoe UI';
    font-size: 12px;
    font-weight: 600;
    padding: 8px 12px;
    margin: 4px 0px;
}
/* Launchpad popup style */
.launchpad .drop-overlay {
    background-color: rgba(24, 25, 27, 0.8);
    border:4px dashed #3c80ff;
}
.launchpad .drop-overlay .text {
    color: #ffffff;
    font-family: 'Segoe UI';
    font-size: 64px;
    font-weight: 600;
    text-transform: uppercase;
}
.launchpad .launchpad-container {
    background-color: rgba(24, 25, 27, 0.8);
}
.launchpad .search-container {
    border-bottom: 1px solid rgba(255, 255, 255, 0.15);
    background-color:rgba(0, 0, 0, 0.3);
    min-height: 80px;
    margin: 0;
    padding: 0
}
.launchpad .search-input {
    max-width: 400px;
    padding: 8px 12px;
    font-size: 14px;
    min-height: 24px;
    max-height: 24px;
    font-family: 'Segoe UI';
    border-radius: 20px;
    border: 2px solid rgb(53, 54, 56);
    background-color: rgba(0, 0, 0, 0.507);
    color: #a6adc8;
}
.launchpad .search-input:focus  {
    border: 2px solid rgb(22, 114, 190);
    background-color: rgba(255, 255, 255, 0.05);
}
.launchpad .launchpad-scroll-area {
    background-color: transparent;
    border: none;
}
.launchpad .app-icon {
    background-color: rgba(102, 10, 10, 0);
    border-radius: 12px;
    border: 2px solid rgba(112, 76, 32, 0);
    padding-top: 10px;
    margin: 24px 6px 6px 6px;
    max-width: 110px;
    min-width: 110px;
    min-height: 110px;
    max-height: 110px;
}
.launchpad .app-icon:focus {
    border: 2px solid #89b4fa;
    background-color: rgba(255, 255, 255, 0.06);
}
.launchpad .app-icon:hover {
    border: 2px solid #89b4fa;
    background-color: rgba(255, 255, 255, 0.13);
}
.launchpad .app-icon .title {
    color: #a6adc8;
    font-family: 'Segoe UI';
    font-size: 14px;
    margin-top: 2px;
    font-weight: 600
}
/* App icon .launchpad .app-icon or URL icon .launchpad .app-icon.url */
.launchpad .app-icon.url .title{
    color: #52f1d2;
}
.launchpad .app-icon .icon {
    padding: 0;
    margin: 0
}

/* Group icon styling */
.launchpad .group-icon {
    background-color: rgba(102, 10, 10, 0);
    border-radius: 12px;
    border: 2px solid rgba(112, 76, 32, 0);
    padding-top: 10px;
    margin: 24px 6px 6px 6px;
    max-width: 110px;
    min-width: 110px;
    min-height: 110px;
    max-height: 110px;
}
.launchpad .group-icon:focus {
    border: 2px solid #89b4fa;
    background-color: rgba(255, 255, 255, 0.06);
}
.launchpad .group-icon:hover {
    border: 2px solid #89b4fa;
    background-color: rgba(255, 255, 255, 0.13);
}
.launchpad .group-icon .group-icon-container {
    background-color: rgb(39, 40, 43);
    border: 1px solid rgb(47, 49, 53);
    border-radius: 8px;
}
.launchpad .group-icon .title {
    color: #a6adc8;
    font-family: 'Segoe UI';
    font-size: 14px;
    margin-top: 2px;
    font-weight: 600;
}

/* Per-group styling
   Each group gets a class based on its group name:
   - Lowercase conversion
   - Spaces replaced with hyphens
   Examples:
   - "Browsers" group -> .browsers
   - "My Apps" group -> .my-apps
   - "Work Tools" group -> .work-tools
*/
.launchpad .group-icon .group-icon-container.browser {
    background-color: rgb(33, 47, 71);
    border-color: rgb(34, 57, 94);
}

/* Back button when inside a group */
.launchpad .group-back-button {
    background-color: transparent;
    border: none;
    color: rgba(255, 255, 255, 0.8);
    font-size: 18px;
    font-family: "Segoe UI";
    font-weight: 400;
    text-align: left;
    padding: 0 32px;
}
.launchpad .group-back-button:hover {
    color: #ffffff;
}
```

## Vista previa del widget

![Launchpad YASB Widget](../assets/cf6e095b-804e2221-a7a8-a36b-44bde9433392.png)
