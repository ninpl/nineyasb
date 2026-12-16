# Widget: Monitor de servidores
Comprueba el estado de servidores.

| Opción            | Tipo    | Predeterminado                                                                 | Descripción |
|-------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`           | string  | `'{icon}'`                        | Formato de texto del widget. |
| `label_alt`       | string  | `'{online}/{offline} of {total}'`        | El formato alternativo del widget. |
| `update_interval` | integer | `300`                                                                  | Intervalo en segundos para actualizar el widget (de 10 a 36 000).   |
| `tooltip`         | boolean | `true`                                                                 | Si se debe mostrar el tooltip. |
| `ssl_check`       | boolean | `true`                                                                 | Indica si se comprueban los certificados SSL. |
| `ssl_warning`     | integer | `30`                                                                   | Días de antelación para avisar de la caducidad de un certificado SSL (de 1 a 365). |
| `ssl_verify`     | boolean | `true`                                                                 | Indica si se verifican los certificados SSL. |
| `desktop_notifications`  | dict | `{'ssl': false, 'offline': false}` | Opciones de notificaciones del escritorio para avisos SSL y servidores desconectados. |
| `timeout`         | integer | `5`                                                                 | Tiempo de espera de las comprobaciones, en segundos (de 1 a 30). |
| `servers`         | list    | `[]`                                                                   | Lista de servidores. Cada elemento incluye `name` y `url`. |
| `menu` | dict | [Ver más abajo](#menu-options) | Ajustes del menú del widget. |
| `icons`          | dict     | [Ver más abajo](#icons-options) | Iconos para los distintos estados y acciones del servidor. |
| `keybindings`     | list    | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks`       | dict    | [Ver más abajo](#callbacks) | Acciones asociadas a los eventos del ratón. |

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
- `toggle_menu` - Open o close el popup menu.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="menu-options"></a>
## Opciones del menú

La opción `menu` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
menu:
  blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "System"
  alignment: "right"
  direction: "down"
  offset_top: 6
  offset_left: 0
```

<a id="icons-options"></a>
## Opciones de iconos

La opción `icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
icons:
  online: "\uf444"
  offline: "\uf4c3"
  warning: "\uf4c3"
  reload: "\udb81\udc50"
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
  server_monitor:
    type: "yasb.server_monitor.ServerMonitor"
    options:
        label: "<span>\uf510</span>"
        label_alt: "{online}/{offline} of {total}"
        ssl_check: true
        ssl_verify: true
        ssl_warning: 10
        timeout: 2
        update_interval: 300
        desktop_notifications:
          ssl: true
          offline: true
        servers:
          - name: Netflix
            url: netflix.com
          - name: Google
            url: google.com
          - name: Yahoo
            url: subdomain.yahoo.com
          - name: Home Server
            url: https://192.168.1.20:8443
          - name: Router
            url: http://192.168.1.1
        menu:
          blur: True
          round_corners: True
          round_corners_type: "normal"
          border_color: "System"
          alignment: "right"
          direction: "down"
        callbacks:
          on_left: "toggle_menu"
          on_right: "toggle_label"
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Formato de texto del widget.
- **label_alt:** El formato alternativo del widget.
- **update_interval:** Intervalo en segundos para actualizar el widget (de 10 a 36 000).
- **tooltip:** Si se debe mostrar el tooltip.
- **ssl_check:** Indica si se comprueban los certificados SSL.
- **ssl_warning:** Días de antelación para avisar de la caducidad de un certificado SSL (de 1 a 365).
- **ssl_verify:** Indica si un servidor con un certificado no confiable (autofirmado, caducado o emitido para otro nombre de host) se marca como desconectado. Desactiva esta opción para certificados autofirmados. Los días restantes del certificado se muestran igualmente.
- **desktop_notifications:** Opciones de notificaciones del escritorio para avisos SSL y servidores desconectados.
  - **ssl:** Muestra una notificación sobre los avisos del certificado SSL.
  - **offline:** Muestra una notificación cuando un servidor se desconecta.
- **timeout:** Tiempo de espera de las comprobaciones, en segundos (de 1 a 30).
- **servers:** Lista de servidores. Cada elemento incluye:
  - **name:** Nombre que se muestra en el menú.
  - **url:** Dirección del servidor. Puede ser un nombre de host (`example.com`), un nombre de host con puerto (`example.com:8443`) o una URL completa (`http://192.168.1.10:8080`). Si no se especifica `http://` ni `https://`, el widget usa `https://` cuando `ssl_check` es `true` y `http://` cuando es `false`. Las direcciones que empiezan por `http://` no se comprueban mediante SSL; úsalas para servidores sin HTTPS, como un router, o para omitir la comprobación SSL en un servidor.
- **menu:** Diccionario con los ajustes del menú:
  - **blur:** Activa el efecto de desenfoque del menú.
  - **round_corners:** Activa las esquinas redondeadas. (No se admite en Windows 10.)
  - **round_corners_type:** Define el tipo de esquinas redondeadas (`normal` o `small`). (No se admite en Windows 10.)
  - **border_color:** Define el color del borde del menú. (No se admite en Windows 10.)
  - **alignment:** Alineación del menú (`left` o `right`).
  - **direction:** Dirección de apertura del menú (`up` o `down`).
  - **offset_top:** Desplazamiento desde la parte superior del widget.
  - **offset_left:** Desplazamiento desde el lado izquierdo del widget.
- **icons:** Iconos para los distintos estados y acciones del servidor.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

## Ejemplo de estilos
```css
.server-widget {
    padding: 0 6px 0 6px
}
.server-widget .widget-container {}
.server-widget .label {}
.server-widget .icon {
    font-size: 14px
}
.server-widget .warning .icon {
    color: #f9e2af
}
.server-widget .error .icon {
    color: #f38ba8
}
.server-menu {
    background-color:rgba(17, 17, 27, 0.4);
}
.server-menu-header {
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.server-menu-header .refresh-time {
    padding-left: 18px;
    padding-bottom: 8px;
    padding-top: 8px;
    font-family: 'Segoe UI';
}
.server-menu-header .reload-button {
    font-size: 16px;
    padding-right: 18px;
    padding-bottom: 8px;
    padding-top: 8px;
    color: #cdd6f4
}
.server-menu-header .cargador-line {
    color: #2d8fff;
}
.server-menu-container {
    background-color:rgba(17, 17, 27, 0.74);
}
.server-menu-container .row {
    font-family: 'Segoe UI';
    max-height: 40px;
    padding:8px;
    border-radius: 6px;
    min-width: 300px;
    border: 1px solid rgba(128, 128, 128, 0);
}
.server-menu-container .row:hover {
    background-color:rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
}
.server-menu-container .name {
    font-size: 14px;
    font-weight: 600;
    padding: 6px 10px 2px 10px;
    color: #cdd6f4;
    font-family: 'Segoe UI';
}
.server-menu-container .status {
    font-size: 24px;
    padding-right: 10px;
    font-family: 'Segoe UI';
}
.server-menu-container .details {
    font-size: 11px;
    font-weight: 600;
    padding: 2px 10px 6px 10px;
    color: #9399b2;
    font-family: 'Segoe UI';
}
.server-menu-container .row.online .status {
    color: #09e098
}
.server-menu-container .row.offline .status {
    color: #f38ba8
}
.server-menu-container .row.warning .status {
    color: #ccca53
}
.server-menu-container .placeholder {
    font-family: 'Segoe UI';
    font-size: 16px;
    font-weight: 600;
    color: #cdd6f4;
    padding:50px 8px;
    min-width: 300px;
    background-color:transparent
}
```

## Vista previa del widget
![Server Monitor YASB Widget](../assets/985054922-dcf91bd1-xert-3056-t62a7ebdca33.png)
