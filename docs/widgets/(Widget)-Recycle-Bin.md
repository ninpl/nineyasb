# Widget: Papelera de reciclaje

Muestra y administra la papelera de reciclaje.

| Opción | Tipo | Predeterminado | Descripción |
|------------|--------|---------|-----------------------------------------------------------------------------|
| `label`   | string | `{icon} {items_count} {items_size}` | Formato para mostrar la información de la papelera. Variables disponibles: `{icon}`, `{items_count}` y `{items_size}`. |
| `label_alt`   | string | `{icon} {items_count} {items_size}` | Formato alternativo que se activa con el clic izquierdo o con la acción configurada. |
| `class_name`      | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `icons` | dict | [Ver más abajo](#icons-options) | Personaliza los iconos de los distintos estados de la papelera. |
| `tooltip`  | boolean  | `True`        | Si se debe mostrar el tooltip al pasar el cursor. |
| `show_confirmation` | boolean | `False` | Muestra el cuadro de confirmación de Windows antes de vaciar la papelera. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks` | dict | [Ver más abajo](#available-callbacks) | Configura las acciones de interacción del widget. |

<a id="icons-options"></a>
## Opciones de iconos

La opción `icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
icons:
  bin_empty: "\udb82\ude7a"
  bin_filled: "\udb82\ude79"
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
  bin:
    type: "yasb.recycle_bin.RecycleBinWidget"
    options:
      label: "<span>{icon}</span> Items {items_count} ({items_size})"
      label_alt: "Items {items_count}, Total size ({items_size})"
      icons:
        bin_empty: "\udb82\ude7a"
        bin_filled: "\udb82\ude79"
      callbacks:
        on_left: "open_bin"
        on_right: "toggle_label"
        on_middle: "empty_bin"
      show_confirmation: true
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label**: Formato para mostrar la información de la papelera. Variables disponibles: `{icon}`, `{items_count}` y `{items_size}`.
- **label_alt**: Formato alternativo que se activa con el clic izquierdo o con la acción configurada.
- **class_name**: Clase CSS adicional para aplicar estilos personalizados al widget.
- **icons**: Personaliza los iconos de los distintos estados de la papelera. Los iconos predeterminados son:
  - **bin_empty**: Icono cuando la papelera está vacía.
  - **bin_filled**: Icono cuando la papelera contiene elementos.
- **tooltip**: Indica si se muestra una ayuda emergente al pasar el cursor.
- **show_confirmation**: Muestra el cuadro de confirmación de Windows antes de vaciar la papelera.
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones disponibles](#available-callbacks).

<a id="available-callbacks"></a>
## Acciones disponibles
La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_label"
  on_middle: "do_nothing"
  on_right: "open_bin"
```

Acciones disponibles:

- **toggle_label**: Toggle between main y alternative label format.
- **empty_bin**: Empty el recycle bin.
- **open_bin**: Open el recycle bin.


## Estilos disponibles
```css
.recycle-bin-widget {} /*Style for widget.*/
.recycle-bin-widget.your_class {} /* If you are using class_name option */
.recycle-bin-widget .widget-container {} /*Style for widget container.*/
.recycle-bin-widget .label {} /*Style for label.*/
.recycle-bin-widget .icon {} /*Style for icon.*/
.recycle-bin-widget .label.bin-empty {} /*Style for label when bin is empty.*/
.recycle-bin-widget .label.bin-filled  {} /*Style for label when bin is filled.*/
.recycle-bin-widget .icon.bin-empty  {} /*Style for icon when bin is empty.*/
.recycle-bin-widget .icon.bin-filled  {} /*Style for icon when bin is filled.*/
```
