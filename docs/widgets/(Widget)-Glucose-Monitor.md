# Widget: Monitor de glucosa
Consulta datos de glucosa de Nightscout.

Este sistema consta de varios elementos: un sitio de Nightscout donde almacenar, procesar y visualizar los datos; un cargador que envíe los datos del monitor continuo de glucosa (CGM) a Nightscout; y, de forma opcional, dispositivos adicionales para consultar esos datos.

Consulta la [documentación de Nightscout](https://nightscout.github.io/nightscout/new_user/) para obtener más información.

Este widget permite supervisar la glucosa en sangre mediante la API de [Nightscout CGM Remote Monitor](https://github.com/nightscout/cgm-remote-monitor).

| Opción                  | Tipo    | Predeterminado                                                                                                                                                                                                                                        | Descripción |
|-------------------------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| `label`                 | string  | `<span>\ud83e\ude78</span><span class='sgv'>{sgv}</span><span>{direction}</span>`                                                                                                                                                              | Formato de texto del widget.                                                                                                                    |
| `error_label`           | string  | `<span>\ud83e\ude78</span>{error_message}`                                                                                                                                                                                                     | Plantilla de texto para los errores del widget.                                                                                                              |
| `tooltip`               | string  | `({sgv_delta}) {delta_time_in_minutes} min`                                                                                                                                                                                                    | Plantilla de texto para la ayuda emergente.                                                                                                                   |
| `host`                  | string  | `""`                                                                                                                                                                                                                                          | URL de tu [Nightscout CGM Remote Monitor](https://github.com/nightscout/cgm-remote-monitor).                                                  |
| `secret`                | string  | `""`                                                                                                                                                                                                                                          | Clave secreta de la API de CGM.                                                                                                                      |
| `secret_env_name`       | string  | `""`                                                                                                                                                                                                                                          | Si el valor de `secret` es `env`, el widget obtiene el secreto de la variable de entorno cuyo nombre se indica en `secret_env_name`. |
| `direction_icons`       | dict    | [Ver más abajo](#direction-icons-options) | Opciones de los iconos de dirección.                                                                                                                             |
| `sgv_measurement_units` | string  | `mmol/l`                                                                                                                                                                                                                                       | Unidades de medida SGV: `mg/dl` o `mmol/l`.                                                                                                    |
| `callbacks`             | dict    | [Ver más abajo](#callbacks) | Acciones del ratón para el monitor de glucosa.                                                                                            |
| `notify_on_error`       | boolean | `True`                                                                                                                                                                                                                                         | Envía una notificación si se produce un error.                                                                                                                        |
| `sgv_range`             | dict    | `{"min": 4, "max": 9}`                                                                                                                                                                                                                         | Intervalo normal de SGV. Añade la clase CSS `in-range` o `out-range` al elemento con la clase `.sgv`.                                                      |
| `keybindings`            | list    | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "open_cgm"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `open_cgm`: abre el sitio de Nightscout indicado en `host` en el navegador.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="direction-icons-options"></a>
## Opciones de iconos de dirección

La opción `direction_icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
direction_icons:
  double_up: "\u2b06\ufe0f\u2b06\ufe0f"
  single_up: "\u2b06\ufe0f"
  forty_five_up: "\u2197\ufe0f"
  flat: "\u27a1\ufe0f"
  forty_five_down: "\u2198\ufe0f"
  single_down: "\u2b07\ufe0f"
  double_down: "\u2b07\ufe0f\u2b07\ufe0f"
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
  glucose_monitor:
    type: "yasb.glucose_monitor.GlucoseMonitor"
    options:
      label: "<span>\ud83e\ude78</span><span class='sgv'>{sgv}</span><span>{direction}</span>"
      error_label: "<span>\ud83e\ude78</span>{error_message}"
      tooltip: "({sgv_delta}) {delta_time_in_minutes} min"
      host: "https://your-domain.com"
      secret: "env"
      secret_env_name: "YASB_CGM_YOUR_SECRET_ENV_NAME"
      sgv_measurement_units: "mmol/l"
      sgv_range:
        min: 4
        max: 9
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Formato de texto del widget.
- **error_label:** Plantilla de texto para los errores del widget.
- **tooltip:** Plantilla de texto para la ayuda emergente.
- **host:** URL de tu [Nightscout CGM Remote Monitor](https://github.com/nightscout/cgm-remote-monitor).
- **secret:** Clave secreta de la API de CGM.
- **secret_env_name:** Si el valor de `secret` es `env`, el widget obtiene el secreto de la variable de entorno cuyo nombre se indica en `secret_env_name`.
- **direction_icons:** Opciones de los iconos de dirección.
- **sgv_measurement_units:** Unidades de medida SGV: `mg/dl` o `mmol/l`.
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **notify_on_error:** Envía una notificación si se produce un error.
- **sgv_range:** Intervalo normal de SGV. Añade la clase CSS `in-range` o `out-range` al elemento con la clase `.sgv`.

## Ejemplo de estilos

```css
.cgm-widget {
    padding: 0 4px 0 4px;
}

.cgm-widget .widget-container {
}
.cgm-widget .label {
}

.cgm-widget .sgv.in-range {
    color: green;
}

.cgm-widget .sgv.out-range {
    color: red;
}

.cgm-widget .icon {
}
```

## Vista previa del widget

![Glucose Monitor YASB Widget](../assets/53fc067b-dee7-4c07-a5b2-43f26b6f212e.png)
