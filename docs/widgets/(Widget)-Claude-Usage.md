# Opciones del widget: Claude Usage

Muestra el consumo de la suscripción de Claude Code en los periodos móviles de cinco horas y siete días. El menú emergente presenta el progreso, los reinicios y los límites semanales por modelo.

Los datos se leen de las mismas credenciales OAuth que usa Claude Code CLI
(`~/.claude/.credentials.json`) y se obtienen del endpoint de uso de Anthropic. No hace falta una clave API ni otra configuración si ya has iniciado sesión en Claude Code.

| Opción            | Tipo    | Predeterminado | Descripción |
|-------------------|---------|---------|-------------|
| `label`           | string  | `'Claude {five_hour}%'` | Formato de texto de la etiqueta. Admite los marcadores indicados más abajo. |
| `label_alt`       | string  | `'Claude {seven_day}%'` | Plantilla alternativa que se activa con la acción `toggle_label`. |
| `update_interval` | integer | `60` | Frecuencia de actualización de la etiqueta y la cuenta atrás de reinicio, en segundos (de 30 a 3600). |
| `cache_ttl`       | integer | `120` | Tiempo durante el que se conserva en caché un resultado, en segundos, antes de consultar de nuevo el endpoint (de 0 a 3600). El endpoint limita las consultas; usa un valor razonable. |
| `five_hour_reset_format` | string | `'relative'` | Formato del reinicio del periodo de cinco horas: `relative` (por ejemplo, `Se reinicia en 4 h 11 min`) o `absolute` (por ejemplo, `Se reinicia el sáb. a las 6:00`). |
| `seven_day_reset_format` | string | `'absolute'` | Formato del reinicio del periodo de siete días: `relative` o `absolute`. |
| `reset_show_date` | boolean | `true` | En el modo `absolute`, incluye el mes y el día para distinguir periodos que se reinician el mismo día de la semana. |
| `token_history`   | dict    | `{'enabled': false, ...}` | Historial local opcional del uso de tokens. See [Token history](#token-history). |
| `status`          | dict    | `{'enabled': false, ...}` | Indicador opcional del estado de la API de Claude. See [API status](#api-status). |
| `tooltip`         | boolean | `true` | Indica si se muestra un resumen en la ayuda emergente al pasar el cursor. |
| `callbacks`       | dict    | [Ver más abajo](#callbacks) | Acciones al hacer clic. |
| `menu`            | dict    | [Ver más abajo](#menu-options) | Ajustes del menú emergente. |
| `keybindings`     | list    | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_menu"
  on_middle: "do_nothing"
  on_right: "toggle_label"
```

Acciones disponibles:

- `toggle_label`: alterna entre `label` y `label_alt`.
- `toggle_menu`: abre o cierra el menú de uso.
- `refresh`: vuelve a consultar el uso ahora, sin tener en cuenta `cache_ttl`.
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
  pin_icon: "\ue718"
  unpin_icon: "\ue77a"
```

## Marcadores

La etiqueta es texto sin formato de forma predeterminada. Puedes anteponer un glifo Nerd Font dentro de `<span>` para mostrar un icono (por ejemplo, `<span>\U000f06a9</span> {five_hour}%`) o insertar una imagen con una etiqueta `<img>` (por ejemplo, `<img src='C:/path/to/claude.svg' width='14' height='14'> {five_hour}%).
si quieres mostrar un icono (por ejemplo, `<span>\U000f06a9</span> {five_hour}%`) o insertar tu propia imagen con una etiqueta
`<img>` (por ejemplo, `<img src='C:/path/to/claude.svg' width='14' height='14'> {five_hour}%).
Puedes usar los siguientes marcadores en `label` y `label_alt`:

- `{five_hour}`: porcentaje de uso de la ventana de 5 horas (`--` si no está disponible).
- `{seven_day}`: porcentaje de uso de la ventana de 7 días (`--` si no está disponible).
- `{five_hour_reset}`: tiempo restante hasta que se restablezca la ventana de 5 horas. Si falta menos de un día, muestra una cuenta atrás (por ejemplo, `4h 27m`); en caso contrario, indica el día y la hora locales (por ejemplo, `Sat 6:00 AM`).
  day away (e.g. `4h 27m`), otherwise as a local weekday + time (e.g. `Sat 6:00 AM`).
- `{seven_day_reset}`: tiempo restante hasta que se restablezca la ventana de 7 días (por ejemplo, `Sat 6:00 AM`).
- `{stale}`: glifo de advertencia que solo se muestra cuando ha caducado el token OAuth de Claude Code; de lo contrario, queda vacío. Colócalo en su propio `<span>`.
  otherwise. Place it in its own `<span>` (e.g. `{five_hour}% <span class='stale'>{stale}</span>`).
- `{session_tokens}`, `{today_tokens}`, `{week_tokens}`, `{month_tokens}` y `{year_tokens}`: totales compactos de tokens (por ejemplo, `1.2M`) para cada periodo. Requiere `token_history.enabled`; de lo contrario, muestra `--`.
  token totals (e.g. `1.2M`) para each period. Require `token_history.enabled`; `--` otherwise.
- `{status}`: punto de estado coloreado según el nivel actual de la API de Claude, con las clases `.status.<none|minor|major|critical>`. Colócalo en su propio `<span>`. Requiere `status.enabled`; de lo contrario, queda vacío.
  `.status.<none|minor|major|critical>` classes. Place it in its own `<span>`. Requires
  `status.enabled`; empty otherwise.
- `{status_text}`: descripción del estado (por ejemplo, `All Systems Operational`).

```yaml
claude_usage:
  type: "yasb.claude_usage.ClaudeUsageWidget"
  options:
    label: "Claude {five_hour}% · {five_hour_reset}"
    label_alt: "Claude 7d {seven_day}% · {seven_day_reset}"
    update_interval: 60
    cache_ttl: 120
    callbacks:
      on_left: "toggle_menu"    # open the usage menu
      on_middle: "refresh"      # force an immediate re-fetch, bypassing cache_ttl
      on_right: "toggle_label"  # switch the bar text between 5h and 7d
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

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Formato de texto de la etiqueta. Admite los marcadores indicados arriba.
- **label_alt:** Formato alternativo que se activa con la acción `toggle_label`.
- **update_interval:** Frecuencia con la que se actualizan la etiqueta de la barra y la cuenta atrás de restablecimiento, en segundos (30–3600).
- **cache_ttl:** Tiempo que se conserva en disco un resultado antes de volver a consultar el servicio de uso. Como la API limita las solicitudes (HTTP 429), si hay un error se muestra el último valor almacenado en caché.
- **five_hour_reset_format / seven_day_reset_format:** Formato de la línea de restablecimiento de cada ventana en la ventana emergente. `relative` muestra una cuenta atrás (`Resets in 4h 11m`); `absolute` muestra el día de la semana y la hora locales (`Resets on Sat @ 6:00 AM`). La marca de tiempo exacta aparece siempre en la línea siguiente.
- **reset_show_date:** En el modo `absolute`, incluye el mes y el día en la línea de restablecimiento para distinguir las ventanas de 5 horas y 7 días si coinciden en el mismo día de la semana. No tiene efecto en el modo `relative`.
- **tooltip:** Indica si se muestra un resumen en la ayuda emergente al pasar el cursor.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **menu:** Diccionario con la configuración del menú emergente:
  - **blur:** Activa el efecto de desenfoque del menú.
  - **round_corners:** Activa las esquinas redondeadas. (No se admite en Windows 10.)
  - **round_corners_type:** Tipo de esquinas (`normal` o `small`).
  - **border_color:** Color del borde del menú.
  - **alignment:** Alineación horizontal del menú (`left`, `right` o `center`).
  - **direction:** Dirección de apertura del menú: `down` o `up`.
  - **offset_top / offset_left:** Desplazamientos en píxeles para ajustar la posición.
  - **pin_icon / unpin_icon:** Glifos Nerd Font de los botones para fijar y soltar el encabezado del menú. Al fijarlo, el menú permanece abierto y se puede arrastrar.

## Autenticación

El widget reutiliza la sesión OAuth existente de Claude Code. Lee el token de acceso desde `%USERPROFILE%\.claude\.credentials.json` o, si está definida, desde `$CLAUDE_CONFIG_DIR\.credentials.json`. Nunca registra ni almacena el token en otro lugar. Si no has iniciado sesión en Claude Code, el widget muestra `--` hasta que lo hagas.

Solo Claude Code puede renovar el token OAuth. Si ha caducado (por ejemplo, porque no has usado Claude Code durante un tiempo), el servicio de uso rechaza la solicitud y el widget sigue mostrando los últimos valores almacenados en caché. El marcador `{stale}` muestra un glifo de advertencia hasta que el token se renueve al ejecutar cualquier comando de Claude Code. La acción `refresh` vuelve a consultar los datos, pero no puede renovar un token caducado.

## Actualización

El encabezado de la ventana emergente incluye un botón para volver a consultar los datos de inmediato, sin tener en cuenta `cache_ttl`.
La misma acción está disponible mediante el callback `refresh` asociado a cualquier botón del ratón. Mientras el menú está
abierto, sus secciones se actualizan cuando llegan datos nuevos. Se ignoran las solicitudes de actualización mientras ya hay otra consulta
en curso.

<a id="per-model-weekly-caps"></a>
## Límites semanales por modelo

Algunos planes asignan a uno o más modelos un límite semanal propio, además de los límites compartidos de 5 horas y 7 días (por ejemplo, un límite independiente para Fable). Cuando el servicio de uso informa de uno, el menú muestra una barra adicional para ese modelo, con su nombre (por ejemplo, `Fable Weekly`), justo después de la sección de 7 días. La barra usa el mismo indicador de progreso, la línea de restablecimiento y los colores `low`, `medium` y `high` que las ventanas integradas. No requiere configuración: se lee directamente de la respuesta de la API y aparece según el plan.

<a id="token-history"></a>
## Historial de tokens

Cuando `token_history.enabled` es `true`, aparece una sección **Tokens** con un selector de periodo (sesión, hoy, semana, mes o año), el total del periodo seleccionado y, de forma opcional, un gráfico de uso. Los mismos totales están disponibles en la barra mediante los marcadores `{*_tokens}`.

Los datos se obtienen de las transcripciones locales de Claude Code (`~/.claude/projects/**/*.jsonl`), sin clave de API ni conexión de red. Solo se leen los recuentos numéricos de tokens, las marcas de tiempo, el nombre del modelo y el identificador de sesión; el contenido de los mensajes nunca se consulta. El análisis es incremental: un archivo se vuelve a analizar solo si cambia su tamaño o fecha de modificación, y se ejecuta fuera del hilo de la interfaz.

```yaml
    token_history:
      enabled: true
      default_period: "today"   # session | today | week | month | year
      show_graph: true
      show_graph_grid: false
      show_models: false
      week_starts_on: "monday"  # monday | sunday
      count_cache_read: true    # false counts only new input/output/cache-creation
      scan_interval: 120        # seconds between transcript scans (30–3600)
```

- **enabled:** (predeterminado: `false`) Activa la sección Tokens y los marcadores `{*_tokens}`.
- **default_period:** (predeterminado: `today`) Periodo seleccionado al abrir el menú por primera vez: `session`, `today`, `week`, `month` o `year`.
- **show_graph / show_graph_grid:** (ambos desactivados de forma predeterminada) Muestran un gráfico del periodo seleccionado, con una cuadrícula opcional.
- **show_models:** (predeterminado: `false`) Muestra el desglose por modelo del periodo seleccionado. Incluye los cinco modelos principales y se calcula a partir de las transcripciones locales.
- **week_starts_on:** (predeterminado: `monday`) Primer día de la semana para el total semanal: `monday` o `sunday`.
- **count_cache_read:** (predeterminado: `true`) Indica si los tokens leídos de la caché se incluyen en los totales. Usa `false` para contar solo el trabajo nuevo.
- **scan_interval:** (predeterminado: `120`) Segundos entre análisis de transcripciones (30–3600).

> La sesión abarca toda la duración de la sesión más reciente, por lo que puede incluir varios días y superar el total de hoy.

<a id="api-status"></a>
## Estado de la API

When `status.enabled` es `true`, el widget can show a coloured dot reflecting el public
Claude API status (`status.claude.com`, no authentication). Use el `{status}` placeholder on
the bar, and/or an optional status line in el popup header (`show_in_menu`).

```yaml
    status:
      enabled: true
      show_in_menu: true
      icon: "●"           # any glyph; coloured by .status.<level>
      poll_interval: 300  # seconds between status checks (60–3600)
```

- **enabled:** (default `false`) Turn el `{status}`/`{status_text}` placeholders y el menu status line on.
- **show_in_menu:** (default `true`) Show a dot + description line in el popup header.
- **icon:** (predeterminado: `\u25cf`) Glifo que se usa para el punto. El color procede de la clase `.status.<level>`.
- **poll_interval:** (default `300`) Seconds between status checks (60–3600).

## Estilos del widget
```css
.claude-usage {}
.claude-usage .widget-container {}
.claude-usage .icon {}
.claude-usage .label {}
.claude-usage .stale {}              /* warning glyph while the OAuth token is expired */
.claude-usage .status {}             /* {status} dot on the bar */
.claude-usage .status.none {}        /* green / minor / major / critical / unknown */
.claude-usage .status.minor {}
.claude-usage .status.major {}
.claude-usage .status.critical {}
/* Popup menu */
.claude-usage-menu {}
.claude-usage-menu .header {}        /* header row (title + refresh button) */
.claude-usage-menu .header .text {}  /* "Claude Usage" title */
.claude-usage-menu .header .refresh {}        /* refresh button */
.claude-usage-menu .header .refresh:hover {}
.claude-usage-menu .status-row {}             /* status line below the header (show_in_menu) */
.claude-usage-menu .status-row .dot {}        /* coloured via .dot.<level> */
.claude-usage-menu .status-row .status-text {}
.claude-usage-menu .section {}                          /* 5-Hour / 7-Day / per-model weekly bars */
.claude-usage-menu .section .title {}
.claude-usage-menu .section .progress {}               /* progress-bar track */
.claude-usage-menu .section .progress .fill {}         /* filled portion */
.claude-usage-menu .section .progress.low .fill {}     /* < 50%  */
.claude-usage-menu .section .progress.medium .fill {}  /* 50-79% */
.claude-usage-menu .section .progress.high .fill {}    /* >= 80% */
.claude-usage-menu .section .footer .reset {}
.claude-usage-menu .section .footer .percent {}
.claude-usage-menu .section .footer .percent.low {}
.claude-usage-menu .section .footer .percent.medium {}
.claude-usage-menu .section .footer .percent.high {}
.claude-usage-menu .section .date {}     /* absolute reset timestamp */
/* Token history section (token_history.enabled) */
.claude-usage-menu .section.tokens {}
.claude-usage-menu .section .period-toggle {}
.claude-usage-menu .section .period-btn {}
.claude-usage-menu .section .period-btn.active {}
.claude-usage-menu .section .token-total {}
.claude-usage-menu .section.tokens .model-usage {}      /* per-model breakdown container */
.claude-usage-menu .section.tokens .model-usage .title {} /* "Models" header */
.claude-usage-menu .section.tokens .model-rows {}       /* the per-model bar rows */
.claude-usage-menu .section.tokens .model-name {}
.claude-usage-menu .section.tokens .model-total {}
.claude-usage-menu .section.tokens .model-rows .progress.model-0 .fill {}  /* bar accent 0..4 */
.claude-usage-menu .section.tokens .model-rows .progress.model-1 .fill {}
.claude-usage-menu .section.tokens .model-rows .progress.model-2 .fill {}
.claude-usage-menu .section.tokens .model-rows .progress.model-3 .fill {}
.claude-usage-menu .section.tokens .model-rows .progress.model-4 .fill {}
.claude-usage-menu .header .pin-btn {}        /* pin button (use font-family "Segoe Fluent Icons" for the glyphs) */
.claude-usage-menu .header .pin-btn.pinned {} /* while pinned */
.claude-usage-menu .section .graph-container {}
```

## Ejemplo de estilos

A full style covering every element, including el optional status, token-history and
per-model rows. Matches el Windows 11 look el rest of el widgets (e.g. `control_center`)
use: a translucent dark panel (pair con `menu.blur: true`), white/grey text hierarchy, a blue
accent, y thin 1px separators between sections instead of boxed cards. Copy/paste y adjust
colours to taste.

```css
/* Bar */
.claude-usage .icon {
    color: rgba(255, 255, 255, 0.9);
    font-size: 16px;
    margin: 1px 4px 0 0;
}
.claude-usage .label {
    color: rgba(255, 255, 255, 0.9);
    padding: 0 2px;
}
.claude-usage .stale {
    color: #ff6b6b;
    margin-left: 4px;
}
.claude-usage .status { margin-right: 4px; }
.claude-usage .status.none { color: #6ccb5f; }
.claude-usage .status.minor { color: #ffc83d; }
.claude-usage .status.major { color: #ff9d42; }
.claude-usage .status.critical { color: #ff6b6b; }
.claude-usage .status.unknown { color: rgba(255, 255, 255, 0.4); }

/* Popup menu */
.claude-usage-menu {
    background: rgba(32, 32, 32, 0.6);
    min-width: 300px;
}
.claude-usage-menu .header {
    padding: 14px 16px 10px 16px;
}
.claude-usage-menu .header .text {
    color: #ffffff;
    font-size: 15px;
    font-weight: 600;
}
.claude-usage-menu .header .refresh,
.claude-usage-menu .header .pin-btn {
    color: rgba(255, 255, 255, 0.6);
    font-size: 15px;
    padding: 2px 4px;
    margin-left: 4px;
    border-radius: 4px;
    transition: background-color 0.08s, color 0.08s;
}
.claude-usage-menu .header .pin-btn {
    font-family: "Segoe Fluent Icons";
}
.claude-usage-menu .header .refresh:hover,
.claude-usage-menu .header .pin-btn:hover {
    color: #ffffff;
    background-color: rgba(255, 255, 255, 0.08);
}
.claude-usage-menu .header .pin-btn.pinned { color: #47AFF5; }

/* Optional status line (status.show_in_menu) */
.claude-usage-menu .status-row {
    padding: 0 16px 12px 16px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.claude-usage-menu .status-row .dot { font-size: 10px; margin-right: 8px; }
.claude-usage-menu .status-row .dot.none { color: #6ccb5f; }
.claude-usage-menu .status-row .dot.minor { color: #ffc83d; }
.claude-usage-menu .status-row .dot.major { color: #ff9d42; }
.claude-usage-menu .status-row .dot.critical { color: #ff6b6b; }
.claude-usage-menu .status-row .dot.unknown { color: rgba(255, 255, 255, 0.4); }
.claude-usage-menu .status-row .status-text { color: rgba(255, 255, 255, 0.6); font-size: 12px; }

/* 5-hour / 7-day sections, and any per-model weekly cap bar (e.g. Fable) - all share these rules.
   A thin bottom border separates sections instead of a boxed background, and the last section
   (Tokens when enabled, otherwise the last usage bar) drops it so it doesn't sit flush against
   the popup's rounded bottom edge. */
.claude-usage-menu .section {
    padding: 14px 16px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.claude-usage-menu .section.tokens { border-bottom: none; }
.claude-usage-menu .section .title {
    color: rgba(255, 255, 255, 0.6);
    font-size: 12px;
    font-weight: 600;
    padding-bottom: 8px;
}
.claude-usage-menu .progress {
    background-color: rgba(255, 255, 255, 0.08);
    border-radius: 4px;
    min-height: 8px;
    max-height: 8px;
}
.claude-usage-menu .progress .fill {
    background-color: #47AFF5;
    border-radius: 4px;
}
.claude-usage-menu .progress.medium .fill { background-color: #ffc83d; }
.claude-usage-menu .progress.high .fill { background-color: #ff6b6b; }
.claude-usage-menu .reset {
    color: rgba(255, 255, 255, 0.6);
    font-size: 12px;
    padding-top: 8px;
}
.claude-usage-menu .percent {
    color: #ffffff;
    font-size: 13px;
    font-weight: 600;
    padding-top: 8px;
}
.claude-usage-menu .percent.medium { color: #ffc83d; }
.claude-usage-menu .percent.high { color: #ff6b6b; }
.claude-usage-menu .date {
    color: rgba(255, 255, 255, 0.4);
    font-size: 11px;
    padding-top: 2px;
}

/* Token history (token_history.enabled) */
.claude-usage-menu .section .period-toggle { padding-bottom: 10px; }
.claude-usage-menu .section .period-btn {
    color: rgba(255, 255, 255, 0.6);
    background-color: rgba(255, 255, 255, 0.06);
    border: none;
    border-radius: 4px;
    /* No left padding so the first button lines up with the 16px edge; spacing is on the right. */
    padding: 4px 12px 4px 0;
    font-size: 12px;
}
.claude-usage-menu .section .period-btn.active {
    color: #000000;
    background-color: #47AFF5;
    font-weight: 600;
}
.claude-usage-menu .section .token-total {
    color: #ffffff;
    font-size: 20px;
    font-weight: 600;
    padding: 2px 0 8px 0;
}
.claude-usage-menu .section .graph-container { min-height: 60px; }

/* Per-model breakdown (token_history.show_models). The name and total columns are
   given a min-width so the bar column stretches to fill the remaining space. */
.claude-usage-menu .section.tokens .model-usage { padding-bottom: 12px; }
.claude-usage-menu .section.tokens .model-usage .title { color: rgba(255, 255, 255, 0.6); }
.claude-usage-menu .section.tokens .model-name {
    color: rgba(255, 255, 255, 0.85);
    font-size: 12px;
    min-width: 90px;
}
.claude-usage-menu .section.tokens .model-total {
    color: rgba(255, 255, 255, 0.6);
    font-size: 12px;
    min-width: 48px;
}
.claude-usage-menu .section.tokens .model-rows .progress {
    min-height: 6px;
    max-height: 6px;
}
.claude-usage-menu .section.tokens .model-rows .progress.model-0 .fill { background-color: #47AFF5; }
.claude-usage-menu .section.tokens .model-rows .progress.model-1 .fill { background-color: #b48ce0; }
.claude-usage-menu .section.tokens .model-rows .progress.model-2 .fill { background-color: #6ccb5f; }
.claude-usage-menu .section.tokens .model-rows .progress.model-3 .fill { background-color: #ffc83d; }
.claude-usage-menu .section.tokens .model-rows .progress.model-4 .fill { background-color: #ff9d42; }
```

## Vista previa del widget
![Claude Usage YASB Widget](../assets/9ab87198-c31d-44a7-b36f-7cb2cf8b0530.png)

