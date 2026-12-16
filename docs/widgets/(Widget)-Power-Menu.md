<a id="popup-options-when-menu_style-popup"></a>
# Widget: Menú de energía
Gives you quick buttons to shut down, restart, sleep, lock, or log out of your PC. You can display your user avatar, check your PC's uptime, and choose between a full-screen blurred overlay or a compact popup menu.

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|---------|-------------|-----------------------------------------------------------------------------|
| `label`             | string  | `"power"`   | The label for the power menu widget.                                        |
| `uptime`            | boolean | `true`      | Whether to display the system uptime.                                       |
| `show_user`         | boolean | `false`     | Whether to display the user profile info.                                   |
| `blur`              | boolean | `false`     | Whether to blur the button background. (fullscreen mode only)               |
| `blur_background`   | boolean | `true`      | Whether to blur the overlay background. (fullscreen mode only)              |
| `animation_duration`| integer | `200`       | The duration of the animation in milliseconds. Must be between 0 and 2000. (fullscreen mode only) |
| `button_row`        | integer | `3`         | The number of buttons in a row. Must be between 1 and 6. (fullscreen mode only) |
| `menu_style`        | string  | `"fullscreen"` | The menu display style: `"fullscreen"` for full-screen overlay or `"popup"` for compact popup anchored to the bar button. |
| `popup`             | dict    | [Ver más abajo](#popup-options-when-menu_style-popup) | Popup appearance/position options. Only used when `menu_style` is `"popup"`. |
| `profile_image_size`| integer | `64`        | Profile avatar size in pixels. Must be between 16 and 256.                    |
| `buttons`           | dict    | Required    | A dictionary defining the buttons and their properties. `restart`, `shutdown` and `cancel` are required. |
| `keybindings`       | list    | `[]`        | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                         |
| `callbacks`         | dict    | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el widget. |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_power_menu"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_power_menu` - Toggle the power menu overlay or popup window.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

## Popup Options (when `menu_style: "popup"`)

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|---------|-------------|-----------------------------------------------------------------------------|
| `blur`              | boolean | `true`      | Whether to apply blur effect to the popup.                                  |
| `round_corners`     | boolean | `true`      | Whether to round the popup corners.                                         |
| `round_corners_type`| string  | `"normal"`  | Type of round corners (`"normal"` or `"small"`).                            |
| `border_color`      | string  | `"System"`  | Border color of the popup.                                                  |
| `alignment`         | string  | `"right"`   | Popup alignment relative to the widget: `"left"`, `"right"`, or `"center"`. |
| `direction`         | string  | `"down"`    | Popup direction: `"up"` or `"down"`.                                        |
| `offset_top`        | integer | `6`         | Vertical offset in pixels.                                                  |
| `offset_left`       | integer | `0`         | Horizontal offset in pixels.                                                |

## Botones disponibles
Each button is defined as a key-value pair where the key is the action name and the value is a list of `[icon, label]`.

| Boton Key        | Required | Description                                                         |
|-------------------|----------|---------------------------------------------------------------------|
| `shutdown`        | Yes      | Performs a hybrid shutdown (`shutdown /s /hybrid /t 0`).            |
| `restart`         | Yes      | Restarts the system (`shutdown /r /t 0`).                           |
| `cancel`          | Yes      | Closes the power menu popup.                                        |
| `lock`            | No       | Locks the workstation.                                              |
| `signout`         | No       | Signs out the current user (`shutdown /l`).                         |
| `sleep`           | No       | Puts the system to sleep.                                           |
| `hibernate`       | No       | Hibernates the system (`shutdown /h`).                              |
| `force_shutdown`  | No       | Forces shutdown, closing all apps without saving (`shutdown /s /f /t 0`). |
| `force_restart`   | No       | Forces restart, closing all apps without saving (`shutdown /r /f /t 0`).  |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
power_menu:
  type: "yasb.power_menu.PowerMenuWidget"
  options:
    label: "\uf011"
    uptime: true
    show_user: true
    blur: false
    blur_background: true
    animation_duration: 120 # Milliseconds
    button_row: 3 # Number of buttons in a row, min 1 max 6
    profile_image_size: 80 # Avatar size in pixels
    buttons:
      restart: ["\uead2", "Restart"]
      shutdown: ["\uf011", "Shut Down"]
      signout: ["\udb80\udf43", "Sign out"]
      hibernate: ["\uf28e", "Hibernate"]
      lock: ["\uea75", "Lock"]
      cancel: ["\udb81\udf3a", "Cancel"]
```

## Ejemplo de configuración (Compact Popup)

```yaml
power_menu:
  type: "yasb.power_menu.PowerMenuWidget"
  options:
    label: "\uf011"
    uptime: true
    show_user: true
    menu_style: "popup"
    popup:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "System"
      alignment: "right"
      direction: "down"
      offset_top: 6
      offset_left: 0
    profile_image_size: 64
    buttons:
      lock: ["\uea75", "Lock"]
      signout: ["\udb80\udf43", "Sign out"]
      sleep: ["\u23fe", "Sleep"]
      hibernate: ["\uf28e", "Hibernate"]
      restart: ["\uead2", "Restart"]
      shutdown: ["\uf011", "Shut Down"]
      cancel: ["", "Cancel"]
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** The label for the power menu widget.
- **uptime:** Whether to display the system uptime. (fullscreen mode only)
- **show_user:** Whether to display the user profile info above the buttons.
- **blur:** Whether to blur the button background. (fullscreen mode only)
- **blur_background:** Whether to blur the overlay background. (fullscreen mode only)
- **animation_duration:** The duration of the animation in milliseconds. Must be between 0 and 2000. (fullscreen mode only)
- **button_row:** The number of buttons in a row. Must be between 1 and 6. (fullscreen mode only)
- **menu_style:** The menu display style. `"fullscreen"` shows a centered dialog with full-screen overlay (default behavior). `"popup"` shows a compact dropdown popup anchored to the bar button.
- **popup:** Popup configuration (blur, round_corners, alignment, direction, offsets). Only used when `menu_style` is `"popup"`.
- **profile_image_size:** Profile avatar size in pixels. Must be between 16 and 256.
- **buttons:** A dictionary defining the buttons and their properties. Possible properties are: `lock`, `signout`, `sleep`, `shutdown`, `restart`, `hibernate`, `cancel`, `force_shutdown`, `force_restart`. Note: `cancel` button is not shown in popup mode since the popup auto-closes on outside click.
- **keybindings:** A list of global hotkeys for this widget. See [Keybindings](../Keybindings.md).
- **callbacks:** Mouse event callbacks. See [Callbacks](#callbacks).

## Estilos disponibles
### Fullscreen Mode
```css
.power-menu-overlay {}
.power-menu-overlay .uptime {}
.power-menu-widget .label { /*icon on the bar*/ }
.power-menu-popup {}
.power-menu-popup .profile-info {}
.power-menu-popup .profile-info .profile-avatar {}
.power-menu-popup .profile-info .profile-username {}
.power-menu-popup .profile-info .profile-account-type {}
.power-menu-popup .botons {}
.power-menu-popup .boton {}
.power-menu-popup .boton.hover {}
.power-menu-popup .boton .label {}
.power-menu-popup .boton .icon {}
/* Styles for specific buttons */
.power-menu-popup .boton.cancel {}
.power-menu-popup .boton.shutdown {}
.power-menu-popup .boton.restart {}
.power-menu-popup .boton.signout {}
.power-menu-popup .boton.hibernate {}
.power-menu-popup .boton.sleep {}
.power-menu-popup .boton.lock {}
.power-menu-popup .boton.force-shutdown {}
.power-menu-popup .boton.force-restart {}
```

### Compact Popup Mode
```css
.power-menu-compact {}
.power-menu-compact .profile-info {}
.power-menu-compact .profile-info .profile-avatar {}
.power-menu-compact .profile-info .profile-username {}
.power-menu-compact .profile-info .profile-account-type {}
.power-menu-compact .profile-info .profile-email {}
.power-menu-compact .profile-info .manage-accounts {}
.power-menu-compact .botons {} /* Container for the buttons */
.power-menu-compact .boton {}
.power-menu-compact .boton.hover {}
.power-menu-compact .boton .icon {}
.power-menu-compact .boton .label {}
/* Styles for specific buttons */
.power-menu-compact .boton.shutdown {}
.power-menu-compact .boton.restart {}
.power-menu-compact .boton.signout {}
.power-menu-compact .boton.hibernate {}
.power-menu-compact .boton.sleep {}
.power-menu-compact .boton.lock {}
.power-menu-compact .boton.force-shutdown {}
.power-menu-compact .boton.force-restart {}
```

## Ejemplo de estiloss

### Fullscreen Mode
```css
.power-menu-widget .label {
    color: #f38ba8;
    font-size: 13px;
}
.power-menu-popup {
    background-color: rgba(255, 255, 255, 0.04);
    padding: 32px;
}
.power-menu-popup .boton {
    padding: 0;
    min-width: 140px;
    max-width: 140px;
    min-height: 80px;
    border-radius: 12px;
    background-color: #ffffff11;
    border: 8px solid rgba(255, 255, 255, 0)
}
.power-menu-popup .boton.hover {
    background-color: #0969b8;
    border: 8px solid #0969b8;
}
.power-menu-popup .boton .label {
    font-size: 13px;
    font-weight: 600;
    font-family: 'Segoe UI';
    color: #a9a9ac;
}
.power-menu-popup .boton .icon {
    font-size: 32px;
    color: rgba(255, 255, 255, 0.4)
}
.power-menu-popup .boton.hover .label,
.power-menu-popup .boton.hover .icon {
    color: #ffffff
}
.power-menu-popup .profile-info {
    padding: 0 0 16px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    background-color: transparent;
    margin-bottom: 16px;
}
.power-menu-popup .profile-info .profile-username {
    font-size: 24px;
    font-weight: 600;
    color: #cdd6f4;
    margin-top: 0;
    font-family: 'Segoe UI';
}
.power-menu-popup .profile-info .profile-account-type {
    font-size: 13px;
    color: #cdd6f493;
    margin-top: 4px;
    font-family: 'Segoe UI'
}
.power-menu-overlay {
    background-color: rgba(0, 0, 0, 0.15);
}
.power-menu-overlay .uptime {
    font-size: 16px;
    margin-bottom: 20px;
    color: #9ea2b4;
    font-weight: 600;
}
```

### Compact Popup Mode
```css
.power-menu-widget .label {
    color: #f38ba8;
    font-size: 13px;
}
.power-menu-compact {
    min-width: 260px;
    background-color: rgba(55, 58, 65, 0.6);
}
.power-menu-compact .profile-info {
    padding: 12px 0 24px 0;
}

.power-menu-compact .profile-info .profile-username {
    font-size: 16px;
    font-weight: 600;
    color: #e0e3ee;
    font-family: 'Segoe UI';
    margin-top: 4px;
}
.power-menu-compact .profile-info .profile-account-type {
    font-size: 12px;
    color: #ffffff;
    font-weight: 600;
    margin-top: 8px;
    font-family: 'Segoe UI';
    background-color: #0f68dd;
    padding: 2px 6px;
    border-radius: 6px;
}
.power-menu-compact .profile-info .profile-email {
    font-size: 13px;
    color: rgba(205, 214, 244, 0.6);
    margin-top: 2px;
    font-family: 'Segoe UI';
}
.power-menu-compact .manage-accounts {
    font-size: 12px;
    background-color: rgba(255, 255, 255, 0.08);
    font-family: 'Segoe UI';
    font-weight: 600;
    padding: 2px 8px;
    margin-top: 16px;
    border-radius: 6px;
    border: 1px solid rgba(255, 255, 255, 0.1);
}
.power-menu-compact .manage-accounts:hover {
    background-color: rgba(255, 255, 255, 0.15);
}
.power-menu-compact .botons {
    background-color: rgba(255, 255, 255, 0.05);
    margin: 0 12px 12px 12px;
    border-radius: 8px;
}
.power-menu-compact .boton {
    padding: 8px 16px;
    background-color: transparent;
    border: none;
    border-radius: 0;
}
.power-menu-compact .boton.hover {
    background-color: rgba(255, 255, 255, 0.1);
}
.power-menu-compact .boton.lock.hover {
    border-top-right-radius: 8px;
    border-top-left-radius: 8px;
}
.power-menu-compact .boton.shutdown.hover {
    border-bottom-right-radius: 8px;
    border-bottom-left-radius: 8px;
}
.power-menu-compact .boton .icon {
    font-size: 14px;
    color: rgba(255, 255, 255, 0.4);
    padding-right: 10px;
    min-width: 20px;
}
.power-menu-compact .boton .label {
    font-size: 13px;
    font-weight: 500;
    font-family: "Segoe UI";
    color: #bebec0;
}
.power-menu-compact .icon.hover,
.power-menu-compact .label.hover {
    color: #ffffff;
}
```
