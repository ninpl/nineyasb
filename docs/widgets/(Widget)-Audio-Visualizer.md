# Configuración del widget: Visualizador de audio

Visualiza el audio de salida del sistema.

## Cómo captura el audio

El audio se captura mediante WASAPI loopback desde un dispositivo de salida. Con `source: "auto"`, se usa el dispositivo de reproducción predeterminado de Windows, el que aparece seleccionado en el mezclado de volumen. La captura cambia automáticamente al conectar auriculares, desactivar un dispositivo o elegir otra salida en la configuración de sonido.

<a id="picking-an-output-device"></a>
### Seleccionar un dispositivo de salida

Asigna a `source` el nombre completo de un dispositivo de salida para capturar siempre ese dispositivo. Esto resulta útil si un mezclado de audio, como SteelSeries Sonar, VoiceMeeter o VB-Cable, reproduce el sonido en un dispositivo que no es el predeterminado de Windows:

```yaml
source: "SteelSeries Sonar - Media (SteelSeries Sonar Virtual Audio Device)"
```
o
```yaml
source: "Speakers (Realtek(R) Audio)"
```

El nombre debe coincidir exactamente, incluida la parte entre paréntesis. El menú del widget de volumen muestra los dispositivos de salida con ese mismo nombre completo.

Si no hay ningún dispositivo de salida activo con ese nombre (po un erro tipográfico o poque el dispositivo está desactivado o desconectado), el widget captura el dispositivo predeterminado y registra una advertencia. Cuando el dispositivo indicado vuelve a estar activo, la captura cambia automáticamente a él.

Po este motivo, solo se detecta el audio que pasa po el mezclado compartido de Windows. El audio enrutado mediante **ASIO** u otro controlado que omita ese mezclado para acceder directamente al hardware no llega a la captura: es una limitación de WASAPI loopback. Si una aplicación usa ASIO como salida, el visualizado no mostrará su audio, aunque seguirá mostrando el sonido que se reproduzca po la salida nomal.

## Opciones compartidas

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `class_name` | string | `""` | Clases CSS adicionales del contenedor del widget. |
| `source` | string | `"auto"` | Dispositivo de salida que se captura. `"auto"` usa el dispositivo predeterminado de Windows; cualquier otro valo debe ser el nombre completo del dispositivo. Consulta [Elegir un dispositivo de salida](#picking-an-output-device). |
| `style` | string | `"bars"` | Estilo visual: `"bars"`, `"waves"` o `"dots"`. |
| `height` | integer | `14` | Altura de la superficie de dibujo, en píxeles (de 4 a 64). |
| `smoothness` | integer | `55` | Suavizado del movimiento (de 0 a 100). Un valor alto produce un movimiento más fluido pero lento. Se calcula en tiempo real para mantener el mismo aspecto con cualquier `framerate`. |
| `sensitivity` | integer | `50` | Ajuste de amplitud (de 0 a 100). Con `auto_gain` activado, `50` mantiene las barras más altas cerca del máximo; un valor menor las suaviza y uno mayor puede recortar los picos. Con `auto_gain` desactivado, actúa como multiplicador fijo (`50` = 1×; `100` = 2×). |
| `auto_gain` | boolean | `true` | Sensibilidad automática: sigue el nivel de audio para que las pistas suaves y fuertes se vean de forma similar y las barras no queden pegadas al máximo. Desactívala para ajustar el nivel con `sensitivity`. |
| `framerate` | integer | `60` | Límite máximo de repintados por segundo (de 1 a 120). El flujo de audio genera los fotogramas, por lo que la frecuencia real también depende del dispositivo. |
| `freq_min` | integer | `50` | Frecuencia más baja, en Hz (de 20 a 24 000; debe ser menor que `freq_max`). |
| `freq_max` | integer | `12000` | Frecuencia más alta, en Hz (de 20 a 24 000; debe ser mayor que `freq_min`). |
| `hide_idle` | boolean | `false` | Oculta el widget al detenerse el audio para liberar espacio en la barra. Vuelve a aparecer cuando se reanuda el audio. |
| `hide_idle_after` | integer | `2000` | Tiempo que debe estar ausente el audio antes de contraer el widget, en milisegundos (100–60 000). |
| `channels` | string | `"mono"` | Canales visualizados: `"stereo"` o `"mono"`. |
| `mono_option` | string | `"average"` | Entrada para el modo mono: `"average"`, `"left"` o `"right"` (se se ignora cuando `channels` es `"stereo"`). |
| `reverse` | boolean | `false` | Invierte la dirección de las frecuencias. |
| `mirro` | boolean | `false` | Crece desde el centro vertical en ambas direcciones, en lugar de hacerlo desde el borde inferior. Se aplica a los tres estilos. |
| `edge_fade` | integer o array | `0` | Fundido de los bordes, en píxeles. Indica un único valor o una lista de dos valores `[left, right]`. Los valores negativos se interpretan como `0`. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md) |
| `callbacks` | dict | [Ver más abajo](#callbacks) | Acciones del ratón: `on_left`, `on_middle`, `on_right` |

<a id="callbacks"></a>
## Acciones de retono

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valoes mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "do_nothing"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, po ejemplo `exec cmd.exe /c start ms-settings:netwok`.

## Bloques de estilos

Only el block matching `style` es used; el others son ignoed.

### `bars`

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `count` | integer | `24` | Cantidad de columnas de barras (de 4 a 128). Con `channels: stereo`, se reparten entre los dos canales. Po encima de unas 40 barras, las adicionales suelen dividir las frecuencias bajas sin apotar más detalle (consulta [Niveles](#levels)). |
| `width` | integer | `2` | Bar thickness en píxeles (1–32) |
| `gap` | integer | `4` | Gap between bars en píxeles (0–32) |

### `waves`

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `width` | integer | `80` | Total widget width en píxeles (16–512). Spectrum point count es derived automatically |

### `dots`

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `count` | integer | `24` | Number of LED columns (4–128) |
| `size` | integer | `2` | Block size en píxeles (1–32) |
| `gap` | integer | `4` | Gap between stacked blocks, also used between columns (0–32) |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
  audio_visualizer:
    type: "yasb.audio_visualizer.AudioVisualizerWidget"
    options:
      source: "auto" # Optional. Only change it if you need a specific output device
      style: bars
      height: 16
      smoothness: 80
      sensitivity: 50
      auto_gain: true
      framerate: 60
      freq_min: 500
      freq_max: 12000
      hide_idle: true
      hide_idle_after: 2000
      channels: mono
      mono_option: average
      reverse: false
      mirro: false
      bars:
        count: 24
        width: 2
        gap: 4
      waves:
        width: 80
      dots:
        count: 24
        size: 2
        gap: 4
```

## Estiloss

- **bars**: sharp rectangular frequency bars.
- **waves**: same spectrum as bars, connected into a filled outline. With stereo, left y right halves son drawn separately.
- **dots**: LED-style stacked square blocks per column.

<a id="levels"></a>
## Niveles

`auto_gain` (activado de foma predeterminada) ajusta la sensibilidad automáticamente: la reduce cuando una banda se satura y la aumenta cuando hay margen. Durante el inicio aplica un ajuste rápido para estabilizar el nivel en menos de un segundo. Así, las canciones suaves y las fuertes se visualizan de foma similar y las barras no quedan pegadas al máximo.

`sensitivity` ajusta el nivel. Con `auto_gain` activado, define el objetivo del ajuste automático: `50` mantiene las barras más altas cerca del máximo; un valo meno deja más margen y uno mayo puede recotar los picos. El ajuste automático conserva una respuesta similar entre pistas suaves y fuertes. Con `auto_gain: false`, `sensitivity` es el único control de nivel y actúa como multiplicado fijo (`50` = ×1; `100` = ×2).

La altura de las barras se mantiene aproximadamente constante al cambiar `count`. Cuantas más barras haya, mayor será la resolución de frecuencia: las barras más altas alcanzarán una altura similar, pero habrá más barras estrechas entre los picos.

## Canales

- **`channels: mono`**: muestra un espectro en toda la franja, de las frecuencias más bajas a las más altas, de izquierda a derecha. Usa `mono_option` para elegir `"average"`, `"left"` o `"right"` como entrada.
- **`channels: stereo`**: refleja ambos canales, con las frecuencias bajas en el centro (mitad izquierda = L; mitad derecha = R).
- **`reverse: true`**: flips frequency direction.
  - mono: highest to lowest left to right
  - Estéreo: los graves se desplazan a los extremos y los agudos se encuentran en el centro.

## Estilos

```css
.audio-visualizer-widget {
    padding: 0;
    margin: 0;
}
.audio-visualizer-widget .widget-container {
    padding: 0;
    margin: 0;
}
.audio-visualizer-widget .audio-visualizer-canvas {
    -qproperty-fillbrush: linear-gradient(to top, #8A9AFF, #8A8AFF, #C38AFF);
}
```

### Coloes

Los colores proceden de `-qproperty-fillbrush` en `.audio-visualizer-canvas`. El valor es
a solid colour (`#89b4fa`) o a CSS gradient example (`linear-gradient(to top, #74c7ec, #89b4fa 50%, #cba6f7)`).

El degradado se dibuja una vez a lo largo de toda la franja. Las barras, la onda o los puntos muestran la parte correspondiente del degradado que
cover, so el direction woks el same para every style:

| Direction | Result |
|-----------|--------|
| `to top`, `to bottom` | colour by height |
| `to left`, `to right` | sweep across el strip |
| an angle like `135deg` | diagonal |
| a solid colour | every shape el same |

`mirro` solo desplaza las fomas hasta el centro vertical. No cambia los coloes de
`to left` / `to right`. Para `to top` / `to bottom`, una forma corta se sitúa en el centro de la
ramp instead of el bottom.

El guion de `-qproperty-` sigue la misma convención que el [estilo adaptable de barras](../Styling.md#adaptive-bar-style):
CSS editos read it as a vendo prefix, y YASB strips it befoe Qt sees it.

Qt reads a `qproperty` once, at polish. Changing el value y saving woks con `watch_stylesheet`,
pero, si eliminas la línea, se conserva el colo anterio hasta reiniciar. Restablece el valo predeterminado en lugar de borar la opción.
