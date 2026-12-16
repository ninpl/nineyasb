# Opciones del widget: Active Window

Shows the title of the window you are currently using right in your status bar. You can format the text however you like, switch between different label styles, automatically hide titles for specific apps, rewrite text patterns using rules, and even display the app's icon.

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`             | string  | `"{win[title]}"`                                                        | The label format for the active window.                                     |
| `label_alt`         | string  | `"[class_name='{win[class_name]}' exe='{win[process][name]}' hwnd={win[hwnd]}]"` | The alternative label format for the active window.                        |
| `class_name`        | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `label_no_window`   | string  | `None`                                                                  | The label to display when no window is active.                              |
| `label_icon`        | boolean | `true`                                                                  | Whether to display an icon with the label.                                  |
| `label_icon_size`   | integer | `16`                                                                    | The size of the icon displayed with the label.                              |
| `max_length`        | integer | `None`                                                                  | The maximum length of the label text.                                       |
| `max_length_ellipsis` | string | `"..."`                                                                | The ellipsis to use when the label text exceeds the maximum length.         |
| `monitor_exclusive` | boolean | `true`                                                                  | Whether the widget should be exclusive to the monitor.                      |
| `ignore_window`    | dict    | `{'classes': [], 'processes': [], 'titles': []}`                        | Windows to ignore based on class names, process names, and titles.          |
| `callbacks`         | dict    | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el widget.                        |
| `rewrite`           | list    | `[]`                                                                    | List of rewrite rules for the widget. [Ver más abajo](#rewrite-options)         |
| `keybindings`       | list    | `[]`                                                                    | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                         |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_label"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_label`: alterna entre `label` y `label_alt`.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
active_window:
  type: "yasb.active_window.ActiveWindowWidget"
  options:
    label: "{win[title]}"
    label_alt: "[class_name='{win[class_name]}' exe='{win[process][name]}' hwnd={win[hwnd]}]"
    label_no_window: ""
    label_icon: true
    label_icon_size: 16
    max_length: 56
    max_length_ellipsis: "..."
    monitor_exclusive: true

```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** The format string for the active window title. You can use placeholders to dynamically insert window information. See [Label Format Placeholders](#label-format-placeholders) below.
- **label_alt:** The alternative format string for the active window. Useful for displaying additional window details. Supports the same placeholders as `label`.
- **class_name:** Clase CSS adicional del widget. This allows for custom styling.
- **label_no_window:** The text to display when no window is active. If not specified, it defaults to an empty string.
- **label_icon:** A boolean indicating whether to display the window icon.
- **label_icon_size:** The size of the window icon in pixels.
- **max_length:** The maximum number of characters to display for the window title. Must be greater than 0. If the title exceeds this length, it will be truncated.
- **max_length_ellipsis:** The string to append to truncated window titles.
- **monitor_exclusive:** A boolean indicating whether the widget should be exclusive to a single monitor.
- **ignore_window:** A dictionary specifying which windows to ignore. It contains three lists: classes, processes, and titles.
- **callbacks:** Mouse event callbacks. See [Callbacks](#callbacks).
- **rewrite:** A list of rewrite rules for the widget. Rewrite rules are applied to `title`, `process.name`, and `app_name`. See [Rewrite Options](#rewrite-options) below.
- **keybindings:** A list of global hotkeys for this widget. See [Keybindings](../Keybindings.md).

<a id="label-format-placeholders"></a>
## Marcadores de formato de etiqueta

You can use the following placeholders in `label` and `label_alt`:

| Placeholder | Descripción | Example |
|---|---|---|
| `{win[title]}` | Window title | `"Document1 - Microsoft Word"` |
| `{win[app_name]}` | Friendly application name (resolved from process). | `"Photos"` |
| `{win[class_name]}` | Window class name | `"Chrome_WidgetWin_1"` |
| `{win[hwnd]}` | Window handle (HWND) | `1234567` |
| `{win[process][name]}` | Process executable name | `"explorer.exe"` |
| `{win[process][pid]}` | Process ID | `12345` |
| `{win[process][path]}` | Full path to the executable | `"C:\Windows\explorer.exe"` |
| `{win[monitor_hwnd]}` | Monitor handle | `65537` |


### Ejemplos de etiquetas
```yaml
# Show just the window title
label: "{win[title]}"

# Show friendly app name
label: "{win[app_name]}"

# Show app name followed by window title
label: "{win[app_name]} - {win[title]}"

# Show process name and title
label: "{win[process][name]}: {win[title]}"

# Show detailed info on alt label
label_alt: "[{win[app_name]}] class='{win[class_name]}' exe='{win[process][name]}' pid={win[process][pid]}"
```

<a id="rewrite-options"></a>
## Opciones de sustitución

The `rewrite` option allows you to supply a list of search-and-replace rules to be applied, in order, to the window title. Each rule is a dict with the following schema:

| Field       | Type    | Required | Default | Description                                                                                      |
|-------------|---------|----------|---------|--------------------------------------------------------------------------------------------------|
| `pattern`   | string  | yes      | None   | A Python regular expression to match against the raw window title. [More Info](https://docs.python.org/3/library/re.html)    |
| `replacement`| string | yes      | None   | The replacement text; can use backrefs like `\1`, `\2`, etc.                                     |
| `case`      | string  | no       | None   | If specified, the replacement will be converted to the specified case. Allowed values: `lower`, `upper`, `title`, `capitalize` |

### Ejemplo
```yaml
active_window:
  type: "yasb.active_window.ActiveWindowWidget"
  options:
    label: "{win[title]}"
    # ...
    rewrite:
      # Strip trailing “.exe” (case-insensitive) and lowercase:
      - pattern: "^(.+?)\\.exe$"
        replacement: "\\1"
        case: lower

      # Uppercase the literal word “Studio” anywhere in the title:
      - pattern: "\\bStudio\\b"
        replacement: "STUDIO"

      # Replace any title like “...YASB Reborn - Foo” with “🌎 Foo”
      - pattern: "(.*)YASB Reborn -(.*)$"
        replacement: "🌎 \\2"
```

## Ejemplo de estilos
```css
.active-window-widget {}
.active-window-widget.your_class {} /* If you are using class_name option */
.active-window-widget .widget-container {}
.active-window-widget .widget-container .label {}
.active-window-widget .widget-container .label.alt {}
.active-window-widget .widget-container .icon {}
```
