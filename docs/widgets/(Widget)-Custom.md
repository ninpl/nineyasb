# Configuración del widget: Personalizado

Permite crear widgets personalizados.

| Opción | Tipo | Predeterminado | Descripción |
|-----------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`         | string  | Required                                | Plantilla de texto para los datos; por ejemplo, `"{data}"`. |
| `label_alt`     | string  | `""`    | Plantilla alternativa de texto. |
| `label_max_length`          | int     | `None`                                                                     | Longitud máxima de la etiqueta. |
| `label_placeholder` | string  | `"Loading..."`                                                          | Texto provisional que se muestra cuando los datos no están disponibles. |
| `tooltip`       | boolean | `false`                                                                | Si se debe mostrar el tooltip al pasar el cursor. |
| `tooltip_label` | string  | `None`                                                                 | Plantilla personalizada para la ayuda emergente. Si no se especifica, muestra los datos sin formato. |
| `class_name`    | string  | Required                                                      | El nombre de clase CSS del widget. |
| `exec_options`  | dict    | [Ver más abajo](#exec-options) | Opciones de ejecución del widget personalizado. |
| `keybindings`   | list    | `[]`                                                                   | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks`     | dict    | [Ver más abajo](#callbacks) | Acciones asociadas a eventos del ratón. |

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
- `exec_custom`: ejecuta ahora el comando definido en `exec_options`.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="exec-options"></a>
## Opciones de ejecución

La opción `exec_options` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
exec_options:
  run_cmd: null
  run_once: false
  run_interval: 120000
  return_format: "json"
  hide_empty: false
  use_shell: true
  encoding: null
```

## Ejemplo de configuración to get IP Address

```yaml
ip_info:
  type: "yasb.custom.CustomWidget"
  options:
    label: "<span>\udb81\udd9f</span> {data[ip]}"
    label_alt: "<span>\uf450</span> {data[city]} {data[region]}, {data[country]}"
    class_name: "ip-info-widget"
    tooltip: true
    tooltip_label: "IP: {data[ip]}\nCity: {data[city]}\nRegion: {data[region]}\nCountry: {data[country]}"
    exec_options:
      run_cmd: "curl.exe https://ipinfo.io"
      run_interval: 120000  # every 2 minutes
      return_format: "json"
      hide_empty: false
    callbacks:
      on_left: "toggle_label"
      on_middle: "exec cmd /c ncpa.cpl" # open network settings
      on_right: "exec cmd /c start https://ipinfo.io/{data[ip]} " # open ipinfo in browser
```

## Ejemplo de configuración to get Nvidia Temp.

```yaml
nvidia_temp:
  type: "yasb.custom.CustomWidget"
  options:
    label: "{data}<span>\udb81\udd04</span>"
    label_alt: "{data}"
    class_name: "system-widget"
    exec_options:
      run_cmd: "powershell nvidia-smi --query-gpu=temperature.gpu --format=csv,noheader"
      run_interval: 10000 # run every 10 sec
      return_format: "string"
      hide_empty: false
```

## Ejemplo de configuración to weather data

```yaml
weather:
  type: "yasb.custom.CustomWidget"
  options:
    label: "London {data[current][temperature_2m]}{data[current_units][temperature_2m]}"
    class_name: "custom-widget"
    exec_options:
      run_cmd: "curl.exe http://api.open-meteo.com/v1/forecast?latitude=51.5074&longitude=-0.1278&current=temperature_2m&timezone=auto"
      run_interval: 1800000 # run every 30 min
      return_format: "json"
      hide_empty: false
      use_shell: false
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label**: (Obligatorio) Plantilla de formato del texto.
- **label_alt**: Plantilla alternativa de texto. El valor predeterminado es `""`.
- **label_placeholder**: Texto provisional que se muestra mientras los datos no están disponibles. El valor predeterminado es `"Loading..."`.
- **label_max_length**: Longitud máxima de la etiqueta. El valor mínimo es 1. El valor predeterminado es `None`.
- **tooltip**: Indica si se muestra una ayuda emergente al pasar el cursor. El valor predeterminado es `false`.
- **tooltip_label**: Plantilla personalizada para la ayuda emergente. Usa `{data}` para insertar la salida del comando. Si no se especifica, muestra la representación sin procesar (JSON para diccionarios o texto para otros valores).
- **class_name**: (Obligatorio) Nombre de clase CSS del widget.
- **exec_options**: Diccionario que define las opciones de ejecución:
  - **run_cmd**: Comando o ruta del ejecutable. Usa comillas para las rutas o argumentos que contengan espacios. Por ejemplo: `run_cmd: '"C:\Program Files\Tool\tool.exe" --json'`. El valor predeterminado es `None`.
  - **run_once**: Valor booleano. Si es `true`, el comando se ejecuta una sola vez al inicio y se desactiva el temporizador de repetición. Predeterminado: `false`.
  - **run_interval**: Intervalo de repetición en milisegundos. Debe ser `0` o superior. Predeterminado: `120000` (2 minutos).
  - **return_format**: Formato esperado de la salida: `"json"` o `"string"`. Predeterminado: `"json"`.
  - **hide_empty**: Valor booleano. Si es `true`, el widget se oculta cuando la salida está vacía o no se puede analizar. Predeterminado: `false`.
  - **use_shell**: Valor booleano. Indica si el comando se ejecuta dentro del intérprete de comandos del sistema. Predeterminado: `true`.
  - **encoding**: Codificación de caracteres personalizada para interpretar la salida (por ejemplo, `utf-8` o `cp1252`). Predeterminado: `None`.
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

## Ejemplo de estilos
```css
.custom-widget {}
.custom-widget .widget-container {}
.custom-widget .widget-container .label {}
.custom-widget .widget-container .label.alt {}
.custom-widget .widget-container .icon {}
```
