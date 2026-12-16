# Configuración del widget: Home Menu

Menú personalizable de accesos directos.

| Opción | Tipo | Predeterminado | Descripción |
|-----------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`         | string  | `"\ue71a"`                                | Icono o texto del botón. |
| `menu_list`     | list    | `None` | Lista de elementos del menú. Admite `path`, `uri` o `command`. |
| `system_menu`   | boolean | `true`                                                                 | Muestra el menú del sistema. |
| `power_menu`    | boolean | `true`                                                                 | Muestra el menú de energía. |
| `blur`          | boolean | `false`                                                                | Aplica desenfoque al fondo. |
| `round_corners` | boolean | `true`                                                                 | Redondea las esquinas. |
| `round_corners_type`        | string | `'normal'`                                                  | Tipo de esquinas redondeadas. Valores posibles: `'normal'` y `'small'`. |
| `border_color`  | string  | `'System'`                                                          |  Color del borde. |
| `alignment`     | string  | `"left"`                                                               | Alineación del menú: `"left"`, `"center"` o `"right"`. |
| `direction`     | string  | `"down"`                                                           | Dirección del menú: `"up"` o `"down"`. |
| `offset_top`      | int     | `6`                                                                     | Distancia desde el borde superior o inferior de la barra. |
| `offset_left`     | int     | `0`                                                                     | Distancia desde el borde izquierdo o derecho de la barra. |
| `menu_labels`   | dict | [Ver más abajo](#menu-labels-options) | Etiquetas personalizadas para los elementos del sistema y de energía. |
| `keybindings`   | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks`     | dict | [Ver más abajo](#callbacks) | Acciones asociadas a los eventos del ratón. |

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

<a id="menu-labels-options"></a>
## Opciones de etiquetas del menú
La opción `menu_labels` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
menu_labels:
  shutdown: "Shutdown"
  restart: "Restart"
  hibernate: "Hibernate"
  logout: "Logout"
  lock: "Lock"
  sleep: "Sleep"
  system: "System Settings"
  about: "About This PC"
  task_manager: "Task Manager"
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
home:
  type: "yasb.home.HomeWidget"
  options:
    label: "<span>\udb81\udf17</span>"
    menu_list:
    - { title: "User Home", path: "~" }
    - { title: "Download", path: "D:\\Downloads" }
    - { title: "Documents", path: "C:\\Users\\amn\\Documents" }
    - { title: "Pictures", path: "C:\\Users\\amn\\Pictures" }
    - { title: "Sound Settings", command: "cmd.exe /c start ms-settings:sound" }
    - { title: "Windows Settings", uri: "ms-settings:" }
    - { separator: true }
    - { title: "PowerShell", command: "powershell.exe", show_window: true }
    - { title: "Winget Update", command: "powershell.exe", args: ["-NoProfile", "-NoExit", "-Command", "winget upgrade"], show_window: true }
    system_menu: true
    power_menu: true
    blur: true
    round_corners: true
    round_corners_type: "normal"
    border_color: "System"
    offset_top: 6
    offset_left: 0
    alignment: "left"
    direction: "down"
    menu_labels:
      shutdown: "Shutdown"
      restart: "Restart"
      hibernate: "Hibernate"
      logout: "Logout"
      lock: "Lock"
      sleep: "Sleep"
      system: "System Settings"
      about: "About This PC"
      task_manager: "Task Manager"
```


<a id="description-of-options"></a>
## Descripción de las opciones

- **label**: Icono o texto del botón.
- **menu_list**: Lista de elementos del menú. Cada elemento debe incluir un `title` y una de estas opciones:
        - `path`: Abre un archivo o una carpeta.
        - `uri`: Abre una URI, como `ms-settings:sound` o `https://www.example.com`.
    - `command`: Ejecuta un comando. `args` (lista de cadenas), `shell` (booleano) y `show_window` (booleano) son opcionales.
    También puedes añadir un separador con `{ separator: true }`.
- **system_menu**: Muestra el menú del sistema. Si se activa, incluye opciones como Configuración, Administrador de tareas y Acerca de este equipo.
- **power_menu**: Muestra el menú de energía. Si se activa, incluye opciones como apagar, reiniciar, suspender, bloquear y cerrar sesión.
- **blur**: Aplica desenfoque al fondo. Si se activa, difumina el fondo y añade el radio y el borde predeterminados del sistema al widget.
- **round_corners**: Si se activa, añade esquinas redondeadas al widget.
- **round_corners_type**: Tipo de esquinas redondeadas. Valores posibles: `'normal'` y `'small'`.
- **border_color**: Color del borde de la barra: `None`, `System` o un color hexadecimal como `#ff0000`. (Solo se aplica a las esquinas redondeadas del sistema cuando `round_corners` es `true`.)
- **alignment**: Alineación del menú: `"left"`, `"center"` o `"right"`.
- **direction**: Dirección del menú: `"up"` o `"down"`.
- **offset_top**: Distancia desde el borde superior o inferior de la barra.
- **offset_left**: Distancia desde el borde izquierdo o derecho de la barra.
- **menu_labels**: Etiquetas personalizadas para los elementos de los menús del sistema y de energía. Usa esta opción para cambiar las etiquetas predeterminadas.
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

## Ejemplo de estilos
```css
.home-widget {
    padding: 0 4px 0 12px;
}
.home-widget .icon {
    color: #b4befe;
}
.home-widget .icon:hover {
    color: #cdd6f4;
}
.home-menu {
    background-color:rgba(17, 17, 27, 0.5);
}
.home-menu .menu-item {
    padding: 6px 48px 7px 16px;
    font-size: 12px;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    color: var(--text);
    font-weight: 600;
}
.home-menu .menu-item:hover {
    background-color:rgba(128, 130, 158, 0.15);
    color: #fff;
}
.home-menu .separator {
    max-height: 1px;
    background-color:rgba(128, 130, 158, 0.3);
}
```

![Home YASB Widget](../assets/456789123-f4e5d6c7-89ab-4cde-1234-56789abcdef.png)
