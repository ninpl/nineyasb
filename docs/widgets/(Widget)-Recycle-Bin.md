# Widget: Papelera de reciclajeRecycle Bin widget is simple widget that shows the status of the recycle bin. It displays the number of items in the recycle bin and the total size of the items. The widget can be customized to show different icons and colors based on the status of the recycle bin.

| Opción | Tipo | Predeterminado | Descripción |
|------------|--------|---------|-----------------------------------------------------------------------------|
| `label`   | string | `{icon} {items_count} {items_size}` | Format for displaying recycle bin information. Available variables: `{icon}`, `{items_count}`, `{items_size}`. |
| `label_alt`   | string | `{icon} {items_count} {items_size}` | Alternative label format that can be toggled with left-click (or configured callback). |
| `class_name`      | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `icons` | dict | [Ver más abajo](#icons-options) | Customize icons used for different recycle bin states. |
| `tooltip`  | boolean  | `True`        | Whether to show the tooltip on hover. |
| `show_confirmation` | boolean | `False` | Show Windows confirmation dialog before emptying. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks` | dict | [Ver más abajo](#available-callbacks) | Configure widget interaction callbacks. |

## Icons Options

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

- **label**: Format for displaying recycle bin information. Available variables: `{icon}`, `{items_count}`, `{items_size}`.
- **label_alt**: Alternative label format that can be toggled with left-click (or configured callback).
- **class_name**: Clase CSS adicional del widget. This allows for custom styling.
- **icons**: Customize icons used for different recycle bin states. The default icons are:
  - **bin_empty**: Icon when the recycle bin is empty.
  - **bin_filled**: Icon when the recycle bin has items.
- **tooltip**: Whether to show the tooltip on hover.
- **show_confirmation**: Show Windows confirmation dialog before emptying.
- **keybindings**: A list of global hotkeys for this widget. See [Keybindings](../Keybindings.md).
- **callbacks:** Mouse event callbacks. See [Callbacks](#available-callbacks).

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

- **toggle_label**: Toggle between main and alternative label format.
- **empty_bin**: Empty the recycle bin.
- **open_bin**: Open the recycle bin.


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
