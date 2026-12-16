<a id="popup-options-when-menu_style-popup"></a>
# Widget: Menú de energía
Ofrece opciones de energía y sesión.

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|---------|-------------|-----------------------------------------------------------------------------|
| `label`             | string  | `"energía"`   | Etiqueta del widget del menú de energía.                                        |
| `uptime`            | boolean | `true`      | Muestra el tiempo que lleva activo el sistema.                                       |
| `show_user`         | boolean | `false`     | Muestra la información del perfil de usuario.                                   |
| `blur`              | boolean | `false`     | Desenfoca el fondo del botón (solo en modo de pantalla completa).               |
| `blur_background`   | boolean | `true`      | Desenfoca el fondo superpuesto (solo en modo de pantalla completa).              |
| `animation_duration`| integer | `200`       | Duración de la animación en milisegundos, entre 0 y 2000 (solo en pantalla completa). |
| `button_row`        | integer | `3`         | Número de botones por fila, entre 1 y 6 (solo en pantalla completa). |
| `menu_style`        | string  | `"fullscreen"` | Estilo: `"fullscreen"` para una superposición a pantalla completa o `"popup"` para un menú compacto anclado al botón. |
| `popup`             | dict    | [Ver más abajo](#popup-options-when-menu_style-popup) | Aspecto y posición del menú. Solo se usa con `menu_style: "popup"`. |
| `profile_image_size`| integer | `64`        | Tamaño del avatar en píxeles, entre 16 y 256.                    |
| `buttons`           | dict    | Obligatorio    | Diccionario de botones y sus propiedades. `restart`, `shutdown` y `cancel` son obligatorios. |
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

- `toggle_power_menu` - Toggle el power menu overlay o popup window.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

## Opciones emergentes (cuando `menu_style: "popup"`)

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|---------|-------------|-----------------------------------------------------------------------------|
| `blur`              | boolean | `true`      | Whether to apply blur effect to el popup.                                  |
| `round_corners`     | boolean | `true`      | Whether to round el popup corners.                                         |
| `round_corners_type`| string  | `"normal"`  | Type of round corners (`"normal"` o `"small"`).                            |
| `border_color`      | string  | `"System"`  | Border color of el popup.                                                  |
| `alignment`         | string  | `"right"`   | Popup alignment relative to el widget: `"left"`, `"right"`, o `"center"`. |
| `direction`         | string  | `"down"`    | Popup direction: `"up"` o `"down"`.                                        |
| `offset_top`        | integer | `6`         | Vertical offset en píxeles.                                                  |
| `offset_left`       | integer | `0`         | Horizontal offset en píxeles.                                                |

## Botones disponibles
Each button es defined as a key-value pair where el key es el action name y el value es a list of `[icon, label]`.

| Boton Key        | Required | Descripción |
|-------------------|----------|---------------------------------------------------------------------|
| `shutdown`        | Yes      | Performs a hybrid shutdown (`shutdown /s /hybrid /t 0`).            |
| `restart`         | Yes      | Restarts el system (`shutdown /r /t 0`).                           |
| `cancel`          | Yes      | Closes el power menu popup.                                        |
| `lock`            | No       | Locks el workstation.                                              |
| `signout`         | No       | Signs out el current user (`shutdown /l`).                         |
| `sleep`           | No       | Puts el system to sleep.                                           |
| `hibernate`       | No       | Hibernates el system (`shutdown /h`).                              |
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
- **label:** Etiqueta del widget de menú de energía.
- **uptime:** Indica si se muestra el tiempo de actividad del sistema. (Solo en modo de pantalla completa.)
- **show_user:** Indica si se muestra la información del perfil de usuario encima de los botones.
- **blur:** Indica si se desenfoca el fondo de los botones. (Solo en modo de pantalla completa.)
- **blur_background:** Indica si se desenfoca el fondo superpuesto. (Solo en modo de pantalla completa.)
- **animation_duration:** Duración de la animación en milisegundos. Debe estar entre 0 y 2000. (Solo en modo de pantalla completa.)
- **button_row:** Número de botones por fila. Debe estar entre 1 y 6. (Solo en modo de pantalla completa.)
- **menu_style:** Estilo de visualización del menú. `"fullscreen"` muestra un diálogo centrado con una superposición a pantalla completa (comportamiento predeterminado). `"popup"` muestra un menú desplegable compacto anclado al botón de la barra.
- **popup:** Configuración del menú emergente (desenfoque, esquinas redondeadas, alineación, dirección y desplazamientos). Solo se usa cuando `menu_style` es `"popup"`.
- **profile_image_size:** Tamaño del avatar del perfil en píxeles. Debe estar entre 16 y 256.
- **buttons:** Diccionario que define los botones y sus propiedades. Opciones disponibles: `lock`, `signout`, `sleep`, `shutdown`, `restart`, `hibernate`, `cancel`, `force_shutdown` y `force_restart`. Nota: el botón `cancel` no se muestra en el modo emergente porque el menú se cierra al hacer clic fuera.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

## Estilos disponibles
### Modo de pantalla completa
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

### Modo de pantalla completa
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
