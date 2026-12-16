# Widget: Pila de Komorebi

Muestra las ventanas de la pila actual.

| Opción | Tipo | Predeterminado | Descripción |
|----------------------------|---------|--------------------------|-----------------------------------------------------------------------------|
| `label_offline`          | string  | `'Komorebi Offline'`     | Etiqueta que se muestra cuando Komorebi no está conectado.                              |
| `label_window`    | string  | `'{title}'`              | Plantilla de texto de los botones de ventana.                                    |
| `label_window_active` | string | `'{title}'`              | Plantilla de texto del botón de la ventana activa.                          |
| `label_no_window`       | string  | `''`                     | Etiqueta que se muestra cuando no hay ninguna ventana enfocada.                                         |
| `label_zero_index`        | boolean | `false`    | Indica si la numeración de las ventanas empieza en cero.                    |
| `show_icons`        | string | `never`                                                                  | Indica si se muestran los iconos de las aplicaciones.                                  |
| `icon_size`   | integer | `16`                                                                    | Tamaño del icono mostrado.                              |
| `max_length`        | integer | `None`    | Longitud máxima del texto de la etiqueta.              |
| `max_length_active`        | integer | `None`    | Longitud máxima del texto de la ventana activa.              |
| `max_length_overall`        | integer | `None`    | Si se define, `max_length` se calcula dividiendo `max_length_overall` entre la cantidad de ventanas inactivas.       |
| `max_length_ellipsis`        | string | `'...'`    | Texto que se añade cuando la etiqueta supera la longitud máxima.              |
| `hide_if_offline`       | boolean | `false`         | Indica si se oculta el widget cuando Komorebi no está conectado.                          |
| `show_only_stack`       | boolean | `false`         | Indica si se oculta el widget cuando no hay ventanas apiladas enfocadas.                |
| `rewrite`               | list    | `[]`            | Opciones para reescribir los títulos de ventana y los nombres de procesos.                      |
| `enable_scroll_switching` | boolean | `false`      | Activa el cambio de ventana con la rueda del ratón.                                 |
| `reverse_scroll_direction` | boolean | `false`      | Invierte la dirección de desplazamiento.                                                  |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
komorebi_stack:
  type: "komorebi.stack.StackWidget"
  options:
    label_offline: "Offline"
    label_window: "{process}"
    label_window_active: "{title}"
    label_no_window: "No Window"
    label_zero_index: false
    show_icons: "always"
    icon_size: 14
    max_length: 10
    max_length_active: 20
    max_length_ellipsis: ".."
    hide_if_offline: false
    show_only_stack: false
    rewrite:
      - pattern: "^(.+?)\\.exe$"
        replacement: "\\1"
        case: "lower"
    enable_scroll_switching : true
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label_offline:** Etiqueta que se muestra cuando Komorebi no está conectado.
- **label_window:** Formato de texto para window buttons, can be {title}, {index}, {process}, o {hwnd}.
- **label_window_active:** Formato del botón de la ventana activa. Admite `{title}`, `{index}`, `{process}` o `{hwnd}`.
- **label_no_window:** Etiqueta que se muestra cuando no hay ninguna ventana enfocada.
- **label_zero_index:** Indica si la numeración de las ventanas empieza en cero.
- **show_icons:** Indica si se muestran los iconos de las aplicaciones: `always`, `never` o `focused`.
- **max_length:** Longitud máxima de la etiqueta. Si el título la supera, se recorta.
- **max_length_active:** Longitud máxima de la etiqueta de la ventana activa. Si el título la supera, se recorta.
- **max_length_overall:** Si se define, `max_length` se calcula dividiendo este valor entre el número de ventanas inactivas.
- **max_length_ellipsis:** Texto que se añade al final de los títulos de ventana recortados.
- **hide_if_offline:** Indica si se oculta el widget cuando Komorebi no está conectado.
- **show_only_stack:** Indica si se oculta el widget cuando no hay ventanas apiladas enfocadas.
- **rewrite:** Lista ordenada de reglas de búsqueda y sustitución para los títulos de ventana y los nombres de procesos. Consulta [Opciones de sustitución](#rewrite-options).
- **enable_scroll_switching:** Activa el cambio entre ventanas apiladas mediante la rueda del ratón.
- **reverse_scroll_direction:** Invierte la dirección de desplazamiento.

> Nota:
> El clic izquierdo en el título de una ventana cambia a ella; el clic central la cierra.

<a id="rewrite-options"></a>
## Opciones de sustitución

La opción `rewrite` permite definir reglas ordenadas de búsqueda y sustitución para los títulos de ventana y los nombres de procesos. Cada regla es un diccionario con esta estructura:

| Campo       | Tipo | Obligatorio | Predeterminado | Descripción |
|-------------|---------|----------|---------|--------------------------------------------------------------------------------------------------|
| `pattern`   | string  | sí      | None   | Expresión regular de Python que se compara con el título de la ventana o el nombre del proceso. [Más información](https://docs.python.org/3/library/re.html)    |
| `replacement`| string | sí      | None   | Texto de sustitución; admite referencias inversas como `\1`, `\2`, etc.                                     |
| `case`      | string  | no       | None   | Si se especifica, convierte el texto sustituido al formato indicado. Valores admitidos: `lower`, `upper`, `title`, `capitalize` |

### Ejemplo
```yaml
komorebi_stack:
  type: "komorebi.stack.StackWidget"
  options:
    label_window: "{title}"
    # ...
    rewrite:
      # Strip trailing ".exe" (case-insensitive) and lowercase:
      - pattern: "^(.+?)\\.exe$"
        replacement: "\\1"
        case: lower

      # Replace "Microsoft Edge" with "Edge" and uppercase:
      - pattern: "Microsoft Edge"
        replacement: "Edge"
        case: upper

      # Replace "Visual Studio Code" with "VSCode":
      - pattern: "Visual Studio Code"
        replacement: "VSCode"
```

## Estilos
```css
.komorebi-stack {} /*Style for widget.*/
.komorebi-stack .widget-container {} /*Style for widget container.*/
.komorebi-stack .ventana {} /*Style for buttons.*/
.komorebi-stack .ventana .label {} /*Style for the window label.*/
.komorebi-stack .ventana .icon {} /*Style for the window icon.*/
.komorebi-stack .ventana.active {} /*Style for the active window button.*/
.komorebi-stack .ventana.active .label {} /*Style for the active window label.*/
.komorebi-stack .ventana.active .icon {} /*Style for the active window icon.*/
.komorebi-stack .ventana.boton-1 {} /*Style for first button.*/
.komorebi-stack .ventana.boton-2 {} /*Style for second  button.*/
.komorebi-stack .offline-status{} /*Style for offline status label.*/
.komorebi-stack .no-window{} /*Style for no window label.*/
```

## Ejemplo de estilos
```css
.komorebi-stack {
    margin: 4px 0;
}
.komorebi-stack .widget-container {
    background-color: #282936;
    border-radius: 4px;
}
.komorebi-stack .ventana {
    background-color: transparent;
    border: none;
    margin: 0px 8px;
    padding: 0 4px;
}
.komorebi-stack .ventana.active {
    background-color: #45475a;
    border-radius: 4px;
    height: auto;
    margin: 0;
}
```
