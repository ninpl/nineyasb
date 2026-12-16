# Widget: Visual Studio Code

Muestra espacios de trabajo recientes de VS Code.

| Opción | Tipo | Predeterminado | Descripción |
|------------------|----------|--------------------------------|-----------------------------------------------------------------------------|
| `label`             | string  | `'<span>\udb82\ude1e</span>'` | Formato de texto del widget. |
| `label_alt`         | string  | `'<span>\udb82\ude1e</span> recents'` | El formato alternativo del widget. |
| `menu_title`         | string  | `<span style='font-weight:bold'>VS code</span> recents` | Título del menú. |
| `icons` | dict | `{'folder': '\uf114', 'file': '\uf016', 'remote': ''}` | Iconos para carpetas, archivos y sesiones remotas. Si el valor de un icono es `""`, se oculta. |
| `truncate_to_root_dir` | bool    | `false`                        | Indica si se recorta la ruta hasta la carpeta raíz del proyecto. |
| `max_number_of_folders` | int | `30` | Cantidad máxima de carpetas que se muestran en el menú. |
| `max_number_of_files` | int | `30` | Cantidad máxima de archivos que se muestran en el menú. |
| `state_storage_path` | string | `''` | Ruta absoluta a la carpeta que contiene los datos del editor. Consulta los ejemplos más abajo. |
| `modified_date_format` | string | `'Date modified: %Y-%m-%d %H:%M'` | Formato de la fecha de modificación de los archivos y carpetas. |
| `cli_command` | string | `'code'` | Comando de la CLI que se ejecuta al seleccionar un espacio de trabajo. No es necesario incluir el nombre de la carpeta. Por ejemplo: `code` o `windsurf`. |
| `menu`              | dict    | [Ver más abajo](#menu-options) | Ajustes del menú del widget. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks` | dict | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el widget. |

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
- `toggle_menu` - Open o close el popup menu.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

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
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
vscode:
    type: "yasb.vscode.VSCodeWidget"
    options:
      label: "<span>\ue943</span>"
      label_alt: "<span>\ue943</span> recents"
      menu_title: "<span style='font-weight:bold'>VS</span>Code recents"
      icons:
        folder: "\ue8b7"
        file: "\ue8e5"
        remote: "\ue8af"
      truncate_to_root_dir: false
      max_number_of_folders: 50
      max_number_of_files: 50 # set to 0 if you only want folders
      modified_date_format: "Date modified: %Y-%m-%d %H:%M"
      cli_command: "code" # or "codium" or "windsurf" or any other CLI command to open the workspace
      menu:
        blur: true
        round_corners: true
        round_corners_type: "normal"
        alignment: "center"
        offset_top: 6
        offset_left: 0
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** Formato de texto del widget.
- **label_alt:** El formato alternativo del widget.
- **menu_title:** Título del menú.
- **icons:** Iconos de carpetas, archivos y sesiones remotas (WSL/SSH). Si se establece una cadena vacía (`""`), se oculta el icono correspondiente.
- **truncate_to_root_dir:** Indica si se recorta la ruta hasta la carpeta raíz del proyecto. Por ejemplo, `C:\Users\user\Documents\Projects\ProjectName` se mostrará como `ProjectName`.
- **max_number_of_folders:** Cantidad máxima de carpetas que se muestran en el menú.
- **max_number_of_files:** Número máximo de archivos que se muestran en el menú (usa `0` para mostrar solo carpetas).
- **max_field_size:** Obsoleto (se ignora). Antes limitaba la longitud de las rutas; ahora estas se recortan dinámicamente según la fuente y se añade `...`.
- **state_storage_path:** Ruta absoluta de la carpeta que contiene los datos del editor. Por ejemplo: `C:\Users\user\.vscode-shared\sharedStorage\state.vscdb` para Visual Studio Code o `C:\Users\user\AppData\Roaming\Windsurf\User\globalStorage\state.vscdb` para Windsurf. Si se deja vacía, se usa la ruta predeterminada de VS Code.
- **modified_date_format:** Formato de fecha de modificación de archivos y carpetas. Utiliza el formato `strftime` de Python. Por ejemplo, `%Y-%m-%d %H:%M` produce `2025-06-01 12:00`.
- **cli_command:** Comando de consola que se ejecuta al hacer clic en un espacio de trabajo; no es necesario incluir el nombre de la carpeta. Por ejemplo, `code` o `windsurf`.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

## Estilos del widget
```css
.vscode-widget {}
.vscode-widget .widget-container {}
.vscode-widget .widget-container .label {}
.vscode-widget .widget-container .icon {}
 /* Popup menu*/
.vscode-menu {}
.vscode-menu .header {}
.vscode-menu .header .title {}
.vscode-menu .header .filter-button {}
.vscode-menu .header .filter-button.active {}
.vscode-menu .search-bar {}
.vscode-menu .search-bar .input {}
.vscode-menu .contents {}
.vscode-menu .contents .item {}
.vscode-menu .contents .item .title {}
.vscode-menu .contents .item .modified-date {}
.vscode-menu .contents .item .folder-icon {}
.vscode-menu .contents .item .file-icon {}
.vscode-menu .contents .item .remote-icon {}
.vscode-menu .no-recent {}
```

<a id="ejemplo-de-estilos-for-the-visual-studio-code-widget"></a>
## Ejemplo de estilos para el widget de Visual Studio Code

```css
.vscode-widget .icon {
    color: #89b4fa;
    font-family: "Segoe Fluent Icons";
}
.vscode-menu {
    max-height: 500px;
    background: rgba(32, 32, 32, 0.6);
    min-width: 360px;
}
.vscode-menu .header {
    padding: 12px 16px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    background-color: transparent
}
.vscode-menu .header .title {
    font-size: 16px;
    font-weight: 400;
}
.vscode-menu .header .filter-button {
    font-size: 12px;
    font-weight: 600;
    padding: 2px 6px;
    border-radius: 4px;
    color: #acacac;
}
.vscode-menu .header .filter-button:hover {
    color: #ffffff;
}
.vscode-menu .header .filter-button.active {
    background-color: rgba(255, 255, 255, 0.15);
    color: #ffffff;
}
.vscode-menu .search-bar {
    padding: 6px 12px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    background-color: transparent;
}
.vscode-menu .search-bar .input {
    background-color: transparent;
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 4px;
    color: #ffffff;
    padding: 4px 8px;
    font-size: 12px;
}
.vscode-menu .search-bar .input:focus {
    border-color: rgba(255, 255, 255, 0.3);
}
.vscode-menu .contents {
    background-color: transparent;
}
.vscode-menu .contents .item {
    min-height: 40px;
    margin:0px 8px;
    border-radius: 8px;
    padding:4px 8px;
}
.vscode-menu .contents .item .title {
    font-size: 13px;
     font-weight: 600;
}
.vscode-menu .contents .item .modified-date {
    font-size: 12px;
    font-weight: 600;
     color: #8f8f8f;
}
.vscode-menu .contents .item .folder-icon,
.vscode-menu .contents .item .file-icon,
.vscode-menu .contents .item .remote-icon {
    font-size: 16px;
    color: #ffffff;
    font-family: "Segoe Fluent Icons";
    margin-right: 8px;
}
.vscode-menu .contents .item .file-icon {
    color: #c7c7c7;
}
.vscode-menu .contents .item .remote-icon {
    color: #00f549;
}
.vscode-menu .contents .item:hover {
    background-color: rgba(255, 255, 255, 0.1);
    cursor: pointer;
}
```

## Vista previa del widget
![Visual Studio Code YASB Widget](../assets/ee9942e2-56694a11-2a9c-0b46-0b1f1f5401b0.png)
