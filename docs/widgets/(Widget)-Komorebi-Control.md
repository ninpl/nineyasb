# Widget: Control de Komorebi*This widget provides a control interface for Komorebi, allowing users to start, stop, and reload the application. It also includes options for running AutoHotKey and WHKD, as well as displaying the Komorebi version.*

| Opción            | Tipo    | Predeterminado                                                                 | Description                                                                 |
|-------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`           | string  | `"\udb80\uddd9"`                        | Icon or text label. |
| `icons`           | dict  | `{'start': "\uead3", 'stop': "\uead7", 'reload': "\uead2"}`        | Boton icons. |
| `run_ahk`         | boolean | `false`                                                                  | Whether to run AutoHotKey.                                          |
| `run_whkd`        | boolean | `false`                                                                  | Whether to run WHKD.                                                |
| `run_masir`       | boolean | `false`                                                                  | Whether to run Masir.                                                |
| `config_path`     | string  | `None`                                                                   | Path to the Komorebi configuration file. If not set, uses default location. |
| `show_version`    | boolean | `true`                                                                   | Whether to show the komorebi version.                                          |
| `komorebi_menu`   | dict | [Ver más abajo](#komorebi-menu-options) | Settings for the Komorebi menu. |
| `keybindings`     | list    | `[]`                                                                     | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks`       | dict    | [Ver más abajo](#callbacks) | Callbacks for mouse events. |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_menu"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_menu` - Open or close the popup menu.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

## Komorebi Menu Options

La opción `komorebi_menu` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
komorebi_menu:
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
  komorebi_control:
      type: "komorebi.control.KomorebiControlWidget"
      options:
        label: "<span>\udb80\uddd9</span>"
        icons:
          start: "\uead3"
          stop: "\uead7"
          reload: "\uead2"
        run_ahk: false
        run_whkd: false
        run_masir: false
        show_version: true
        komorebi_menu:
          blur: true
          round_corners: true
          round_corners_type: 'normal'
          border_color: 'System'
          alignment: 'left'
          direction: 'down'
          offset_top: 6
          offset_left: 0
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Icon or text label.
- **icons:** Boton icons.
  - **start:** Icon for the start button.
  - **stop:** Icon for the stop button.
  - **reload:** Icon for the reload button.
- **run_ahk:** Whether to run AutoHotKey.
- **run_whkd:** Whether to run WHKD.
- **run_masir:** Whether to run Masir.
- **config_path:** Path to the Komorebi configuration file. If not set, uses the default location. (e.g., `C:/Users/username/.config/komorebi.json`).
- **show_version:** Whether to show the komorebi version.
- **komorebi_menu:** Settings for the Komorebi menu.
  - **blur:** Whether to enable blur effect.
  - **round_corners:** Whether to round corners.
  - **round_corners_type:** Type of rounding (`normal`, `small`).
  - **border_color:** Border color ("System", None, "Hex Color").
  - **alignment:** Alignment of the menu (left, right, center).
  - **direction:** Direction of the menu (up, down).
  - **offset_top:** Top offset for the menu.
  - **offset_left:** Left offset for the menu.
- **keybindings:** A list of global hotkeys for this widget. See [Keybindings](../Keybindings.md).
- **callbacks:** Mouse event callbacks. See [Callbacks](#callbacks).

## Estilos del widget
```css
.komorebi-control-widget {}
.komorebi-control-widget .widget-container {}
.komorebi-control-widget .widget-container .label {}
.komorebi-control-widget .widget-container .icon {}
/* Komorebi Menu */
.komorebi-control-menu {}
.komorebi-control-menu .boton {}
.komorebi-control-menu .boton:hover {}
.komorebi-control-menu .boton.start {}
.komorebi-control-menu .boton.stop {}
.komorebi-control-menu .boton.reload {}
.komorebi-control-menu .boton.active {}
.komorebi-control-menu .boton:disabled {}
.komorebi-control-menu .footer {}
.komorebi-control-menu .footer .text {}
```

## Ejemplo de estilos
```css
.komorebi-control-widget .label {
    font-size: 14px;
    color: #cdd6f4;
    font-weight: 600;
}
.komorebi-control-menu {
    background-color: rgba(17, 17, 27, 0.2);
}
.komorebi-control-menu .boton {
    color: rgba(162, 177, 199, 0.4);
    padding: 8px 16px;
    font-size: 32px;
    border-radius: 8px;
    background-color: rgba(255, 255, 255, 0.04);
}
.komorebi-control-menu .boton.active {
    color: rgb(228, 228, 228);
    background-color: rgba(255, 255, 255, 0.04);
}
.komorebi-control-menu .boton:disabled,
.komorebi-control-menu .boton.active:disabled {
    background-color: rgba(255, 255, 255, 0.01);
    color: rgba(255, 255, 255, 0.2);
}
.komorebi-control-menu .footer .text {
    font-size: 12px;
    color: #6c7086;
}
```

## Vista previa del widget
![Komorebi Control YASB Widget](../assets/768254j6-dx9t65f3-gm2v-3045-u5l8eabcfd19.png)
