# Opciones del widget: Tiempo

Muestra las condiciones meteorológicas.

| Opción | Tipo | Predeterminado | Descripción |
|-----------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`         | string  | `'{icon}'`                                                            | Formato de la etiqueta. Admite marcadores como `{temp}`, `{icon}` y otros. |
| `label_alt`     | string  | `'{temp}'`                                                            | Formato alternativo para mostrar más información meteorológica. |
| `class_name`    | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `tooltip`      | boolean | `true`                                                                  | Muestra información emergente con las temperaturas mínima y máxima.                |
| `update_interval` | integer | `3600`                                                                 | Intervalo de actualización en segundos, entre 60 y 36000000. |
| `hide_decimal`  | boolean | `false`                                                                 | Oculta la parte decimal de la temperatura. |
| `location`      | string  | `'0'`                                                                   | Ubicación de la que se consulta el tiempo. |
| `show_alerts`   | boolean | `false`                                                                 | Muestra las alertas meteorológicas. |
| `units`         | string  | `'metric'`                                                              | Unidades meteorológicas: `'metric'` o `'imperial'`. |
| `api_key`       | string  | `'0'`                                                                   | Clave de API para acceder al servicio meteorológico. |
| `icons`         | dict    | [Ver más abajo](#icons-options) | Diccionario de iconos para las distintas condiciones meteorológicas. |
| `callbacks`     | dict    | [Ver más abajo](#callbacks) | Acciones asociadas a los eventos del ratón en el widget. |
| `keybindings`   | list    | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `weather_card`  | dict    | [Ver más abajo](#advanced-configuration) | Ajustes de la tarjeta meteorológica emergente. |

> **Nota:** Para usar el widget del tiempo, obtén una clave de API gratuita en [weatherapi.com](https://www.weatherapi.com/) e introdúcela en `api_key`.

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

<a id="icons-options"></a>
## Opciones de iconos

La opción `icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
icons:
  sunnyDay: "\ue30d"
  clearNight: "\ue32b"
  cloudyDay: "\ue312"
  cloudyNight: "\ue311"
  rainyDay: "\udb81\ude7e"
  rainyNight: "\udb81\ude7e"
  snowyDay: "\udb81\udd98"
  snowyNight: "\udb81\udd98"
  blizzardDay: "\uebaa"
  blizzardNight: "\uebaa"
  foggyDay: "\ue303"
  foggyNight: "\ue346"
  thunderstormDay: "\ue30f"
  thunderstormNight: "\ue338"
  default: "\uebaa"
```

## Configuración mínima

```yaml
weather:
  type: "yasb.weather.WeatherWidget"
  options:
    label: "<span>{icon}</span> {temp}"
    label_alt: "{location}: mín. {min_temp}, máx. {max_temp}, humedad {humidity}"
    api_key: "TU_CLAVE_DE_API" # Obtén una clave gratuita en https://www.weatherapi.com/
    show_alerts: true
    tooltip: true
    update_interval: 600 # Intervalo de actualización en segundos (mínimo: 600)
    hide_decimal: true
    units: "metric" # Admite 'metric' o 'imperial'
    location: "Madrid, España" # También puedes usar ciudad, país y código postal.
    callbacks:
      on_left: "toggle_card"
      on_middle: "do_nothing"
      on_right: "toggle_label"
```

<a id="advanced-configuration"></a>
## Configuración avanzada

```yaml
weather:
  type: "yasb.weather.WeatherWidget"
  options:
    label: "<span>{icon}</span> {temp}"
    label_alt: "{location}: mín. {min_temp}, máx. {max_temp}, humedad {humidity}"
    api_key: "TU_CLAVE_DE_API" # Obtén una clave gratuita en https://www.weatherapi.com/
    show_alerts: true
    tooltip: true
    update_interval: 600 # Intervalo de actualización en segundos (mínimo: 600)
    hide_decimal: true
    units: "metric" # Can be 'metric' or 'imperial'
    location: "Los Angeles, CA, USA" # You can use "USA Los Angeles 90006" {COUNTRY CITY ZIP_CODE}, or just city.
    callbacks:
      on_left: "toggle_card"
      on_middle: "do_nothing"
      on_right: "toggle_label"
    icons:
      sunnyDay: "\ue30d"
      clearNight: "\ue32b"
      cloudyDay: "\ue312"
      cloudyNight: "\ue311"
      rainyDay: "\ue308"
      rainyNight: "\ue333"
      snowyDay: "\ue30a"
      snowyNight: "\ue335"
      blizzardDay: "\udb83\udf36"
      blizzardNight: "\udb83\udf36"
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
      icon_size: 64
      show_hourly_forecast: true # Set to False to disable hourly forecast
      time_format: "24h" # can be 12h or 24h
      hourly_point_spacing: 76
      hourly_icon_size: 32 # better to set 16, 32 or 64 for better quality
      icon_smoothing: true # should be true for smoother icon or false for sharper icon if using 16, 32 or 64 for hourly_icon_size
      temp_line_width: 2 # can be 0 to hide the temperature line
      current_line_color: "#8EAEE8"
      current_line_width: 1 # can be 0 to hide the current hour line
      current_line_style: "dot"
      hourly_gradient:
        enabled: false
        top_color: "#8EAEE8"
        bottom_color: "#2A3E68"
      hourly_forecast_buttons: # Optional hourly forecast data type toggle buttons, default disabled
        enabled: true # Set to false to hide the buttons
        default_view: "temperature" # Default view when opening the weather card. Options: "temperature", "rain", "snow"
        temperature_icon: "\udb81\udd99"
        rain_icon: "\udb81\udd96"
        snow_icon: "\udb81\udd98"
      weather_animation:
        enabled: false
        snow_overrides_rain: true
        temp_line_animation_style: both # can be "rain", "snow", "both", or "none"
        rain_effect_intensity: 1.0 # 0.01 - 10.0
        snow_effect_intensity: 1.0 # 0.01 - 10.0
        scale_with_chance: true
        enable_debug: false
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Formato de texto de la etiqueta del tiempo. Admite marcadores como `{temp}`, `{min_temp}`, `{max_temp}`, `{feelslike}`, `{location}`, `{humidity}`, `{icon}`, `{conditions}`, `{wind}`, `{wind_dir}`, `{wind_degree}`, `{pressure}`, `{precip}`, `{uv}`, `{vis}`, `{cloud}`, `{hourly_chance_of_rain}`, `{hourly_chance_of_snow}`, `{daily_chance_of_rain}` y `{daily_chance_of_snow}`.
- **label_alt:** Formato alternativo de la etiqueta del tiempo, útil para mostrar más información meteorológica.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **update_interval:** Intervalo de actualización de los datos meteorológicos, en segundos. Debe estar entre 60 y 36 000 000.
- **hide_decimal:** Indica si se oculta la parte decimal de la temperatura.
- **location:** Ubicación de la que se obtienen los datos meteorológicos. Puedes indicar, por ejemplo, `USA Los Angeles 90006` ({PAÍS CIUDAD CÓDIGO_POSTAL}) o solo una ciudad. Usa `env` para leer la variable de entorno `YASB_WEATHER_LOCATION`, o escribe la ubicación directamente en el archivo de configuración.
- **api_key:** Clave de API del servicio meteorológico. Puedes obtener una clave gratuita en `weatherapi.com`. Usa `env` para leer la variable de entorno `YASB_WEATHER_API_KEY`, o escribe la clave directamente en el archivo de configuración.
- **show_alerts:** Indica si se muestran las alertas meteorológicas.
- **tooltip:** Indica si se muestra una ayuda emergente con las temperaturas mínima y máxima y las probabilidades de precipitación. La lluvia y la nieve solo se muestran si la probabilidad es superior al 0 %.
- **units:** Unidades de los datos meteorológicos: `metric` o `imperial`.
- **icons:** Diccionario de iconos para las condiciones meteorológicas: `sunnyDay`, `clearNight`, `cloudyDay`, `cloudyNight`, `rainyDay`, `rainyNight`, `snowyDay`, `snowyNight`, `blizzardDay`, `blizzardNight`, `foggyDay`, `foggyNight`, `thunderstormDay`, `thunderstormNight` y `default`.
- **weather_card:** Configuración de visibilidad, apariencia y posición de la tarjeta meteorológica emergente.
  - **blur:** Activa el efecto de desenfoque de la tarjeta meteorológica.
  - **round_corners:** Activa las esquinas redondeadas de la tarjeta.
  - **round_corners_type:** Tipo de esquinas de la tarjeta: `normal` o `small`. Predeterminado: `normal`.
  - **border_color:** Color del borde de la tarjeta: `None`, `System` o un color hexadecimal como `#ff0000`.
  - **alignment:** Alineación de la tarjeta: `left`, `center` o `right`.
  - **direction:** Dirección de apertura de la tarjeta: `up` o `down`.
  - **offset_top:** Desplazamiento desde la parte superior del widget, en píxeles.
  - **offset_left:** Desplazamiento desde el lado izquierdo del widget, en píxeles.
  - **icon_size:** Tamaño del icono meteorológico, en píxeles.
  - **show_hourly_forecast:** Indica si se muestra la previsión por horas en la tarjeta. Usa `false` para ocultarla.
  - **time_format:** Formato de hora de la tarjeta: `12h` o `24h`.
  - **hourly_point_spacing:** Separación entre los puntos de la curva horaria.
  - **hourly_icon_size:** Tamaño de los iconos por hora. Se recomiendan 16, 32 o 64 para obtener mejor calidad. Activa el suavizado si se usa otra escala.
  - **icon_smoothing:** Indica si se suavizan los iconos de la vista por horas. Puedes usar `false` para obtener bordes más nítidos.
  - **temp_line_width:** Grosor de la línea de temperatura. Usa `0` para ocultarla.
  - **current_line_color:** Color de la línea de la hora actual.
  - **current_line_width:** Grosor de la línea de la hora actual. Usa `0` para ocultarla.
  - **current_line_style:** Estilo de la línea de la hora actual: `solid`, `dash`, `dot`, `dashDot` o `dashDotDot`.
  - **hourly_gradient:** Configuración del degradado bajo la línea de previsión por horas.
    - **enabled:** Indica si se muestran los botones. Usa `false` para ocultarlos.
    - **top_color:** Color superior del degradado.
    - **bottom_color:** Color inferior del degradado.
  - **hourly_forecast_buttons:** Configuración de los botones para cambiar el tipo de datos en la previsión por horas.
    - **enabled:** Indica si se muestran los botones. Usa `false` para ocultarlos.
    - **default_view:** Tipo de datos que se muestra al abrir la tarjeta. Opciones: `temperature` (predeterminada), `rain` o `snow`.
    - **temperature_icon:** Icono del botón de temperatura (predeterminado: `"\udb81\udd99"`).
    - **rain_icon:** Icono del botón de probabilidad de lluvia (predeterminado: `"\udb81\udd96"`).
    - **snow_icon:** Icono del botón de probabilidad de nieve (predeterminado: `"\udb81\udd98"`).
  - **weather_animation:** Configuración de las animaciones meteorológicas.
    - **enabled:** Indica si se muestran los botones. Usa `false` para ocultarlos.
    - **snow_overrides_rain:** Indica si la animación de nieve sustituye a la de lluvia cuando coinciden.
    - **temp_line_animation_style:** Estilo de animación de la línea de temperatura: `rain`, `snow`, `both` o `none`.
    - **rain_effect_intensity:** Intensidad de la animación de lluvia (0.01–10.0; predeterminado: 1.0).
    - **snow_effect_intensity:** Intensidad de la animación de nieve (0.01–10.0; predeterminado: 1.0).
    - **scale_with_chance:** Indica si la intensidad de la animación se ajusta a la probabilidad de lluvia o nieve.
    - **enable_debug:** Genera datos meteorológicos horarios ficticios para pruebas y personalización de estilos.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Mouse event callbacks. See [Callbacks](#callbacks).

## Ejemplo de estilos
```css
.weather-widget {}
.weather-widget.your_class {} /* If you are using class_name option */
.weather-widget .widget-container {}
.weather-widget .label {}
.weather-widget .label.alt {}
.weather-widget .icon {}

/* Individual weather icons */
.weather-widget .icon.sunnyDay {}
.weather-widget .icon.clearNight {}
.weather-widget .icon.cloudyDay {}
.weather-widget .icon.cloudyNight {}
.weather-widget .icon.rainyDay {}
.weather-widget .icon.rainyNight {}
.weather-widget .icon.snowyDay {}
.weather-widget .icon.snowyNight {}
.weather-widget .icon.blizzardDay {}
.weather-widget .icon.blizzardNight {}
.weather-widget .icon.foggyDay {}
.weather-widget .icon.foggyNight {}
.weather-widget .icon.thunderstormDay {}
.weather-widget .icon.thunderstormNight {}
.weather-widget .icon.default {}

/* Weather card style */
.weather-card {
    background-color: rgba(17, 17, 27, 0.5);
}
.weather-card-today {
    border: 1px solid #282936;
    border-radius: 8px;
    background-color:  rgba(17, 17, 27, 0.2);
}
.weather-card-today .label {
    font-size: 12px;
}
.weather-card-today .label.location {
    font-size: 24px;
    font-weight: 700;
}
.weather-card-today .label.alert {
    font-size: 12px;
    font-weight: 700;
    background-color: rgba(247, 199, 42, 0.05);
    border: 1px solid rgba(247, 209, 42, 0.1);
    color: rgba(196, 181, 162, 0.85);
    border-radius: 6px;
    padding: 5px 0;
}
.weather-card-day {
    border: 1px solid #45475a;
    border-radius: 8px;
    background-color:  rgba(17, 17, 27, 0.2);
}

.weather-card-day.active {
    background-color: rgba(40, 40, 60, 0.6);
    border: 1px solid rgba(50, 50, 75, 1);
}

.weather-card-day:hover {
    background-color: rgba(40, 40, 60, 0.6);
}

.weather-card-day .label {
    font-size: 12px;
}

.weather-card .hourly-container {
    border: 1px solid #282936;
    background-color: #3c5fa0;
    border-radius: 8px;
    min-height: 150px;
}

.weather-card .hourly-data {
    /* font-family: 'Segoe UI';*/
    /* color: cyan;*/ /* <- Font color */
    font-size: 12px;
    font-weight: bold;
}

.weather-card .hourly-data.temperature {
    background-color: #FAE93F; /* Temperature curve & line color */
}

.weather-card .hourly-data.rain {
    background-color: #4A90E2; /* Rain curve & line color */
}

.weather-card .hourly-data.snow {
    background-color: #A0C4FF; /* Snow curve & line color */
}

.weather-card .hourly-data .hourly-rain-animation {
    color: rgba(150, 200, 255, 40); /* Rain color */
    background-color: rgba(0, 0, 0, 0.1); /* Rain background color */
}

.weather-card .hourly-data .hourly-snow-animation {
    color: rgba(255, 255, 255, 150); /* Snow color */
    background-color: rgba(0, 0, 0, 0.1); /* Snow background color */
}

/* Hourly forecast toggle buttons */
.weather-card .hourly-data-buttons {
    margin: 0px;
}
.weather-card .hourly-data-button {
    border-radius: 4px;
    min-height: 24px;
    min-width: 24px;
    max-width: 24px;
    max-height: 24px;
    font-size: 14px;
    color: rgba(255, 255, 255, 0.3);
    border: 1px solid transparent;
}
.weather-card .hourly-data-button.active {
    color: #fff;
    background-color: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.1);
}
```

## Vista previa del widget
![Weather YASB Widget](../assets/955689587-g4ejd6c7-22ab-6cde-9822-34789abcdef.png)
