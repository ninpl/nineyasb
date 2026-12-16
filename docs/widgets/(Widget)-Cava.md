# Configuración del widget: Cava

> **Nota:** Este widget requiere `cava` 0.10.4 o posterior. Instala el MSI más reciente desde la [página de versiones de Cava](https://github.com/karlstav/cava/releases) y asegúrate de que `cava` esté en `PATH`. Después, cierra YASB por completo y vuelve a iniciarlo para que detecte las nuevas variables de entorno. Si sigue sin funcionar, reinicia el equipo.

Muestra un visualizador de audio Cava.

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `class_name` | string | "" | Clases CSS adicionales del contenedor del widget. |
| `source` | string | "auto" | Dispositivo de entrada de audio. Usa `"auto"` para el dispositivo predeterminado o indica el nombre de un dispositivo concreto. Requiere Cava 0.10.4 o posterior con selección de dispositivo. |
| `bar_height` | integer | 20 | Altura de las barras en píxeles. |
| `min_bar_height` | integer | 1 | Altura mínima de las barras en píxeles. |
| `bars_number` | integer | 10 | Cantidad de barras (0–512). Con `0`, se ajusta automáticamente. |
| `output_bit_format` | string | "16bit" | Formato de bits: `8bit` (0–255) o `16bit` (0–65530). |
| `orientation` | string | `"bottom"` | Orientación visual de la barra: `"top"` o `"bottom"`. |
| `bar_spacing` | integer | 1 | Espacio entre las barras. |
| `bar_width` | integer | 3 | Ancho de las barras, expresado en caracteres. |
| `sleep_timer` | integer | 0 | Tiempo en segundos sin entrada antes de que Cava entre en reposo. Usa `0` para desactivarlo. |
| `sensitivity` | integer | 100 | Sensibilidad manual en porcentaje. `200` duplica la altura. |
| `lower_cutoff_freq` | integer | 50 | Frecuencia de corte inferior de las barras más bajas. |
| `higher_cutoff_freq` | integer | 10000 | Frecuencia de corte superior de las barras más altas. |
| `framerate` | integer | 60 | Solo admite valores no negativos. |
| `noise_reduction` | integer | 77 | Reducción de ruido (0–100). Un valor alto suaviza más la visualización, pero la ralentiza; uno bajo la hace más rápida y ruidosa. |
| `channels` | string | "stereo" | Canales visualizados: `stereo` o `mono`. |
| `mono_option` | string | "average" | Canal que se usa como entrada en modo mono: `left`, `right` o `average`. |
| `reverse` | integer | 0 | Usa `1` para mostrar las frecuencias en orden inverso. |
| `waveform` | integer | 0 | Muestra la forma de onda en lugar del espectro de frecuencias (`1` activa la opción; `0` la desactiva). |
| `monstercat` | integer | 1 | Activa o desactiva el suavizado «Monstercat», con o sin «waves». Usa `0` para desactivarlo. |
| `waves` | integer | 0 | Relacionado con Monstercat (`1` activa la opción; `0` la desactiva). |
| `foreground` | string | "#ffffff" | Color del primer plano en formato hexadecimal. |
| `gradient` | integer | 1 | Modo de degradado (`1` activado; `0` desactivado). |
| `gradient_color_1` | string | `None` | Primer color del degradado en formato hexadecimal. No tiene valor predeterminado. |
| `gradient_color_2` | string | `None` | Segundo color del degradado en formato hexadecimal. No tiene valor predeterminado. |
| `gradient_color_3` | string | `None` | Tercer color del degradado en formato hexadecimal. No tiene valor predeterminado. |
| `hide_empty` | boolean | false | Oculta el widget cuando no se reproduce audio. Requiere activar `sleep_timer`. |
| `bar_type`         | string  | `bars`  | Tipo de visualización: `bars`, `bars_mirrored`, `waves` o `waves_mirrored`. |
| `edge_fade` | integer o array | 0 | Aplica un fundido en los bordes, en píxeles. Acepta un entero para ambos lados o una lista `[left, right]` para configurarlos por separado. Usa `0` para desactivarlo. **Nota:** si se aplica a ambos lados, cada fundido ocupa como máximo la mitad del ancho del widget; si solo se aplica a uno, puede ocupar todo el ancho. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md) |
| `callbacks`         | dict    | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el widget. |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "do_nothing"
  on_middle: "do_nothing"
  on_right: "reload_cava"
```

Acciones disponibles:

- `reload_cava`: detiene y vuelve a iniciar Cava.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
  cava:
    type: "yasb.cava.CavaWidget"
    options:
      bar_height: 12
      min_bar_height: 0
      gradient: 1
      foreground: "#89b4fa"
      gradient_color_1: '#74c7ec'
      gradient_color_2: '#89b4fa'
      gradient_color_3: '#cba6f7'
      bars_number: 8
      bar_spacing: 2
      bar_width: 4
      bar_type: "bars"
      framerate: 60
      hide_empty: true
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **class_name**: Clases CSS adicionales del contenedor del widget.. (optional)
- **source**: Dispositivo de entrada de audio. Usa `"auto"` (predeterminado) para emplear el dispositivo predeterminado del sistema, o indica el nombre de un dispositivo concreto. Resulta útil si hay varias salidas de audio y quieres visualizar una en particular. Requiere Cava 0.10.4 o posterior con selección de dispositivo.
- **bar_height**: Altura de las barras en píxeles..
- **min_bar_height**: Altura mínima de las barras en píxeles..
- **bars_number**: Número de barras que se muestran. Puede estar entre 0 y 512. El valor 0 selecciona el modo automático.
- **output_bit_format**: Formato de bits: `8bit` (0–255) o `16bit` (0–65530)..
- **orientation**: Orientación de las barras: `top` (crecen hacia abajo) o `bottom` (crecen hacia arriba). El valor predeterminado es `bottom`.
- **bar_spacing**: Espacio entre las barras. in number of characters.
- **bar_width**: Ancho de las barras, expresado en caracteres..
- **sleep_timer**: Tiempo en segundos sin entrada antes de que Cava entre en reposo. Usa `0` para desactivarlo..
- **sensitivity**: Sensibilidad manual en porcentaje. `200` duplica la altura..
- **lower_cutoff_freq**: Frecuencia de corte inferior de las barras más bajas..
- **higher_cutoff_freq**: Frecuencia de corte superior de las barras más altas..
- **framerate**: Solo admite valores no negativos..
- **noise_reduction**: Reducción de ruido (0–100). Un valor alto suaviza más la visualización, pero la ralentiza; uno bajo la hace más rápida y ruidosa..
- **channels**: Canales visualizados: `stereo` o `mono`..
- **mono_option**: Canal que se usa como entrada en modo mono: `left`, `right` o `average`..
- **reverse**: Usa `1` para mostrar las frecuencias en orden inverso..
- **waveform**: Muestra la forma de onda en lugar del espectro de frecuencias (`1` activa la opción; `0` la desactiva)..
- **monstercat**: Activa o desactiva el suavizado «Monstercat» (mezcla espacial de barras), con o sin ondas. Usa `0` para desactivarlo.
- **waves**: Relacionado con Monstercat (`1` activa la opción; `0` la desactiva)..
- **foreground**: Color del primer plano en formato hexadecimal..
- **gradient**: Modo de degradado (`1` activado; `0` desactivado)..
- **gradient_color_1**: Primer color del degradado en formato hexadecimal (opcional).
- **gradient_color_2**: Segundo color del degradado en formato hexadecimal (opcional).
- **gradient_color_3**: Tercer color del degradado en formato hexadecimal (opcional).
- **hide_empty**: Oculta el widget cuando no se reproduce audio. Requiere activar `sleep_timer`..
- **bar_type**: Tipo de visualización: `bars`, `bars_mirrored`, `waves` o `waves_mirrored`.
- **edge_fade**: Aplica un fundido en los bordes para crear una transición suave. Se puede configurar de dos formas:
  - **Valor único** (por ejemplo, `15`): aplica el mismo ancho de fundido a los bordes izquierdo y derecho.
  - **Formato de lista** (por ejemplo, `[10, 20]`): aplica un ancho distinto a cada borde; el primer valor corresponde al izquierdo y el segundo al derecho.
  - Usa `0` o `[0, 0]` para desactivar el fundido. **Importante:** si se aplica a ambos lados, el ancho de cada fundido se limita automáticamente a la mitad del widget para evitar que se solapen. Si solo se aplica a un lado (por ejemplo, `[180, 0]`), puede abarcar todo el ancho del widget.
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

> **Nota:** `waves` y `waves_mirrored` ignoran la opción `bar_spacing`.

<a id="allowed-callbacks"></a>
### Acciones admitidas:
```
"reload_cava"
"do_nothing"
```



More information en this option es documented in el [example config file](https://github.com/karlstav/cava/blob/master/example_files/config)

## Estilos
```css
.cava-widget {
    padding: 0;
    margin: 0;
}
.cava-widget .widget-container {}
```
