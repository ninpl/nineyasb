# Opciones del widget: Wi-Fi

Muestra el estado y las redes Wi-Fi disponibles.

| Opción | Tipo | Predeterminado | Descripción |
| ---------------------     | --------- | -------------------------------------------------------------------------                | --------------------------------------------------------------- |
| `label`                   | string    | `"{wifi_icon}"`                                                                          | Plantilla de texto del widget de Wi-Fi.                           |
| `label_alt`               | string    | `"{wifi_icon} {wifi_name}"`                                                              | Plantilla alternativa de texto del widget de Wi-Fi.               |
| `update_interval`         | integer   | `1000`                                                                                   | Intervalo de actualización en milisegundos (de 0 a 60 000).                      |
| `class_name`              | string    | `""`                                                                                     | Clase CSS adicional del widget.                       |
| `wifi_icons`              | list      | [Ver más abajo](#wifi-icons) | Iconos para los distintos niveles de señal Wi-Fi.                      |
| `ethernet_label`          | string    | `"{wifi_icon}"`                                                                          | Etiqueta que se muestra cuando hay una conexión Ethernet activa.             |
| `ethernet_label_alt`      | string    | `"{wifi_icon} {ip_addr}"`                                                                | Etiqueta alternativa que se muestra cuando hay una conexión Ethernet activa. |
| `ethernet_icon`           | string    | `"\ueba9"`                                                                               | Icono que indica una conexión Ethernet.                       |
| `get_exact_wifi_strength` | boolean   | `false`                                                                                  | Indica si se obtiene el nivel exacto de la señal Wi-Fi.                  |
| `hide_if_ethernet`        | boolean   | `false`                                                                                  | Indica si se oculta el widget cuando hay una conexión Ethernet activa. |
| `callbacks`               | dict      | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el widget.                       |
| `menu_config`             | dict      | [Ver más abajo](#menu-config-options) | Popup menu configuration.                                       |
| `keybindings`             | list      | `[]`                                                                                     | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).             |

> **Nota:** Marcadores disponibles para la etiqueta: `{wifi_icon}`, `{wifi_name}`, `{wifi_strength}` e `{ip_addr}`.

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
- `toggle_menu`: abre o cierra el menú emergente.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="menu-config-options"></a>
## Opciones de configuración del menú

La opción `menu_config` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
menu_config:
  blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "System"
  alignment: "right"
  direction: "down"
  offset_top: 6
  offset_left: 0
  wifi_icons_secured:
    - "\ue670"
    - "\ue671"
    - "\ue672"
    - "\ue673"
  wifi_icons_unsecured:
    - "\uec3c"
    - "\uec3d"
    - "\uec3e"
    - "\uec3f"
```

## Iconos de Wi-Fi

El valor predeterminado de `wifi_icons` es:

```yaml
wifi_icons:
  - "\udb82\udd2e"
  - "\udb82\udd1f"
  - "\udb82\udd22"
  - "\udb82\udd25"
  - "\udb82\udd28"
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
wifi:
  type: "yasb.wifi.WifiWidget"
  options:
    label: "<span>{wifi_icon}</span>"
    label_alt: "{wifi_name} {wifi_strength}%"
    update_interval: 5000
    callbacks:
      on_left: "toggle_menu"
      on_middle: "exec cmd.exe /c start ms-settings:network"
      on_right: "toggle_label"
    ethernet_label: "<span>{wifi_icon}</span>"
    ethernet_label_alt: "<span>{wifi_icon}</span>{ip_addr}"
    ethernet_icon: "\ueba9"
    get_exact_wifi_strength: false  # Optional. Will require location access permission if true.
    wifi_icons: [
      "\udb82\udd2e",  # Icon for 0% strength
      "\udb82\udd1f",  # Icon for 1-24% strength
      "\udb82\udd22",  # Icon for 25-49% strength
      "\udb82\udd25",  # Icon for 50-74% strength
      "\udb82\udd28"   # Icon for 75-100% strength
    ]
    menu_config:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "System"
      alignment: "right"
      direction: "down"
      offset_top: 6
      offset_left: 0
      wifi_icons_secured: [
        "\ue670",
        "\ue671",
        "\ue672",
        "\ue673",
      ]
      wifi_icons_unsecured: [
        "\uec3c",
        "\uec3d",
        "\uec3e",
        "\uec3f",
      ]
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** Formato de texto del widget Wi-Fi. El valor predeterminado es `"{wifi_icon}"`.
- **label_alt:** Formato de texto del widget Wi-Fi cuando está en el estado alternativo. El valor predeterminado es `"{wifi_icon} {wifi_name}"`.
- **update_interval:** Intervalo con el que se actualiza el widget, en milisegundos (0-60000). El valor predeterminado es `1000`.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget. El valor predeterminado es `""`.
- **get_exact_wifi_strength:** Valor booleano que indica si se debe obtener la intensidad exacta de la señal Wi-Fi. Puede requerir permiso de ubicación en Windows 11. El valor predeterminado es `False`.
- **ethernet_label:** Formato de texto del widget cuando hay una conexión Ethernet activa. El valor predeterminado es `"{wifi_icon}"`.
- **ethernet_label_alt:** Formato de texto del widget cuando hay una conexión Ethernet activa y está en el estado alternativo. El valor predeterminado es `"{wifi_icon} {ip_addr}"`.
- **ethernet_icon**: Icono que indica una conexión Ethernet activa. Se usa como `{wifi_icon}` cuando no hay una conexión Wi-Fi activa. El valor predeterminado es `"\ueba9"`.
- **hide_if_ethernet:** Valor booleano que indica si se debe ocultar el widget cuando hay una conexión Ethernet activa. El valor predeterminado es `False`.
- **wifi_icons:** Lista de iconos para los distintos niveles de señal Wi-Fi. El valor predeterminado es `["\udb82\udd2e","\udb82\udd1f","\udb82\udd22","\udb82\udd25","\udb82\udd28",]`.
- **keybindings:** Lista de atajos globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **menu_config:** Diccionario de opciones del menú emergente. Incluye estas claves: `blur`, `round_corners`, `round_corners_type`, `border_color`, `alignment`, `direction`, `offset_top`, `offset_left`, `wifi_icons_secured` y `wifi_icons_unsecured`.

## Notas sobre el permiso «Acceso a la ubicación» de Wi-Fi
- YASB puede solicitar permiso para acceder a la ubicación. Este es el comportamiento de seguridad predeterminado de Windows 11 al buscar redes Wi-Fi y consultar sus detalles exactos. **YASB no recopila ni almacena datos de ubicación**.
- La lectura opcional de la intensidad exacta de la señal Wi-Fi no funciona si el acceso a la ubicación está desactivado en la configuración de Windows 11.
- El menú emergente de Wi-Fi no funciona si el acceso a la ubicación está desactivado en la configuración de Windows 11 y mostrará un mensaje de error.

<a id="clases-de-estilo-disponibles-for-the-widget"></a>
## Clases de estilo disponibles para el widget
```css
.wifi-widget {}
.wifi-widget.your_class {} /* If you are using class_name option */
.wifi-widget .widget-container {}
.wifi-widget .widget-container .label {}
.wifi-widget .widget-container .label.alt {}
.wifi-widget .widget-container .icon {}
```

<a id="clases-de-estilo-disponibles-for-the-menu"></a>
## Clases de estilo disponibles para el menú
```css
.wifi-menu {}
.wifi-menu .progress-bar {}
.wifi-menu .header {}
.wifi-menu .error-message {}
.wifi-menu .wifi-list {}
.wifi-menu .wifi-item {}
.wifi-menu .wifi-item[active=true] {}
.wifi-menu .wifi-item .icon {}
.wifi-menu .wifi-item .name {}
.wifi-menu .wifi-item .password {}
.wifi-menu .wifi-item .status {}
.wifi-menu .wifi-item .strength {}
.wifi-menu .wifi-item .controls-container {}
.wifi-menu .wifi-item .connect {}
.wifi-menu .footer {}
.wifi-menu .footer .settings-button {}
.wifi-menu .footer .refresh-icon {}

/* Right click menu style */
.context-menu {}
.context-menu .menu-checkbox {}
.context-menu .menu-checkbox .checkbox {}
.context-menu::item {}
```

<a id="ejemplo-de-estilos-for-the-menu"></a>
## Ejemplo de estilos para el menú
```css
.wifi-menu {
    font-family: 'Segoe UI';
    background-color: rgba(17, 17, 27, 0.4);
    max-height: 350px;
    min-height: 375px;
    min-width: 375px;
}

.wifi-menu .progress-bar {
    max-height: 2px;
    color: #4cc2ff;
}

.wifi-menu .header {
    font-family: 'Segoe UI';
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 2px;
    padding: 12px;
    background-color: rgba(17, 17, 27, 0.6);
    color: white;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.wifi-menu .error-message {
    font-family: 'Segoe UI';
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 2px;
    padding: 12px;
    background-color: red;
    color: white;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.wifi-menu .wifi-list {
    background-color: rgba(17, 17, 27, 0.8);
    margin-right: 3px;
}

.wifi-menu .wifi-item {
    min-height: 35px;
    padding: 2px 12px;
    margin: 2px 4px;
}

.wifi-menu .wifi-item:hover {
    background-color: rgba(255, 255, 255, 0.05);
    border-radius: 6px;
}

.wifi-menu .wifi-item[active=true] {
    background-color: rgba(255, 255, 255, 0.15);
    font-size: 14px;
    border-radius: 6px;
    min-height: 80px;
}

.wifi-menu .wifi-item .icon {
    font-family: 'Segoe Fluent Icons';
    font-size: 26px;
    margin-right: 10px;
}

.wifi-menu .wifi-item .name {
    font-family: 'Segoe UI';
    font-size: 14px;
    margin-right: 10px;
}

.wifi-menu .wifi-item .password {
    font-family: 'Segoe UI';
    background-color: transparent;
    font-size: 14px;
}

.wifi-menu .wifi-item .status {
    font-family: 'Segoe UI';
    font-size: 14px;
}

.wifi-menu .wifi-item .strength {
    font-family: 'Segoe UI';
    font-size: 14px;
}

.wifi-menu .wifi-item .controls-container {
    padding-top: 8px;
}

.wifi-menu .wifi-item .connect {
    background-color: rgba(255, 255, 255, 0.15);
    padding: 4px 30px;
    border-radius: 4px;
    border: none;
    font-size: 14px;
}

.wifi-menu .wifi-item .connect:hover {
    background-color: rgba(255, 255, 255, 0.2);
}

.wifi-menu .wifi-item .connect:pressed {
    background-color: rgba(255, 255, 255, 0.3);
}

.wifi-menu .footer {
    font-size: 12px;
    font-weight: 600;
    padding: 12px;
    margin-top: 2px;
    color: #9399b2;
    background-color: rgba(17, 17, 27, 0.6);
    border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.wifi-menu .footer .settings-button {
    font-family: 'Segoe UI';
    background-color: transparent;
    border: none;
    padding: 0 2px;
    min-width: 26px;
    min-height: 26px;
    color: #fff;
}

.wifi-menu .footer .refresh-icon {
    font-family: 'Segoe Fluent Icons';
    background-color: transparent;
    border: none;
    min-width: 26px;
    min-height: 26px;
    color: #fff;
}

.wifi-menu .footer .refresh-icon:hover {
    background-color: rgba(255, 255, 255, 0.1);
    border-radius: 4px;
}
```

## Vista previa del widget
![WiFi YASB Widget](../assets/457922931-4ba996e6-0ee6-4f68-9528-2a2f14002104.gif)
