# Configuración del widget: Libre Hardware Monitor

Muestra sensores de Libre Hardware Monitor.

| Opción | Tipo | Predeterminado | Descripción |
|--------------------------|---------|------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| `label`                  | string  | `"<span>\udb82\udcae </span> {info[value]}{info[unit]}"`                                       | Formato de la etiqueta principal.                                                                                                                    |
| `label_alt`              | string  | `"<span>\uf437 </span>{info[histogram]} {info[value]} ({info[min]}/{info[max]}) {info[unit]}"` | Formato de la etiqueta alternativa con histograma.                                                                                                    |
| `sensor_id`              | string  | `"/amdcpu/0/load/0"`                                                                           | Libre Hardware Monitor SensorId de http://localhost:8085/data.json                                                                         |
| `class_name`             | string  | `"libre-monitor-widget"`                                                                       | CSS class name para styling of different widget instances.                                                                                    |
| `update_interval`        | integer | `1000`                                                                                         | Intervalo en milisegundos para actualizar el widget.                                                                                           |
| `precision`              | integer | `2`                                                                                            | Número de decimales de `info[value]`.                                                                                                 |
| `history_size`           | integer | `60`                                                                                           | Tamaño del historial de valores mínimos y máximos.                                                                                                             |
| `histogram_num_columns`  | integer | `10`                                                                                           | Número de columnas del histograma.                                                                                                      |
| `histogram_fixed_min`    | float   | `None`                                                                                         | Valor mínimo fijo del histograma (-10000 a 10000). Si es `None`, se usa el mínimo del historial.                                                                             |
| `histogram_fixed_max`    | float   | `None`                                                                                         | Valor máximo fijo del histograma (-10000 a 10000). Si es `None`, se usa el máximo del historial.                                                                             |
| `sensor_id_error_label`  | string  | `N/D`                                                                                          | Etiqueta que se muestra si el identificador del sensor no es válido, no existe o está desactivado.                                                         |
| `connection_error_label` | string  | `Error de conexión...`                                                                          | Etiqueta que se muestra si YASB no puede conectarse al servidor web de Libre Hardware Monitor, porque no está iniciado o la dirección IP o el puerto son incorrectos.  |
| `auth_error_label`       | string  | `Error de autenticación...`                                                                               | Etiqueta que se muestra si hay un problema con el usuario o la contraseña al conectarse al servidor web de LHM con la autenticación activada. |
| `server_host`            | string  | `"localhost"`                                                                                  | Nombre de host del servidor de Libre Hardware Monitor.                                                                                                          |
| `server_port`            | integer | `8085`                                                                                         | Puerto del servidor de Libre Hardware Monitor.                                                                                                          |
| `server_username`        | string  | `""`                                                                                           | Usuario de Libre Hardware Monitor. Solo se necesita si la autenticación está activada.                                                                             |
| `server_password`        | string  | `""`                                                                                           | Contraseña de Libre Hardware Monitor. Solo se necesita si la autenticación está activada.                                                                             |
| `histogram_icons`        | list    | [Ver más abajo](#histogram-icons) | Exactamente 9 iconos que representan los niveles del histograma.                                                                                                     |
| `callbacks`              | dict    | [Ver más abajo](#callbacks) | Funciones asociadas a los botones del ratón.                                                                                       |
| `libre_menu` |    dict    | [Ver más abajo](#libre-menu-options) | Configuración del menú de Libre Hardware Monitor. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |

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
- `update_label`: actualiza la etiqueta ahora.
- `toggle_menu`: abre o cierra el menú emergente.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="libre-menu-options"></a>
## Opciones del menú de Libre Hardware Monitor

La opción `libre_menu` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
libre_menu:
  blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "System"
  alignment: "right"
  direction: "down"
  offset_top: 6
  offset_left: 0
  header_label: "YASB HW Monitor"
  precision: 2
  columns: 1
  sensors: []
```

## Iconos del histograma

El valor predeterminado de `histogram_icons` es:

```yaml
histogram_icons:
  - "\u2581"
  - "\u2581"
  - "\u2582"
  - "\u2583"
  - "\u2584"
  - "\u2585"
  - "\u2586"
  - "\u2587"
  - "\u2588"
```

## Ejemplo de configuración (temperatura de GPU)

```yaml
  libre_gpu:
    type: "yasb.libre_monitor.LibreHardwareMonitorWidget"
    options:
      label: "<span>\udb82\udcae </span> {info[value]}{info[unit]}"
      label_alt: "<span>\uf437 </span>{info[histogram]} {info[value]} ({info[min]}/{info[max]}) {info[unit]}"
      sensor_id: "/gpu-nvidia/0/temperature/0"
      update_interval: 1000
      precision: 2
      histogram_num_columns: 10
      class_name: "libre-monitor-widget"

      history_size: 60
      histogram_icons:
        - "\u2581" # 0%
        - "\u2581" # 10%
        - "\u2582" # 20%
        - "\u2583" # 30%
        - "\u2584" # 40%
        - "\u2585" # 50%
        - "\u2586" # 60%
        - "\u2587" # 70%
        - "\u2588" # 80%+

      # histogram_fixed_min: 0.0
      # histogram_fixed_max: 100.0

      # server_host: "localhost"
      # server_port: 8085
      # server_username: "admin"
      # server_password: "password"

      callbacks:
        on_left: "toggle_label"
        on_middle: "do_nothing"
        on_right: "toggle_menu"
      libre_menu:
        blur: true
        round_corners: true
        round_corners_type: "normal"
        border_color: "System"
        alignment: "right"
        direction: "down"
        offset_top: 6
        offset_left: 0
        header_label: "YASB Hardware Monitor"
        precision: 1
        columns: 1
        sensors:
          - id: "/intelcpu/0/temperature/8"
            name: "CPU Temp"
          - id: "/intelcpu/0/load/0"
            name: "CPU Load"
          - id: "/intelcpu/0/power/0"
            name: "CPU Package Power"
          - id: "/intelcpu/0/power/1"
            name: "CPU Core Power"
          - id: "/gpu-nvidia/0/temperature/0"
            name: "Nvidia Temp"
          - id: "/lpc/it8689e/0/fan/0"
            name: "CPU Fan"
          - id: "/lpc/it8689e/0/fan/1"
            name: "System Fan"
```


## Set up instructions
1. Install Libre Hardware Monitor https://github.com/LibreHardwareMonitor/LibreHardwareMonitor
2. Run Libre Hardware Monitor.
3. Start el Remote Web Server (Options -> Remote Web Server -> Run).
4. Busca el SensorId necesario en `http://localhost:8085/data.json`.
5. Actualiza la configuración del widget con el SensorId correspondiente.

**Nota:** Libre Hardware Monitor y su servidor web deben estar en ejecución para que el widget funcione. Se recomienda activar el inicio automático.

<a id="description-of-options"></a>
## Descripción de las opciones

- **label**: Formato de texto de la etiqueta de Libre Monitor. Puedes usar marcadores como `{info[value]}` y `{info[unit]}` para insertar la información necesaria.
- **label_alt**: Formato alternativo de la etiqueta de Libre Monitor. Útil para mostrar más información, como el histograma `{info[histogram]}` o los valores mínimo y máximo `{info[min]} {info[max]}`.
- **class_name**: Nombre de clase CSS de la instancia del widget. Útil si hay varios widgets con estilos distintos.
- **sensor_id**: Identificador del sensor en el servidor de Libre Hardware Monitor. Puedes consultar todos los SensorId en `http://localhost:8085/data.json` cuando el servidor esté en ejecución (Opciones > Servidor web remoto > Ejecutar).
- **update_interval**: Intervalo de actualización del widget, en milisegundos. Está limitado por el intervalo de actualización de Libre Hardware Monitor.
- **precision**: Número de decimales de `{info[value]}`.
- **history_size**: Tamaño del historial de valores mínimos y máximos. El historial se reinicia al recargar el widget o YASB.
- **histogram_fixed_min**: Fija el valor mínimo del histograma. No cambia el mínimo real del sensor en el historial. Si no se define, se usa el mínimo del historial.
- **histogram_fixed_max**: Fija el valor máximo del histograma. No cambia el máximo real del sensor en el historial. Si no se define, se usa el máximo del historial.
- **histogram_icons**: Lista de iconos que representan distintos valores del histograma.
- **histogram_num_columns**: Número de columnas que se muestran en el histograma.
- **sensor_id_error_label**: Etiqueta que se muestra si el identificador del sensor no es válido, no existe o está desactivado.
- **connection_error_label**: Etiqueta que se muestra cuando YASB no puede conectarse al servidor web de Libre Hardware Monitor, porque no está en ejecución o porque la dirección IP o el puerto son incorrectos.
- **auth_error_label**: Etiqueta que se muestra si hay un problema con el usuario o la contraseña al conectarse al servidor web de LHM con la autenticación activada.
- **server_host**: Nombre de host del servidor de Libre Hardware Monitor.
- **server_port**: Puerto del servidor de Libre Hardware Monitor.
- **server_username**: Nombre de usuario del servidor de Libre Hardware Monitor. Es obligatorio si la autenticación está activada.
- **server_password**: Contraseña del servidor de Libre Hardware Monitor. Es obligatoria si la autenticación está activada.
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **libre_menu**: Configuración de visibilidad, apariencia y posición del menú de Libre Hardware Monitor.
  - **blur**: Activa el efecto de desenfoque del menú.
  - **round_corners**: Activa las esquinas redondeadas del menú.
  - **round_corners_type**: Tipo de esquinas (`normal` o `small`). Predeterminado: `normal`.
  - **border_color**: Color del borde del menú: `None`, `System` o un color hexadecimal como `#ff0000`.
  - **alignment**: Alineación del menú: `left`, `center` o `right`.
  - **direction**: Dirección de apertura: `up` o `down`.
  - **offset_top**: Desplazamiento desde la parte superior del widget, en píxeles.
  - **offset_left**: Desplazamiento desde el lado izquierdo del widget, en píxeles.
  - **header_label**: Texto del encabezado del menú. Si está vacío (`header_label: ""`), no se muestra.
  - **precision**: Número de decimales del valor.
  - **columns**: Número de columnas del menú. Predeterminado: `1`.
  - **sensors**: Lista de sensores que se muestran en el menú. Cada elemento requiere un `id` y admite un `name` opcional.

## Ejemplo de estilos
```css
.libre-monitor-widget {}
.libre-monitor-widget .widget-container {}
.libre-monitor-widget .widget-container .label {}
.libre-monitor-widget .widget-container .label.alt {}
.libre-monitor-widget .widget-container .icon {}

.libre-menu {}
.libre-menu .header {}
.libre-menu .sensor-item {}
.libre-menu .sensor-name {}
.libre-menu .sensor-value {}
```

<a id="ejemplo-de-estilos-for-libre-hardware-monitor-menu"></a>
## Ejemplo de estilos para el menú de Libre Hardware Monitor
```css
.libre-menu {
    background-color:rgba(17, 17, 27, 0.9);
}
.libre-menu .header {
    font-size: 18px;
    font-weight: 600;
    color: #cdd6f4;
    font-family: "Segoe UI";
    padding: 20px 0 10px 0;
    margin: 0 40px;
}
.libre-menu .sensor-item {
    background-color:rgba(255, 255, 255, 0.01);
    padding: 0px 8px;
    border-radius: 6px;
    border: 1px solid rgba(255, 255, 255, 0.05);
}
.libre-menu .sensor-item:hover {
    background-color:rgba(255, 255, 255, 0.05);
}
.libre-menu .sensor-name {
    font-size: 12px;
    font-weight: 600;
    font-family: "Segoe UI";
    color: rgba(255, 255, 255, 0.5);
}
.libre-menu .sensor-value {
    font-size: 12px;
    font-family: "Segoe UI";
    font-weight: 600;
    color: rgb(255, 255, 255);
    min-width: 60px;
}
```
