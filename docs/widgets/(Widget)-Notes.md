# Configuración del widget: Notes

Crea y administra notas.

| Opción | Tipo | Predeterminado                                                                   | Descripción |
| --------------------- | -------- | -----------------------------------------                                       | --------------------------------------------------------------------------------------------------------------------------                      |
| `label`               | String   | `<span>\udb82\udd0c</span> {count}`                                             | Plantilla de la etiqueta principal. Admite `{count}`, que se sustituye por la cantidad de notas.                                          |
| `label_alt`           | String   | `{count} notes`                                                                 | Formato alternativo que se muestra al cambiar el modo del widget.                                                                                      |
| `class_name`          | String   | `""`                                                                            | Clase CSS adicional del widget.                                                                                                       |
| `data_path`           | String   | `""`                                                                            | Ruta personalizada al archivo JSON donde se guardan las notas. Déjala vacía para usar la ruta predeterminada (`~/.config/yasb/notes.json`). Admite `~` para indicar la carpeta personal. |
| `start_floating`      | Boolean  | `false`                                                                         | Indica si el menú se abre en modo flotante.                                                                                                 |
| `paste_plain_text`    | Boolean  | `false`                                                                         | Si es `true`, el widget pega texto sin formato del portapapeles de manera predeterminada; usa `Mayús+Ctrl+V` para pegar texto enriquecido.                               |
| `enter_to_add_note`   | Boolean  | `true`                                                                          | Si es `true`, al pulsar Intro en el campo de entrada se añade una nota y con `Mayús+Intro` se inserta una línea nueva.                                             |
| `menu`                | Dict     | [Ver más abajo](#menu-options) | Ajustes del menú emergente. Consulta los detalles más abajo.                                                                                                         |
| `icons`               | Dict     | [Ver más abajo](#icons-options) | Iconos que usa el widget. Consulta los detalles más abajo.                                                                                                |
| `keybindings`         | List     | `[]`                                                                            | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                                                                                             |
| `callbacks`           | Dict     | [Ver más abajo](#callbacks) | Asigna acciones del ratón a funciones del widget (por ejemplo, mostrar el menú o cambiar la etiqueta).                                                                      |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_menu"
  on_middle: "do_nothing"
  on_right: "toggle_label"
```

Acciones disponibles:

- `toggle_label`: alterna entre `label` y `label_alt`.
- `toggle_menu`: abre o cierra el menú emergente.
- `update_label`: actualiza la etiqueta ahora.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="menu-options"></a>
## Opciones del menú

| Opción | Tipo | Predeterminado   | Descripción |
| --------------------- | ---------- | --------------- | ---------------------------------------------------------------------------------------------- |
| `blur`                | Boolean    | `true`          | Activa el efecto de desenfoque en el menú emergente.                                                       |
| `round_corners`       | Boolean    | `true`          | Si es `true`, el menú tiene las esquinas redondeadas.                                                       |
| `round_corners_type`  | String     | `"normal"`      | Determines el corner style; allowed values son `normal` y `small`.                          |
| `border_color`        | String     | `"System"`      | Sets el border color para el menu.                                                            |
| `alignment`           | String     | `"right"`       | Horizontal alignment of el menu relative to el widget (e.g., left, right, center).           |
| `direction`           | String     | `"down"`        | Direction in which el menu opens.                                                             |
| `offset_top`          | Integer    | `6`             | Vertical offset para fine positioning of el menu.                                              |
| `offset_left`         | Integer    | `0`             | Horizontal offset para fine positioning.                                                        |
| `show_date_time`      | Boolean    | `true`          | Indicates whether to display el note’s timestamp.                                             |

<a id="icons-options"></a>
## Opciones de iconos

| Opción | Tipo | Predeterminado    | Descripción |
| --------------------- | ---------- | ---------------  | ---------------------------------------------------------------------------------------------- |
| `note`                | String     | `"\ue70b"`      | Icon representing a note.                                                                      |
| `delete`              | String     | `"\ue74d"`      | Icon used para el delete action.                                                               |
| `copy`                | String     | `"\ue8c8"`      | Icon para copying text.                                                                         |
| `float_on`            | String     | `"\ue922"`      | Icon shown when floating can be enabled.                                                       |
| `float_off`           | String     | `"\ue923"`      | Icon shown when floating can be disabled.                                                      |
| `close`               | String     | `"\ue8bb"`      | Icon para el close button in el header.                                                       |

> [!IMPORTANT]
> Este widget guarda las notas en formato JSON en `.config/yasb/notes.json`. Puedes hacer una copia de seguridad de este archivo para conservarlas y restaurarlas más adelante.

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
notes:
  type: "yasb.notes.NotesWidget"
  options:
    label: "<span>\ue70b</span> {count}"
    label_alt: "{count} notes"
    # data_path: "~/Documents/my-notes.json"  # Optional: custom JSON file path
    menu:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "System"
      alignment: "right"
      direction: "down"
      offset_top: 6
      offset_left: 0
      show_date_time: true
    icons:
      note: "\ue70b"
      delete: "\ue74d"
      copy: "\ue8c8"
      float_on: "\ue922"
      float_off: "\ue923"
      close: "\ue8bb"
    callbacks:
      on_left: "toggle_menu"
      on_middle: "do_nothing"
      on_right: "toggle_label"
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label**: Plantilla de la etiqueta principal. Puede incluir `{count}`, que se sustituye dinámicamente por el número de notas.
- **label_alt**: Formato alternativo que se usa al cambiar de modo.
- **class_name**: Clase CSS adicional para aplicar estilos personalizados al widget.
- **data_path**: Ruta personalizada opcional del archivo JSON donde se guardan las notas. Si está vacía o no se indica, se usa la ubicación predeterminada (`~/.config/yasb/notes.json`). Admite `~` para indicar la carpeta personal, por ejemplo `~/Documents/my-notes.json` o `C:/Users/YourName/my-notes.json`.
- **enter_to_add_note**: Si es `true`, la tecla Intro añade una nota y Mayús+Intro inserta una línea nueva. Si es `false`, el comportamiento se invierte.
- **paste_plain_text**: Si es `true`, el widget pega texto sin formato de forma predeterminada; usa Mayús+Ctrl+V para pegar texto enriquecido. Si es `false`, el comportamiento se invierte.
- **start_floating**: Si es `true`, el menú se abre inicialmente en modo flotante.
- **menu**: Ajustes del menú emergente que se muestra al interactuar con las notas:
  - **blur**: Activa el efecto de desenfoque del menú.
  - **round_corners**: Indica si el menú tiene esquinas redondeadas.
  - **round_corners_type**: Estilo de las esquinas (`normal` o `small`).
  - **border_color**: Color del borde del menú.
  - **alignment**: Alineación horizontal del menú respecto al widget.
  - **direction**: Dirección de apertura del menú (normalmente `down`).
  - **offset_top** y **offset_left**: Desplazamientos numéricos para ajustar la posición del menú.
  - **show_date_time**: Indicates whether el note’s timestamp es displayed.
- **icons** Defines el icons used within el widget:
  - **note**: Icon representing a note.
  - **delete**: Icon used para el delete action.
  - **copy**: Icon para copying text.
  - **float_on**: Icon shown when floating can be enabled.
  - **float_off**: Icon shown when floating can be disabled.
  - **close**: Icon para el close button in el header.
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Mouse event callbacks. See [Callbacks](#callbacks).

## Estilos disponibles
```css
/* Main widget container */
.notes-widget {}
.notes-widget.your_class {} /* If you are using class_name option */
/* Labels and icons */
.notes-widget .label {}
.notes-widget .icon {}
/* Popup menu */
.notes-menu {}
/* Floating popup menu */
.notes-menu.floating {}
/* Popup menu header */
.notes-menu .notes-header {}
/* Header title */
.notes-menu .notes-header .header-title {}
/* Floating toggle button */
.notes-menu .notes-header .float-button {}
/* Close button */
.notes-menu .notes-header .close-button {}
/* Note items inside the menu */
.notes-menu .note-item {}
/* Title text within each note item */
.notes-menu .title {}
/* Date text shown under the title */
.notes-menu .date {}
/* Message shown when no notes exist */
.notes-menu .empty-list {}
/* Buttons in the menu for add & cancel */
.notes-menu .add-button,
.notes-menu .cancel-button {}
/* Scroll area that contains all notes */
.notes-menu .scroll-area {}
/* Text input for adding notes */
.notes-menu .note-input {}
/* Focus style for the note input */
.notes-menu .note-input:focus {}
/* Copy button inside the input field */
.notes-menu .input-copy-button {}
.notes-menu .input-copy-button:hover {}
.notes-menu .input-copy-button:pressed {}
/* Boton to delete a note */
.notes-menu .delete-button {}
/* Boton hover effect */
.notes-menu .delete-button:hover {}
/* Boton pressed effect */
.notes-menu .delete-button:pressed {}
/* Boton to copy text */
.notes-menu .copy-button {}
/* Boton hover effect */
.notes-menu .copy-button:hover {}
/* Boton pressed effect */
.notes-menu .copy-button:pressed {}
/* Boton pressed effect */
```

## Ejemplo de estilos
```css
.notes-widget {
    padding: 0;
}
.notes-widget .label {
    font-size: 14px;
    color: #dbfeb4;
}
.notes-widget .icon {
    font-size: 16px;
    color: #dbfeb4;
    font-family: "Segoe Fluent Icons";
}
/* Notes Widget Menu */
.notes-menu {
    min-width: 400px;
    max-width: 400px;
    min-height: 500px;
    background-color: rgba(27, 27, 27, 0.8);
}
/* Floating state - can have different size */
.notes-menu.floating {
    min-width: 700px;
    max-width: 700px;
    min-height: 500px;
    max-height: 500px;
}
/* Notes Widget Menu Header */
.notes-menu .notes-header {
    background-color: rgba(0, 0, 0, 0);
    padding: 4px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.notes-menu .notes-header .header-title {
    font-size: 16px;
    font-weight: 800;
    color: white;
}
.notes-menu .notes-header .float-button,
.notes-menu .notes-header .close-button {
    background-color: transparent;
    border: none;
    color: #cfcfcf;
    font-size: 14px;
    min-height: 32px;
    max-height: 32px;
    min-width: 32px;
    max-width: 32px;
    font-family: "Segoe Fluent Icons";
}
.notes-menu .notes-header .float-button:hover,
.notes-menu .notes-header .close-button:hover {
    background-color: rgba(255, 255, 255, 0.1);
    border-radius: 4px;
}
.notes-menu .notes-header .close-button {
    margin-left: 8px;
}
.notes-menu .note-item {
    background-color: transparent;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.notes-menu .note-item:hover {
    background-color: rgba(255, 255, 255, 0.1);
}
.notes-menu .note-item .icon {
    font-size: 16px;
    padding: 0 4px;
    font-family: "Segoe Fluent Icons";
}
.notes-menu .delete-button {
    color: #ff6b6b;
    background: transparent;
    border: none;
    font-size: 12px;
    min-height: 24px;
    max-height: 24px;
    min-width: 24px;
    max-width: 24px;
    border-radius: 4px;
    font-family: "Segoe Fluent Icons";
}
.notes-menu .delete-button:hover {
    background-color: rgba(128, 128, 128, 0.5);
}
.notes-menu .copy-button {
    color: #babfd3;
    background: transparent;
    border: none;
    font-size: 14px;
    min-height: 24px;
    max-height: 24px;
    min-width: 24px;
    max-width: 24px;
    border-radius: 4px;
    margin-bottom: 4px;
    font-family: "Segoe Fluent Icons";
}
.notes-menu .copy-button:hover {
    background-color: rgba(128, 128, 128, 0.5);
}
.notes-menu .copy-button:pressed {
    color: #ffffff;
}
.notes-menu .note-item .title {
    font-size: 13px;
    font-family: 'Segoe UI'
}
.notes-menu .note-item .date {
    font-size: 12px;
    font-family: 'Segoe UI';
    color: rgba(255, 255, 255, 0.4);
}
.notes-menu .empty-list {
    font-family: 'Segoe UI';
    color: rgba(255, 255, 255, 0.2);
    font-size: 24px;
    font-weight: 600;
    padding: 10px 0 20px 0;
}
.notes-menu .add-button,
.notes-menu .cancel-button {
    padding: 8px;
    background-color: rgba(255, 255, 255, 0.1);
    border: none;
    border-radius: 4px;
    color: white;
    font-family: 'Segoe UI'
}
.notes-menu .cancel-button {
    margin-left: 4px;
}
.notes-menu .add-button:hover,
.notes-menu .cancel-button:hover {
    background-color: rgba(255, 255, 255, 0.2);
}
.notes-menu .scroll-area {
    background: transparent;
    border: none;
    border-radius: 0;
}
.notes-menu .note-input {
    background-color: rgba(48, 48, 48, 0.2);
    border: 1px solid rgba(255, 255, 255, 0.2);
    font-family: 'Segoe UI';
    font-size: 14px;
    max-height: 30px;
    padding: 4px;
    border-radius: 6px;
}
.notes-menu.floating .note-input {
    max-height: 100px;
}
.note-input:focus {
    border: 1px solid #4c90fd;
}
.notes-menu .input-copy-button {
    color: #babfd3;
    background: transparent;
    border: none;
    font-size: 14px;
    min-height: 24px;
    max-height: 24px;
    min-width: 24px;
    max-width: 24px;
    border-radius: 4px;
    margin-top: 2px;
    margin-right: 2px;
    font-family: "Segoe Fluent Icons";
}
.notes-menu .input-copy-button:hover {
    background-color: rgba(255, 255, 255, 0.1);
}
.notes-menu .input-copy-button:pressed {
    color: #ffffff;
}
```


## Vista previa del widget
![Notes YASB Widget](../assets/827491365-a1b2c3d4-e5f6-4g7h-8i9j-k0l1m2n3o4p5.png)

## Vista previa del widget (Floating Mode)
![Notes YASB Widget (Floating Mode)](../assets/827491365-a1b2c3d4-e5f6-4g7h-8i9j-k0l1m2n3o4p6.png)
