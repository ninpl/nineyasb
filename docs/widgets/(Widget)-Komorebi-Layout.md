<a id="menu-configuration-layout_menu"></a>
# Komorebi Layout

Muestra el diseño actual de Komorebi.

| Opción | Tipo | Predeterminado | Descripción |
|-----------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `hide_if_offline` | boolean | `false`                                                                 | Indica si se oculta el widget cuando Komorebi no está conectado.                                      |
| `label`         | string  | `"{icon}"`                                                              | Plantilla de texto de la etiqueta del widget.                                     |
| `layouts`       | list    | [Ver más abajo](#layouts) | Lista de diseños disponibles para el widget.                              |
| `layout_icons`  | dict    | [Ver más abajo](#layout-icons-options) | Iconos de cada diseño.                                                 |
| `layout_menu`   | dict    | [Ver más abajo](#menu-configuration-layout_menu) | Menú emergente para elegir el diseño.                                            |
| `keybindings`   | list    | `[]`                                                                    | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                         |
| `callbacks`     | dict    | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el widget.                                   |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "next_layout"
  on_middle: "toggle_monocle"
  on_right: "prev_layout"
```

Acciones disponibles:

- `next_layout` - Switch to el next layout.
- `prev_layout` - Switch to el previous layout.
- `flip_layout` - Flip el layout horizontally.
- `flip_layout_horizontal` - Flip el layout horizontally.
- `flip_layout_vertical` - Flip el layout vertically.
- `flip_layout_horizontal_and_vertical` - Flip el layout both horizontally y vertically.
- `first_layout` - Switch to el first layout in `layouts`.
- `toggle_tiling` - Toggle tiling.
- `toggle_float` - Toggle floating para el focused window.
- `toggle_monocle` - Toggle monocle mode.
- `toggle_maximize` - Toggle maximize para el focused window.
- `toggle_pause` - Pause o resume tiling.
- `toggle_layout_menu` - Open o close el layout menu.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

## Layouts

El valor predeterminado de `layouts` es:

```yaml
layouts:
  - "bsp"
  - "columns"
  - "rows"
  - "grid"
  - "scrolling"
  - "vertical_stack"
  - "horizontal_stack"
  - "ultrawide_vertical_stack"
  - "right_main_vertical_stack"
  - "monocle"
  - "maximized"
  - "floating"
  - "paused"
  - "tiling"
```

<a id="layout-icons-options"></a>
## Opciones de iconos de distribución

La opción `layout_icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
layout_icons:
  bsp: "[\\]"
  columns: "[||]"
  rows: "[==]"
  grid: "[G]"
  scrolling: "[SC]"
  vertical_stack: "[V]="
  horizontal_stack: "[H]="
  ultrawide_vertical_stack: "||="
  right_main_vertical_stack: "=||"
  monocle: "[M]"
  maximized: "[X]"
  floating: "><>"
  paused: "[P]"
  tiling: "[T]"
```

## Configuración del menúuration (`layout_menu`)

The `layout_menu` option allows you to configure el popup menu para layout selection. It accepts el following keys:

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|----------|--------------|-----------------------------------------------------------------------------|
| `blur`              | boolean  | `true`       | Enables a blur effect in el menu popup.                                    |
| `round_corners`     | boolean  | `true`       | If `true`, el menu has rounded corners.                                    |
| `round_corners_type`| string   | `"normal"`   | Determines el corner style; allowed values son `normal` y `small`.       |
| `border_color`      | string   | `"System"`   | Sets el border color para el menu. Can be `"System"`, `None` o HEX                                        |
| `alignment`         | string   | `"left"`     | Horizontal alignment of el menu relative to el widget (`left`, `right`, `center`). |
| `direction`         | string   | `"down"`     | Direction in which el menu opens (`down` o `up`).                         |
| `offset_top`        | integer  | `6`          | Vertical offset para fine positioning of el menu.                           |
| `offset_left`       | integer  | `0`          | Horizontal offset para fine positioning of el menu.                         |
| `show_layout_icons` | boolean  | `true`       | Si se debe mostrar icons para each layout in el menu.                          |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
komorebi_active_layout:
  type: "komorebi.active_layout.ActiveLayoutWidget"
  options:
    hide_if_offline: true
    label: "{icon} {layout_name}"
    layouts: ['bsp', 'columns', 'rows', 'grid', 'scrolling', 'vertical_stack', 'horizontal_stack', 'ultrawide_vertical_stack','right_main_vertical_stack']
    layout_icons:
      bsp: "\uebeb"
      columns: "\uebf7"
      rows: "\uec01"
      grid: "\udb81\udf58"
      scrolling: "\uebf7"
      vertical_stack: "\uebee"
      horizontal_stack: "\uebf0"
      ultrawide_vertical_stack: "\uebee"
      right_main_vertical_stack: "\uebf1"
      monocle: "\uf06f"
      maximized: "\uf06f"
      floating: "\uf2d2"
      paused: "\udb83\udf89"
      tiling: "\udb81\ude40"
    callbacks:
      on_left: 'toggle_layout_menu'
      on_middle: 'next_layout'
      on_right: 'prev_layout'
    layout_menu:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "System"
      alignment: "left"
      direction: "down"
      offset_top: 6
      offset_left: 0
      show_layout_icons: true
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **hide_if_offline**: Indica si se oculta el widget cuando Komorebi no está conectado.
- **label**: Plantilla de texto de la etiqueta del widget.
- **layouts**: Lista de diseños disponibles para el widget.
- **layout_icons**: Iconos de cada diseño.
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **layout_menu**: Diccionario con las opciones del menú del widget:
  - **blur**: Activa el efecto de desenfoque del menú.
  - **round_corners**: Activa las esquinas redondeadas. (No se admite en Windows 10.)
  - **round_corners_type**: Define el tipo de esquinas (`normal` o `small`). (No se admite en Windows 10.)
  - **border_color**: Define el color del borde del menú.
  - **alignment**: Alineación del menú (`left`, `right` o `center`).
  - **direction**: Dirección de apertura (`up` o `down`).
  - **offset_top**: Desplazamiento desde la parte superior de la pantalla.
  - **offset_left**: Desplazamiento desde el lado izquierdo de la pantalla.
  - **show_layout_icons**: Indica si se muestran los iconos de cada diseño en el menú.

## Ejemplo de estilos
```css
.komorebi-active-layout {}
.komorebi-active-layout .widget-container {}
.komorebi-active-layout .label {}
```

<a id="ejemplo-de-estilos-for-menu"></a>
## Ejemplo de estilos para el menú
```css
.komorebi-layout-menu {
    background-color:rgba(17, 17, 27, 0.4)
}
.komorebi-layout-menu .menu-item {
    padding: 8px 16px;
    font-size: 12px;
    color: #cdd6f4;
    font-weight: 600;
}
.komorebi-layout-menu .menu-item-icon {
    color: #cdd6f4;
    font-size: 16px;
}
.komorebi-layout-menu .menu-item-text {
    font-family: 'Segoe UI';
    padding-left:4px;
    font-size: 12px;
}
.komorebi-layout-menu .menu-item:hover {
    background-color:rgba(128, 130, 158, 0.15);
    color: #fff;
}
.komorebi-layout-menu .separator {
    max-height: 1px;
    background-color: rgba(255, 255, 255, 0.15);
}
```
