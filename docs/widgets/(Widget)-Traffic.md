# Opciones del widget: Traffic

Muestra el tráfico de red.

| Opción | Tipo | Predeterminado | Descripción |
|-----------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`         | string  | `'\ueb01 \ueab4 {download_speed} \| \ueab7 {upload_speed}'`                | Plantilla de texto del widget de tráfico. Muestra las velocidades de descarga y subida. |
| `label_alt`     | string  | `'\ueb01 \ueab4 {upload_speed} \| \ueab7 {download_speed}'`                | Plantilla alternativa del widget de tráfico. Muestra las velocidades de subida y descarga. |
| `class_name`    | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `update_interval` | integer | `1000`                                                                 | Intervalo en milisegundos para actualizar los datos de tráfico. |
| `interface`       | string  | `auto`                                                                  | Interfaz de red que se supervisa. Si no se indica, se usa la interfaz predeterminada. |
| `hide_if_offline` | boolean | `false`                                                                 | Oculta el widget si la interfaz de red no está conectada.                        |
| `max_label_length` | integer | `0`                                                                    | Longitud máxima de la etiqueta.                                           |
| `max_label_length_align` | string  | `'left'`                                                               | Alineación de la etiqueta cuando supera la longitud máxima: `left`, `center` o `right`. |
| `speed_unit`     | string  | `'bits'`                                                                | Unidad de velocidad que se muestra: `bits` o `bytes`. |
| `hide_decimal` | boolean | `False`                                                                 | Oculta los decimales de la etiqueta si se establece en `True`. |
| `speed_threshold` | dict   | `{'min_upload': 1000, 'min_download': 1000}` | Velocidad mínima de subida y descarga, en bits. Si la velocidad es inferior, no se muestran esos valores. |
| `callbacks`     | dict    | [Ver más abajo](#available-callbacks) | Acciones del ratón para el widget de tráfico. |
| `menu`          | dict    | [Ver más abajo](#menu-options) | Opciones del menú del widget. |
| `keybindings`   | list    | `[]`                       | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |


<a id="menu-options"></a>
## Opciones del menú
| Opción | Tipo | Predeterminado | Descripción |
|----------------------|---------|------------|--------------------------------------------------------------|
| `blur`               | bool    | `true`     | Desenfoca el fondo detrás de la ventana emergente.                            |
| `round_corners`      | bool    | `true`     | Redondea las esquinas de la ventana emergente.                         |
| `round_corners_type` | string  | `"normal"` | Rounding style: `"small"`, `"normal"`.         |
| `border_color`       | string  | `"system"` | Border color can be `None`, `system` o `Hex Color` `"#ff0000"`       |
| `alignment`          | string  | `"left"`   | Horizontal alignment of el menu relative to el widget (e.g., left, right, center)                 |
| `direction`          | string  | `"down"`   | Vertical opening direction: `"up"` o `"down"`.              |
| `offset_top`         | int     | `6`        | Vertical offset en píxeles.                                   |
| `offset_left`        | int     | `0`        | Horizontal offset en píxeles.                                 |
| `show_interface_name` | bool    | `true`     | Show el name of el network interface in el menu.          |
| `show_internet_info` | bool    | `true`     | Show el internet connection information in el menu. Connected o disconnected status. |

<a id="available-callbacks"></a>
## Acciones disponibles
La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_label"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_label`: Alterna entre el formato principal y el alternativo de la etiqueta.
- `toggle_menu`: Muestra u oculta el menú.
- `reset_data`: Restablece todos los datos de tráfico.
- `update_label`: Actualiza la etiqueta inmediatamente.

## Marcadores disponibles
- `{download_speed}`: Velocidad actual de descarga.
- `{upload_speed}`: Velocidad actual de subida.
- `{session_uploaded}`: Datos subidos durante la sesión actual.
- `{session_downloaded}`: Datos descargados durante la sesión actual.
- `{today_uploaded}`: Datos subidos hoy.
- `{today_downloaded}`: Datos descargados hoy.
- `{alltime_uploaded}`: Total de datos subidos.
- `{alltime_downloaded}`: Total de datos descargados.

<a id="example-configuration"></a>
## Ejemplo de configuración
```yaml
traffic:
  type: "yasb.traffic.TrafficWidget"
  options:
    label: "\ueb01 \ueab4 {download_speed} | \ueab7 {upload_speed}"
    label_alt: "Download {download_speed} | Upload {upload_speed}"
    update_interval: 1000
    menu:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
      alignment: "left"
      direction: "down"
      offset_top: 6
      offset_left: 0
    callbacks:
      on_left: "toggle_menu"
      on_right: "toggle_label"
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** Plantilla de texto del widget de tráfico. Muestra las velocidades de descarga y subida.
- **label_alt:** Plantilla alternativa del widget de tráfico. Muestra las velocidades de subida y descarga.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **update_interval:** Intervalo en milisegundos para actualizar los datos de tráfico.
- **interface:** Interfaz de red que se supervisa. Si no se indica, se usa la interfaz predeterminada.
- **hide_if_offline:** Oculta el widget si la interfaz de red no está conectada.
- **max_label_length:** Longitud máxima de la etiqueta.
- **max_label_length_align:** Alineación de la etiqueta cuando supera la longitud máxima: `left`, `center` o `right`.
- **speed_unit:** Unidad de velocidad que se muestra: `bits` o `bytes`.
- **hide_decimal:** Oculta los decimales de la etiqueta si se establece en `True`.
- **speed_threshold:** Diccionario con el umbral mínimo de velocidad de subida y descarga, en bits. Si la velocidad es inferior al umbral, el widget no muestra los valores.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones disponibles](#available-callbacks).
- **menu:** Diccionario con las opciones del menú. Consulta la sección **Opciones del menú** para obtener más información.

> [!NOTE]
> YASB guarda los datos de tráfico en `%LOCALAPPDATA%\Yasb`, incluidas las estadísticas totales y diarias de subida y descarga. Los datos de sesión son temporales y se restablecen al reiniciar YASB.


## Clases CSS disponibles
```css
/* Main widget styling */
.traffic-widget { }
.traffic-widget.your_class {} /* If you are using class_name option */
.traffic-widget .widget-container { }
.traffic-widget .label { }
.traffic-widget .label.offline { } /* offline state */
.traffic-widget .label.alt { }
.traffic-widget .icon { }
.traffic-widget .icon.offline { } /* offline state */

/* Menu styling */
.traffic-menu { }
.traffic-menu .header { }
.traffic-menu .header .title { }
.traffic-menu .header .reset-button { }
.traffic-menu .interface-info { }
.traffic-menu .internet-info { }
.traffic-menu .internet-info.checking { }
.traffic-menu .internet-info.connected { }
.traffic-menu .internet-info.disconnected { }

/* Section-specific styling */
.traffic-menu .section { }
.traffic-menu .section-title { }
.traffic-menu .section.speeds-section { }
.traffic-menu .section.session-section { }
.traffic-menu .section.today-section { }
.traffic-menu .section.alltime-section { }

/* Speed columns styling */
.traffic-menu .upload-speed,
.traffic-menu .download-speed { }

/* Speed columns values and units styling */
.traffic-menu .upload-speed-value { }
.traffic-menu .download-speed-value { }
.traffic-menu .upload-speed-unit { }
.traffic-menu .download-speed-unit { }
.traffic-menu .upload-speed-placeholder { }
.traffic-menu .download-speed-placeholder { }

/* Separator styling between upload and download speeds columns */
.traffic-menu .speed-separator { }

/* Text labels styling */
.traffic-menu .data-text { }
.traffic-menu .data-text.session-upload-text,
.traffic-menu .data-text.session-download-text,
.traffic-menu .data-text.session-duration-text,
.traffic-menu .data-text.today-upload-text,
.traffic-menu .data-text.today-download-text,
.traffic-menu .data-text.alltime-upload-text,
.traffic-menu .data-text.alltime-download-text { }

/* Value labels styling */
.traffic-menu .data-value { }
.traffic-menu .data-value.session-upload-value,
.traffic-menu .data-value.session-download-value,
.traffic-menu .data-value.session-duration-value,
.traffic-menu .data-value.today-upload-value,
.traffic-menu .data-value.today-download-value,
.traffic-menu .data-value.alltime-upload-value,
.traffic-menu .data-value.alltime-download-value { }
```


## Ejemplo de estilos
```css
.traffic-menu {
    background-color: rgba(24, 25, 27, 0.85);
    min-width: 280px;
}
.traffic-menu .header {
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    background-color: rgba(24, 25, 27, 0.8);
}
.traffic-menu .header .title {
    padding: 8px;
    font-size: 16px;
    font-weight: 600;
    font-family: 'Segoe UI';
    color: #ffffff
}
.traffic-menu .header .reset-button {
    font-size: 11px;
    padding: 4px 8px;
    margin-right: 8px;
    font-family: 'Segoe UI';
    border-radius: 4px;
    font-weight: 600;
    background-color: transparent;
    border: none;
}
.traffic-menu .reset-button:hover {
    color: #ffffff;
    background-color: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
}
.traffic-menu .reset-button:pressed {
    color: #ffffff;
    background-color: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.2);
}
/* Speed column styles */
.traffic-menu .download-speed,
.traffic-menu .upload-speed {
    background-color: transparent;
    padding: 4px 10px;
    margin-right: 12px;
    margin-left: 12px;
    margin-top: 16px;
    margin-bottom: 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.2);
}
.traffic-menu .download-speed {
    margin-left: 12px;
    margin-right: 12px;
}
.traffic-menu .speed-separator {
    max-width: 1px;
    background-color: rgba(255, 255, 255, 0.2);
    margin: 32px 0 16px 0;
}
.traffic-menu .upload-speed-value,
.traffic-menu .download-speed-value {
    font-size: 24px;
    font-weight: 900;
    font-family: 'Segoe UI';
    color: #bcc2c5;
}
.traffic-menu .upload-speed-unit,
.traffic-menu .download-speed-unit {
    font-size: 13px;
    font-family: 'Segoe UI';
    font-weight: 600;
    padding-top: 4px;
}
.traffic-menu .upload-speed-placeholder,
.traffic-menu .download-speed-placeholder {
    color: #747474;
    font-size: 11px;
    font-family: 'Segoe UI';
    padding: 0 0 4px 0;
}

/* Section and data styles */
.traffic-menu .section-title {
    font-size: 12px;
    font-weight: 600;
    color: #7c8192;
    margin-bottom: 4px;
    font-family: 'Segoe UI';
}
.traffic-menu .session-section,
.traffic-menu .today-section,
.traffic-menu .alltime-section {
    margin: 8px 8px 0 8px;
    padding: 0 10px 10px 10px;
    background-color: transparent;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.traffic-menu .data-text {
    font-size: 13px;
    color: #afb5cc;
    padding: 2px 0;
    font-family: 'Segoe UI';

}
.traffic-menu .data-value {
    font-weight: 600;
    font-size: 13px;
    font-family: 'Segoe UI';
    padding: 2px 0;
}

/* Interface and Internet info styles */
.traffic-menu .interface-info,
.traffic-menu .internet-info {
    font-size: 12px;
    color: #6f7486;
    padding: 8px 0;
    font-family: 'Segoe UI';
}
.traffic-menu .internet-info {
    background-color: rgba(68, 68, 68, 0.1);
}
.traffic-menu .internet-info.connected {
    background-color: rgba(166, 227, 161, 0.096);
    color: #a6e3a1;
}
.traffic-menu .internet-info.disconnected {
    background-color: rgba(243, 139, 168, 0.1);
    color: #f38ba8;
}
```

## Vista previa del widget
![Traffic YASB Widget](../assets/d937ad0d-94feed9b-557f-b331-10e7a654c7d0.png)
