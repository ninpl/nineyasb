# Opciones del widget: Tiempo de Open-Meteo

Consulta la previsión meteorológica de Open-Meteo.

| Opción | Tipo | Predeterminado | Descripción |
| ------------------ | ------- | ---------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `label`            | string  | `'{icon}'`                                                                         | Formato de la etiqueta. Admite marcadores como `{temp}`, `{icon}` y otros. |
| `label_alt`        | string  | `'{temp}'`                                                                         | Formato alternativo de la etiqueta meteorológica.                                            |
| `class_name`       | string  | `""`                                                                               | Clase CSS adicional del widget.                                                       |
| `tooltip`          | boolean | `true`                                                                             | Muestra información emergente con las temperaturas mínima y máxima.                                    |
| `update_interval`  | integer | `3600`                                                                             | Intervalo de actualización en segundos, entre 60 y 36000000.            |
| `hide_decimal`     | boolean | `false`                                                                            | Oculta la parte decimal de la temperatura.                                            |
| `units`            | string  | `'metric'`                                                                         | Unidades: `'metric'` o `'imperial'`.                              |
| `forecast_days`    | integer | `7`                                                                                | Número de días de previsión, entre 1 y 14.            |
| `icons`            | dict    | [Ver más abajo](#icons)                                                        | Diccionario de iconos para las distintas condiciones meteorológicas.                                         |
| `keybindings`      | list    | `[]`                                                                               | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                                             |
| `callbacks`        | dict    | [Ver más abajo](#callbacks) | Acciones asociadas a los eventos del ratón en el widget.                                               |
| `weather_card`     | dict    | [Ver más abajo](#advanced-configuration)                                               | Ajustes de la tarjeta meteorológica emergente.                                               |

> **Nota:** Este widget usa la [API gratuita de Open-Meteo](https://open-meteo.com/); **no requiere una clave de API**. La ubicación se establece con la búsqueda integrada que aparece al abrir la tarjeta por primera vez.

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "do_nothing"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_label`: alterna entre `label` y `label_alt`.
- `toggle_card`: abre o cierra la tarjeta meteorológica.
- `update_label`: actualiza la etiqueta ahora.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="label-placeholders"></a>
## Marcadores de etiquetas

| Placeholder                   | Descripción |
| ----------------------------- | ----------------------------------------------------------------- |
| `{temp}`                      | Temperatura actual                                               |
| `{feelslike}`                 | Sensación térmica                                            |
| `{min_temp}`                  | Temperatura mínima de hoy                                       |
| `{max_temp}`                  | Temperatura máxima de hoy                                       |
| `{humidity}`                  | Humedad relativa actual                                         |
| `{pressure}`                  | Presión actual en hPa                                           |
| `{precipitation}`             | Precipitación actual en mm                                       |
| `{precipitation_probability}` | Probabilidad máxima de precipitación de hoy                             |
| `{wind}`                      | Velocidad actual del viento                                                |
| `{wind_dir}`                  | Dirección del viento en grados                                 |
| `{cloud}`                     | Porcentaje de nubosidad                                    |
| `{uv}`                        | Índice UV máximo de hoy                                              |
| `{location}`                  | Nombre de la ubicación seleccionada                                            |
| `{condition_text}`            | Descripción del tiempo (por ejemplo, «cielo despejado» o «lluvia moderada») |
| `{icon}`                      | Icono de la condición meteorológica                      |
| `{is_day}`                    | «Día» o «Noche»                                                  |

## Iconos

Asignación predeterminada de iconos (glifos Nerd Font):

| Icon Key            | Predeterminado | Weather Conditions                            |
| ------------------- | -------------- | --------------------------------------------- |
| `sunnyDay`          | `\ue30d`       | Clear sky (day)                               |
| `clearNight`        | `\ue32b`       | Clear sky (night)                             |
| `cloudyDay`         | `\ue312`       | Mainly clear, Partly cloudy, Overcast (day)   |
| `cloudyNight`       | `\ue311`       | Mainly clear, Partly cloudy, Overcast (night) |
| `drizzleDay`        | `\udb81\ude7e` | Light/Moderate/Dense drizzle (day)            |
| `drizzleNight`      | `\udb81\ude7e` | Light/Moderate/Dense drizzle (night)          |
| `rainyDay`          | `\udb81\ude7e` | Rain, Rain showers (day)                      |
| `rainyNight`        | `\udb81\ude7e` | Rain, Rain showers (night)                    |
| `snowyDay`          | `\udb81\udd98` | Snow, Snow showers (day)                      |
| `snowyNight`        | `\udb81\udd98` | Snow, Snow showers (night)                    |
| `foggyDay`          | `\ue303`       | Fog, Rime fog (day)                           |
| `foggyNight`        | `\ue346`       | Fog, Rime fog (night)                         |
| `thunderstormDay`   | `\ue30f`       | Thunderstorm (day)                            |
| `thunderstormNight` | `\ue338`       | Thunderstorm (night)                          |
| `default`           | `\uebaa`       | Unknown/fallback                              |

## Iconos personalizados para el menú emergente

Puedes usar iconos PNG o SVG personalizados en la tarjeta meteorológica y la previsión por horas. Antes de usar los SVG predeterminados, el widget busca iconos personalizados en la carpeta de configuración.

Para usar iconos personalizados, coloca los archivos en:
`C:/Users/{username}/.config/yasb/icons/openmeteo/`

Los nombres deben coincidir con las siguientes claves y llevar la extensión `.png` o `.svg`:

*   `sunnyDay`, `clearNight`
*   `cloudyDay`, `cloudyNight`
*   `foggyDay`, `foggyNight`
*   `drizzleDay`, `drizzleNight`
*   `rainyDay`, `rainyNight`
*   `snowyDay`, `snowyNight`
*   `thunderstormDay`, `thunderstormNight`
*   `default`

Por ejemplo, `sunnyDay.png` o `sunnyDay.svg` reemplazará el icono predeterminado para cielos despejados.

> **Nota:** Los iconos personalizados se guardan en la memoria caché. Si añades o modificas archivos, tendrás que **reiniciar YASB** para aplicar los cambios.

## Configuración mínima

```yaml
open_meteo:
  type: "yasb.open_meteo.OpenMeteoWidget"
  options:
    label: "<span>{icon}</span> {temp}"
    label_alt: "{location}: mín. {min_temp}, máx. {max_temp}, humedad {humidity}"
    tooltip: true
    update_interval: 600
    hide_decimal: true
    units: "metric"
    forecast_days: 7
    callbacks:
      on_left: "toggle_card"
      on_middle: "do_nothing"
      on_right: "toggle_label"
```

<a id="advanced-configuration"></a>
## Configuración avanzada

```yaml
open_meteo:
  type: "yasb.open_meteo.OpenMeteoWidget"
  options:
    label: "<span>{icon}</span> {temp}"
    label_alt: "{location}: mín. {min_temp}, máx. {max_temp}, humedad {humidity}"
    tooltip: true
    update_interval: 600
    hide_decimal: true
    units: "metric"
    forecast_days: 7
    callbacks:
      on_left: "toggle_card"
      on_middle: "do_nothing"
      on_right: "toggle_label"
    icons:
      sunnyDay: "\ue30d"
      clearNight: "\ue32b"
      cloudyDay: "\ue312"
      cloudyNight: "\ue311"
      drizzleDay: "\udb81\ude7e"
      drizzleNight: "\udb81\ude7e"
      rainyDay: "\ue308"
      rainyNight: "\ue333"
      snowyDay: "\ue30a"
      snowyNight: "\ue335"
      foggyDay: "\ue303"
      foggyNight: "\ue346"
      thunderstormDay: "\ue30f"
      thunderstormNight: "\ue338"
      default: "\uebaa"
    weather_card:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
      alignment: "right"
      direction: "down"
      icon_size: 48
      show_hourly_forecast: true
      time_format: "24h"
      hourly_point_spacing: 76
      hourly_icon_size: 24
      icon_smoothing: true
      temp_line_width: 2
      current_line_color: "#8EAEE8"
      current_line_width: 1
      current_line_style: "dot"
      hourly_gradient:
        enabled: false
        top_color: "#8EAEE8"
        bottom_color: "#2A3E68"
      hourly_forecast_buttons:
        enabled: true
        default_view: "temperature"
        temperature_icon: "\udb81\udd99"
        rain_icon: "\udb81\udd96"
        snow_icon: "\udb81\udd98"
      weather_animation:
        enabled: false
        snow_overrides_rain: true
        temp_line_animation_style: both
        rain_effect_intensity: 1.0
        snow_effect_intensity: 1.0
        scale_with_chance: true
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Formato de texto de la etiqueta meteorológica. Consulta [Marcadores de etiqueta](#label-placeholders) para ver los marcadores disponibles.
- **label_alt:** Formato alternativo de la etiqueta meteorológica. Se activa mediante la acción `toggle_label`.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **update_interval:** Intervalo de actualización de los datos meteorológicos, en segundos. Debe estar entre 60 y 36 000 000.
- **hide_decimal:** Indica si se oculta la parte decimal de la temperatura.
- **tooltip:** Indica si se muestra una ayuda emergente con las temperaturas mínima y máxima y la información sobre precipitaciones.
- **units:** Unidades de los datos meteorológicos: `metric` (°C, km/h) o `imperial` (°F, mph).
- **forecast_days:** Número de días que se obtienen de la API de Open-Meteo y se muestran en la previsión emergente. Debe estar entre `1` y `14`. El valor predeterminado es `7`.
- **icons:** Diccionario de iconos para las distintas condiciones meteorológicas. Las claves corresponden a los códigos meteorológicos WMO. Consulta [Iconos](#icons) para ver la lista completa.
- **weather_card:** Configuración de la tarjeta meteorológica emergente.
  - **blur:** Activa el efecto de desenfoque de la tarjeta.
  - **round_corners:** Activa las esquinas redondeadas de la tarjeta.
  - **round_corners_type:** Tipo de esquinas de la tarjeta: `normal` o `small`. El valor predeterminado es `normal`.
  - **border_color:** Color del borde de la tarjeta: `None`, `System` o un color hexadecimal como `#ff0000`.
  - **alignment:** Alineación de la tarjeta: `left`, `center` o `right`.
  - **direction:** Dirección de apertura de la tarjeta: `up` o `down`.
  - **offset_top:** Desplazamiento desde la parte superior del widget, en píxeles.
  - **offset_left:** Desplazamiento desde el lado izquierdo del widget, en píxeles.
  - **icon_size:** Tamaño del icono meteorológico, en píxeles.
  - **show_hourly_forecast:** Indica si se muestra la previsión por horas en la tarjeta. Usa `false` para ocultarla.
  - **time_format:** Formato de hora de la tarjeta: `12h` o `24h`.
  - **hourly_point_spacing:** Separación entre los puntos de la curva horaria.
  - **hourly_icon_size:** Tamaño de los iconos horarios (8–64). Se recomiendan 16, 32 o 64 para obtener mejor calidad.
  - **icon_smoothing:** Indica si se suavizan los iconos de la vista horaria.
  - **temp_line_width:** Grosor de la línea de temperatura (0–10). Usa `0` para ocultarla.
  - **current_line_color:** Color of el current hour line.
  - **current_line_width:** Width of el current hour line (0-10). Setting this to `0` will hide it.
  - **current_line_style:** Style of el current hour line. Possible values son `solid`, `dash`, `dot`, `dashDot`, `dashDotDot`.
  - **hourly_gradient:** Configuration para el gradient effect under el hourly line.
    - **enabled:** Si se debe activar el gradient effect under el hourly line.
    - **top_color:** Top color of el gradient.
    - **bottom_color:** Bottom color of el gradient.
  - **hourly_forecast_buttons:** Configuration para el data type toggle buttons in el hourly forecast view.
    - **enabled:** Si se debe mostrar el toggle buttons.
    - **default_view:** Which data type to show by default. Options: `"temperature"` (default), `"rain"`, o `"snow"`.
    - **temperature_icon:** Icon para el temperature button.
    - **rain_icon:** Icon para el rain chance button.
    - **snow_icon:** Icon para el snow chance button.
  - **weather_animation:** Configuration para el weather animation effects.
    - **enabled:** Si se debe activar rain/snow animation effects.
    - **snow_overrides_rain:** Whether to override el rain animation con el snow animation (if overlapping).
    - **temp_line_animation_style:** Which animation style to use para el temperature line. Options: `rain`, `snow`, `both`, o `none`.
    - **rain_effect_intensity:** Intensity of el rain animation. (0.01 - 10.0, Default: 1.0)
    - **snow_effect_intensity:** Intensity of el snow animation. (0.01 - 10.0, Default: 1.0)
    - **scale_with_chance:** Whether to scale el animation intensity con el chance of rain/snow.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

## Configuración de la ubicación

La primera vez que abras la tarjeta meteorológica (al hacer clic en el widget), aparecerá un diálogo para buscar una ubicación:

1. Escribe el nombre de una ciudad (mínimo 3 caracteres).
2. Aparecerá una lista desplegable de ubicaciones coincidentes.
3. Haz clic en una ubicación para seleccionarla.
4. El widget guardará la ubicación y empezará a obtener los datos meteorológicos.

La ubicación se guarda en `%LOCALAPPDATA%/YASB/weather.json`. Cada instancia del widget en una pantalla distinta tiene su propia entrada, por lo que puedes asignar ubicaciones diferentes a cada monitor.

Para cambiar la ubicación, haz clic en el **nombre de la ubicación o la temperatura actual** que aparece en la parte superior de la tarjeta. El widget se reiniciará y volverá a mostrar el diálogo de búsqueda.

## Tarjeta de previsión

La tarjeta meteorológica muestra:

- **Condiciones actuales**: ubicación, temperatura, sensación térmica, humedad, presión, nubosidad, viento, precipitación e índice UV.
- **Previsión diaria**: nombre del día, icono meteorológico y temperaturas mínima y máxima para cada día (de 1 a 14 días, según `forecast_days`).
- **Gráfico por horas** (si `show_hourly_forecast` está activado): curva de temperatura, selector de lluvia o nieve, iconos meteorológicos y velocidad del viento.
Al hacer clic en un día de la previsión, el gráfico por horas muestra los datos de ese día.

## Ejemplo de estilos

```css
.open-meteo-widget {}
.open-meteo-widget .widget-container {}
.open-meteo-widget .label {}
.open-meteo-widget .label.alt {}
.open-meteo-widget .icon {}

/* Individual weather icons */
.open-meteo-widget .icon.sunnyDay {}
.open-meteo-widget .icon.clearNight {}
.open-meteo-widget .icon.cloudyDay {}
.open-meteo-widget .icon.cloudyNight {}
.open-meteo-widget .icon.drizzleDay {}
.open-meteo-widget .icon.drizzleNight {}
.open-meteo-widget .icon.rainyDay {}
.open-meteo-widget .icon.rainyNight {}
.open-meteo-widget .icon.snowyDay {}
.open-meteo-widget .icon.snowyNight {}
.open-meteo-widget .icon.foggyDay {}
.open-meteo-widget .icon.foggyNight {}
.open-meteo-widget .icon.thunderstormDay {}
.open-meteo-widget .icon.thunderstormNight {}
.open-meteo-widget .icon.default {}

/* Weather card style */
.open-meteo-widget {
	padding: 0 6px;
}
.open-meteo-widget .icon {
	font-size: 18px;
	color: rgba(255, 255, 255, 0.8);
}
.open-meteo-widget .label {
	font-size: 13px;
	font-family: "Segoe UI";
	font-weight: 400;
	color: rgba(255, 255, 255, 0.8);
	padding-left: 4px;
}
.open-meteo-card {
	background-color: rgba(27, 26, 26, 0.5);
    min-width: 500px;
}
.open-meteo-card-today .label {
	font-size: 13px;
	font-family: "Segoe UI";
	font-weight: 400;
	color: rgb(163, 163, 163);
}
.open-meteo-card-today .label.location {
	font-size: 32px;
	font-weight: 700;
	font-family: "Segoe UI";
	color: rgb(255, 255, 255);
}
.open-meteo-card-today .label.sunrisesunset {
	font-size: 18px;
	font-family: "Segoe UI";
	font-weight: 600;
	color: rgb(201, 204, 159);
}
.open-meteo-card-today .label.sunrisesunset-icon {
	font-size: 18px;
	color: rgb(201, 204, 159);
	font-family: "JetBrainsMono NFP";
}
.open-meteo-card-day {
	border: 1px solid rgba(255, 255, 255, 0.1);
	border-radius: 8px;
	background-color: rgba(0, 0, 0, 0);
	padding: 4px;
	min-width: 70px;
}
.open-meteo-card-day .day-name {
	font-family: "Segoe UI";
	color: rgba(255, 255, 255, 0.6);
	font-size: 12px;
	font-weight: 600;
}
.open-meteo-card-day .day-temp-max {
	font-family: "Segoe UI";
	font-weight: 700;
	font-size: 16px;
	color: rgb(255, 255, 255);
}
.open-meteo-card-day .day-temp-min {
	font-family: "Segoe UI";
	color: rgb(255, 255, 255);
	font-weight: 400;
	font-size: 13px;
}
.open-meteo-card-day.active {
	background-color: rgba(255, 255, 255, 0.05);
	border: 1px solid rgba(255, 255, 255, 0.08);
}
.open-meteo-card-day:hover {
	background-color: rgba(255, 255, 255, 0.04);
}
.open-meteo-card .hourly-container {
	border: none;
	background-color: transparent;
	min-height: 120px;
}
.open-meteo-card .hourly-data {
	font-size: 11px;
	font-weight: 700;
	font-family: "Segoe UI";
}
.open-meteo-card .hourly-data.temperature {
	background-color: #c9be48;
}
.open-meteo-card .hourly-data.rain {
	background-color: #4a90e2;
}
.open-meteo-card .hourly-data.snow {
	background-color: #a0c4ff;
}
.open-meteo-card .hourly-data .hourly-rain-animation {
	color: rgba(150, 200, 255, 40);
	background-color: rgba(0, 0, 0, 0);
}
.open-meteo-card .hourly-data .hourly-snow-animation {
	color: rgba(255, 255, 255, 150);
	background-color: rgba(0, 0, 0, 0);
}
.open-meteo-card .hourly-data-buttons {
	margin-top: 11px;
	margin-left: 11px;
}
.open-meteo-card .hourly-data-button {
	border-radius: 4px;
	min-height: 24px;
	min-width: 24px;
	max-width: 24px;
	max-height: 24px;
	font-size: 14px;
	color: rgba(255, 255, 255, 0.3);
	border: 1px solid transparent;
}
.open-meteo-card .hourly-data-button.active {
	color: #fff;
	background-color: rgba(255, 255, 255, 0.1);
	border: 1px solid rgba(255, 255, 255, 0.1);
}
.open-meteo-card .search-head {
	font-size: 18px;
	font-family: "Segoe UI";
	font-weight: 600;
	color: rgba(255, 255, 255, 0.9);
}
.open-meteo-card .search-description {
	font-size: 14px;
	font-family: "Segoe UI";
	font-weight: 400;
	color: rgba(255, 255, 255, 0.7);
	padding-bottom: 8px;
}
.open-meteo-card .no-data-icon {
	font-size: 88px;
}
.open-meteo-card .no-data-text {
	font-size: 16px;
	font-family: "Segoe UI";
	font-weight: 400;
}
/* search dialog */
.open-meteo-card .search-input {
	padding: 8px 12px;
	border: 1px solid #5e6070;
	border-radius: 6px;
	background-color: rgba(17, 17, 27, 0.1);
	color: #cdd6f4;
	font-family: "Segoe UI";
	font-size: 14px;
}
.open-meteo-card .search-input:focus {
	border: 1px solid #89b4fa;
	background-color: rgba(17, 17, 27, 0.2);
}
.open-meteo-card .search-results {
	border: 1px solid #45475a00;
	border-radius: 6px;
	background-color: rgba(0, 0, 0, 0);
	color: #cbced8;
	font-size: 13px;
	font-family: "Segoe UI";
}
.open-meteo-card .search-results::item {
	padding: 6px;
}
.open-meteo-card .search-results::item:hover {
	background-color: rgba(255, 255, 255, 0.05);
}
```

## Vista previa del widget
![Open Meteo YASB Widget](../assets/28a7c57d-7641-41dc-80f8-6fb0147aea62.png)
