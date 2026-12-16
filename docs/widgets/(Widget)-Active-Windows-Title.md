# Opciones del widget: Ventana activa

Muestra el título de la ventana activa.

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`             | string  | `"{win[title]}"`                                                        | Plantilla de texto de la ventana activa.                                     |
| `label_alt`         | string  | `"[class_name='{win[class_name]}' exe='{win[process][name]}' hwnd={win[hwnd]}]"` | Plantilla alternativa de texto de la ventana activa.                        |
| `class_name`        | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `label_no_window`   | string  | `None`                                                                  | Etiqueta que se muestra cuando no hay ninguna ventana activa.                              |
| `label_icon`        | boolean | `true`                                                                  | Indica si se muestra un icono junto a la etiqueta.                                  |
| `label_icon_size`   | integer | `16`                                                                    | Tamaño del icono que acompaña a la etiqueta.                              |
| `max_length`        | integer | `None`                                                                  | Longitud máxima del texto de la etiqueta.                                       |
| `max_length_ellipsis` | string | `"..."`                                                                | Texto que se añade cuando la etiqueta supera la longitud máxima.         |
| `monitor_exclusive` | boolean | `true`                                                                  | Indica si el widget debe mostrarse únicamente en ese monitor.                      |
| `ignore_window`    | dict    | `{'classes': [], 'processes': [], 'titles': []}`                        | Ventanas que se omiten según el nombre de clase, el proceso o el título.          |
| `callbacks`         | dict    | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el widget.                        |
| `rewrite`           | list    | `[]`                                                                    | Lista de reglas de reescritura del widget. [Ver más abajo](#rewrite-options)         |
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
- **label:** Plantilla de texto para el título de la ventana activa. Puedes usar marcadores para insertar información de la ventana. Consulta [Marcadores de etiqueta](#label-format-placeholders).
- **label_alt:** Plantilla alternativa de la ventana activa, útil para mostrar más información. Admite los mismos marcadores que `label`.
- **class_name:** Clase CSS adicional para aplicar estilos al widget.
- **label_no_window:** Texto que se muestra cuando no hay ninguna ventana activa. Si no se indica, se deja vacío.
- **label_icon:** Indica si se muestra el icono de la ventana.
- **label_icon_size:** Tamaño del icono de la ventana, en píxeles.
- **max_length:** Cantidad máxima de caracteres del título de la ventana. Debe ser mayor que cero. Si se supera, el texto se recorta.
- **max_length_ellipsis:** Texto que se añade al final de los títulos recortados.
- **monitor_exclusive:** Indica si el widget se limita a un único monitor.
- **ignore_window:** Diccionario de ventanas que se omiten. Incluye tres listas: clases, procesos y títulos.
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones](#callbacks).
- **rewrite:** Lista de reglas de reescritura del widget. Se aplican a `title`, `process.name` y `app_name`. Consulta [Opciones de reescritura](#rewrite-options).
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).

<a id="label-format-placeholders"></a>
## Marcadores de formato de etiqueta

Puedes usar los siguientes marcadores en `label` y `label_alt`:

| Marcador | Descripción | Ejemplo |
|---|---|---|
| `{win[title]}` | Título de la ventana | `"Document1 - Microsoft Word"` |
| `{win[app_name]}` | Nombre descriptivo de la aplicación (obtenido del proceso). | `"Photos"` |
| `{win[class_name]}` | Nombre de la clase de ventana | `"Chrome_WidgetWin_1"` |
| `{win[hwnd]}` | Identificador de la ventana (HWND) | `1234567` |
| `{win[process][name]}` | Nombre del ejecutable del proceso | `"explorer.exe"` |
| `{win[process][pid]}` | Identificador del proceso (PID) | `12345` |
| `{win[process][path]}` | Ruta completa del ejecutable | `"C:\Windows\explorer.exe"` |
| `{win[monitor_hwnd]}` | Identificador del monitor | `65537` |


### Ejemplos de etiquetas
```yaml
# Mostrar solo el título de la ventana
label: "{win[title]}"

# Mostrar el nombre descriptivo de la aplicación
label: "{win[app_name]}"

# Mostrar el nombre de la aplicación seguido del título de la ventana
label: "{win[app_name]} - {win[title]}"

# Mostrar el nombre del proceso y el título
label: "{win[process][name]}: {win[title]}"

# Mostrar información detallada en la etiqueta alternativa
label_alt: "[{win[app_name]}] class='{win[class_name]}' exe='{win[process][name]}' pid={win[process][pid]}"
```

<a id="rewrite-options"></a>
## Opciones de sustitución

La opción `rewrite` permite definir una lista ordenada de reglas de búsqueda y sustitución que se aplican al título de la ventana. Cada regla es un diccionario con esta estructura:

| Campo       | Tipo | Obligatorio | Predeterminado | Descripción |
|-------------|---------|----------|---------|--------------------------------------------------------------------------------------------------|
| `pattern`   | string  | sí      | None   | Expresión regular de Python que se compara con el título original de la ventana. [Más información](https://docs.python.org/3/library/re.html)    |
| `replacement`| string | sí      | None   | Texto de sustitución; admite referencias inversas como `\1`, `\2`, etc.                                     |
| `case`      | string  | no       | None   | Si se especifica, convierte el texto sustituido al formato indicado. Valores admitidos: `lower`, `upper`, `title`, `capitalize` |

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
