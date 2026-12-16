# Widget: Control de Komorebi

Permite controlar Komorebi.

| Opción            | Tipo    | Predeterminado                                                                 | Descripción |
|-------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`           | string  | `"\udb80\uddd9"`                        | Icono o texto de la etiqueta. |
| `icons`           | dict  | `{'start': "\uead3", 'stop': "\uead7", 'reload': "\uead2"}`        | Iconos de los botones. |
| `run_ahk`         | boolean | `false`                                                                  | Indica si se inicia AutoHotkey.                                          |
| `run_whkd`        | boolean | `false`                                                                  | Indica si se inicia WHKD.                                                |
| `run_masir`       | boolean | `false`                                                                  | Indica si se inicia Masir.                                                |
| `config_path`     | string  | `None`                                                                   | Ruta al archivo de configuración de Komorebi. Si no se indica, se usa la ubicación predeterminada. |
| `show_version`    | boolean | `true`                                                                   | Indica si se muestra la versión de Komorebi.                                          |
| `komorebi_menu`   | dict | [Ver más abajo](#komorebi-menu-options) | Ajustes del menú de Komorebi. |
| `keybindings`     | list    | `[]`                                                                     | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks`       | dict    | [Ver más abajo](#callbacks) | Acciones asociadas a los eventos del ratón. |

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

- `toggle_menu` - Open o close el popup menu.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="komorebi-menu-options"></a>
## Opciones del menú de Komorebi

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

- **label:** Icono o texto de la etiqueta.
- **icons:** Iconos de los botones.
  - **start:** Icon para el start button.
  - **stop:** Icon para el stop button.
  - **reload:** Icon para el reload button.
- **run_ahk:** Indica si se inicia AutoHotkey.
- **run_whkd:** Indica si se inicia WHKD.
- **run_masir:** Indica si se inicia Masir.
- **config_path:** Ruta del archivo de configuración de Komorebi. Si no se indica, se usa la ubicación predeterminada (por ejemplo, `C:/Users/username/.config/komorebi.json`).
- **show_version:** Indica si se muestra la versión de Komorebi.
- **komorebi_menu:** Ajustes del menú de Komorebi.
  - **blur:** Indica si se activa el efecto de desenfoque.
  - **round_corners:** Indica si se redondean las esquinas.
  - **round_corners_type:** Tipo de redondeado (`normal` o `small`).
  - **border_color:** Color del borde (`System`, `None` o un color hexadecimal).
  - **alignment:** Alineación del menú (`left`, `right` o `center`).
  - **direction:** Dirección de apertura del menú (`up` o `down`).
  - **offset_top:** Desplazamiento superior del menú.
  - **offset_left:** Desplazamiento izquierdo del menú.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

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
