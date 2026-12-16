# Widget: Uso de Codex
Muestra el porcentaje disponible en los periodos de límite que informa Codex CLI. Usa el protocolo app-server de Codex; no lee `~/.codex/auth.json`, no copia tokens de acceso ni consulta endpoints web privados.

## Requisitos

- Una versión reciente de Codex CLI disponible en `PATH` o configurada mediante `codex_path`.
- Una sesión de Codex iniciada con ChatGPT. Ejecuta `codex login` si todavía no has iniciado sesión.

El widget reutiliza la sesión que administra Codex, así que no hace falta iniciar sesión otra vez si la CLI ya funciona. La autenticación solo con una clave API puede no mostrar los límites de uso de la suscripción de ChatGPT.

![Widget de uso de Codex en la barra de YASB](../assets/5c5e8e22-f3da-4de7-b811-dbf41e87f5ba.png)

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
codex_usage:
  type: "yasb.codex_usage.CodexUsageWidget"
  options:
    label: "Codex {primary_remaining}%"
    label_alt: "Codex {secondary_window} {secondary_remaining}%"
    update_interval: 60
    cache_ttl: 120
    timeout: 15
    show_token_usage: true
    stale_icon: "⚠"
    progress_bar:
      enabled: true
      progress_type: "linear_horizontal"
      size: 36
      thickness: 6
      radius: 3
      color: "#4caf50"
      background_color: "#3c3c3c"
      position: "left"
      animation: true
    callbacks:
      on_left: "toggle_menu"
      on_middle: "refresh"
      on_right: "toggle_label"
    menu:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "System"
      alignment: "right"
      direction: "down"
      offset_top: 6
      offset_left: 0
      show_overview: true
      show_models: true
      show_activity: true
      show_resets: true
      show_details: true
      refresh_icon: "\uE72C"
      previous_page_icon: "\uE76B"
      next_page_icon: "\uE76C"
```

## Opciones

| Opción | Tipo | Predeterminado | Descripción |
|---|---|---|---|
| `label` | string | `Codex {primary_remaining}%` | Primary label template. |
| `label_alt` | string | `Codex {secondary_window} {secondary_remaining}%` | Alternate label shown by `toggle_label`. |
| `codex_path` | string | `codex` | Codex executable name o full path. |
| `update_interval` | integer | `60` | Refresh timer en segundos (30-3600). |
| `cache_ttl` | integer | `120` | Fresh-cache lifetime en segundos (0-3600). |
| `timeout` | number | `15` | app-server response timeout en segundos (1-60). |
| `tooltip` | boolean | `true` | Show remaining/used details al pasar el cursor. |
| `show_token_usage` | boolean | `true` | Aggregate local session token metadata para el model chart y monthly heatmap. |
| `stale_icon` | string | `⚠` | Warning icon used by el `{stale}` placeholder. |
| `progress_bar` | dictionary | [Ver más abajo](#example-configuration) | Native bar indicator showing el active window's remaining percentage. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks` | dictionary | [Ver más abajo](#callbacks) | Acciones del ratón. |
| `menu` | dictionary | [Ver más abajo](#example-configuration) | Popup position, appearance, section visibility, y Fluent navigation icons. |

La barra de progreso admite `circular`, `linear_horizontal` y `linear_vertical`. `color` puede ser
un color único o una lista de colores para un degradado. El clic derecho alterna la etiqueta o ventana activa, y
the progress bar follows it.

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_menu"
  on_middle: "refresh"
  on_right: "toggle_label"
```

Acciones disponibles:

- `toggle_label`: alterna entre `label` y `label_alt`.
- `toggle_menu`: abre o cierra la ventana de detalles.
- `refresh`: actualiza los datos de uso sin abrir la ventana emergente.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

## Ventana de detalles

Haz clic con el botón izquierdo en el widget para abrir una ventana compacta de detalles. El encabezado y los límites de uso disponibles
permanecen visibles. El área inferior, de altura fija, muestra una página a la vez:

- **Resumen**: totales de tokens de hoy, los últimos 7 y 30 días y el último año; también puede mostrar el plan,
  credits, updated time, live/cached status, y cached errors;
- **Restablecimientos**: límites de uso disponibles de la cuenta y sus fechas de vencimiento;
- **Modelos**: desglose por modelo de los últimos 30 días, si hay datos disponibles;
- **Actividad**: mapa de actividad mensual con navegación entre meses.

Usa los botones anterior y siguiente de Fluent para cambiar de página. La página activa se conserva mientras se reutiliza la
ventana emergente persistente. La navegación se oculta si solo hay una página disponible. Se omiten las páginas sin
datos de tokens válidos. Si se desactivan todas las páginas opcionales, las secciones fijas de límites de uso
siguen funcionando con normalidad.

La sección `menu` controla el área inferior:

- `show_overview` muestra los totales de tokens en la página Resumen.
- `show_details` muestra información de la cuenta y la antigüedad de los datos en Resumen. Si se desactivan los totales de tokens pero se
  disabled but details son enabled, this page es labelled **Details**;
- `show_resets` muestra la página Restablecimientos cuando Codex CLI proporciona metadatos de reinicio de créditos.
- `show_models` y `show_activity` controlan sus respectivas páginas.

`show_token_usage: false` remains el global switch para local token scanning. It hides token
totals, Models, y Activity without affecting rate limits o el optional account details.

Haz clic de nuevo con el botón izquierdo para cerrar la ventana. El callback `refresh` del botón central también actualiza los datos sin abrirla.
the window. Accounts without a secondary limit simply omit that section.

![Codex Usage details popup](../assets/8edf52ee-eec2-4e8f-9fec-3b84accb5f81.png)

## Confirmación de actualización

Al hacer clic en el botón de actualización de Fluent, comienza una animación giratoria y aparece `Refreshing…` en
el encabezado de la ventana. Cuando termina la solicitud, el encabezado muestra brevemente `Refresh successful` o
`Refresh failed`. El botón se desactiva mientras la actualización está en curso para evitar solicitudes duplicadas.
El callback del botón central sigue actualizando los datos en segundo plano cuando la ventana está cerrada.

Las estadísticas de tokens se calculan a partir de los metadatos `token_count` del historial local de sesiones de Codex del usuario actual.
El analizador no procesa ni conserva el texto de las solicitudes o respuestas, nunca abre
`auth.json` y no carga datos en ningún servidor. Usa `show_token_usage: false` para desactivar el análisis del historial local
y ocultar estas secciones.

El mapa mensual se abre en el mes actual y permite recorrer los 11 meses anteriores.
Los meses anteriores al primer registro local de tokens de Codex siguen siendo seleccionables
pero se marcan como no disponibles en lugar de mostrar incorrectamente un uso de cero.

## Marcadores

- `{primary_remaining}` / `{secondary_remaining}` - percentage remaining.
- `{primary_used}` / `{secondary_used}` - percentage already used.
- `{primary_window}` / `{secondary_window}` - duration reported by Codex, such as `5h`, `7d`, o `1w`.
- `{primary_reset}` / `{secondary_reset}` - time until reset.
- `{plan}` - account plan reported by Codex.
- `{credits}` - available credit balance, when present.
- `{stale}` - warning glyph when el last refresh failed y cached data es displayed.

Window names son deliberately derived de `windowDurationMins` instead of assuming that every
account has a 5-hour y weekly limit. Missing secondary limits render as `--` y son omitted
from el popup.

## Estilos del widget

```css
.codex-usage {}
.codex-usage .widget-container {}
.codex-usage .label {}
.codex-usage .progress-container {}

/* Popup menu */
.codex-usage-menu {}
.codex-usage-menu .header {}
.codex-usage-menu .header .text {}
.codex-usage-menu .header .refresh-status {}
.codex-usage-menu .header .refresh-status.busy {}
.codex-usage-menu .header .refresh-status.success {}
.codex-usage-menu .header .refresh-status.error {}
.codex-usage-menu .header .refresh {} /* Segoe Fluent Icons Refresh glyph */
.codex-usage-menu .header .refresh:hover {}
.codex-usage-menu .section {}
.codex-usage-menu .section .title {}
.codex-usage-menu .section .progress {}
.codex-usage-menu .section .progress .fill {}
.codex-usage-menu .section .progress.low .fill {}
.codex-usage-menu .section .progress.critical .fill {}
.codex-usage-menu .section .stats {}
.codex-usage-menu .section .used {}
.codex-usage-menu .section .remaining {}
.codex-usage-menu .section .remaining.good {}
.codex-usage-menu .section .remaining.low {}
.codex-usage-menu .section .remaining.critical {}
.codex-usage-menu .section .timing {}
.codex-usage-menu .section .reset {}
.codex-usage-menu .section .date {}
.codex-usage-menu .pager {}
.codex-usage-menu .page-nav {}
.codex-usage-menu .page-button {}
.codex-usage-menu .page-button:hover {}
.codex-usage-menu .page-button:disabled {}
.codex-usage-menu .page-indicator {}
.codex-usage-menu .page-stack {}
.codex-usage-menu .page {}
.codex-usage-menu .empty-state {}
.codex-usage-menu .overview-tokens {}
.codex-usage-menu .reset-credits-header {}
.codex-usage-menu .reset-credits-count {}
.codex-usage-menu .reset-credit-card {}
.codex-usage-menu .reset-credit-title {}
.codex-usage-menu .reset-credit-expiration {}
.codex-usage-menu .models {}
.codex-usage-menu .section-title {}
.codex-usage-menu .model-row {}
.codex-usage-menu .model-name {}
.codex-usage-menu .model-value {}
.codex-usage-menu .model-bar {}
.codex-usage-menu .model-bar .fill {}
.codex-usage-menu .period-name {}
.codex-usage-menu .period-value {}
.codex-usage-menu .activity {}
.codex-usage-menu .activity-title {}
.codex-usage-menu .month-label {}
.codex-usage-menu .month-nav {}
.codex-usage-menu .month-nav:hover {}
.codex-usage-menu .heatmap .weekday {}
.codex-usage-menu .history-note {}
.codex-usage-menu .heatmap .cell {}
.codex-usage-menu .heatmap .cell.level-1 {}
.codex-usage-menu .heatmap .cell.level-2 {}
.codex-usage-menu .heatmap .cell.level-3 {}
.codex-usage-menu .heatmap .cell.level-4 {}
.codex-usage-menu .heatmap .cell.unavailable {}
.codex-usage-menu .details {}
.codex-usage-menu .details .name {}
.codex-usage-menu .details .value {}
.codex-usage-menu .details .status.live {}
.codex-usage-menu .details .status.stale {}
.codex-usage-menu .details .error {}
```

De forma predeterminada, `menu.refresh_icon`, `menu.previous_page_icon` y `menu.next_page_icon` usan los glifos correspondientes de **Segoe Fluent Icons**. Puedes sustituirlos sin cambiar el código del widget. Esta fuente viene incluida en Windows 11; en Windows 10 quizá debas instalarla siguiendo la guía de instalación de YASB.

## Ejemplo de estilos

Este estilo predeterminado completo sigue el diseño de Windows 11 utilizado por el widget Claude Usage. Utiliza tamaños legibles de Segoe UI, controles Fluent compactos y separadores finos en lugar de tarjetas con borde. Qt adapta estos tamaños lógicos a la escala de pantalla activa de Windows. Los colores indican la capacidad **restante**: verde significa nivel adecuado, ámbar nivel bajo y rojo nivel crítico.

```css
/* Bar */
.codex-usage .label {
    color: rgba(255, 255, 255, 0.9);
    font-size: 12px;
    font-weight: 500;
    padding-left: 5px;
}
.codex-usage .progress-container { margin-left: 3px; }

/* Popup menu */
.codex-usage-menu {
    background-color: rgba(32, 32, 32, 0.68);
    font-family: "Segoe UI";
    min-width: 340px;
}
.codex-usage-menu .header {
    padding: 9px 16px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.codex-usage-menu .header .text {
    color: #ffffff;
    font-size: 16px;
    font-weight: 600;
}
.codex-usage-menu .header .refresh-status {
    color: rgba(255, 255, 255, 0.62);
    font-size: 12px;
    padding-right: 6px;
}
.codex-usage-menu .header .refresh-status.busy { color: rgba(255, 255, 255, 0.72); }
.codex-usage-menu .header .refresh-status.success { color: #6ccb5f; }
.codex-usage-menu .header .refresh-status.error { color: #ff6b6b; }
.codex-usage-menu .header .refresh {
    font-family: "Segoe Fluent Icons";
    color: rgba(255, 255, 255, 0.72);
    background-color: transparent;
    border: none;
    border-radius: 4px;
    font-size: 16px;
    min-width: 28px;
    max-width: 28px;
    min-height: 28px;
    max-height: 28px;
    padding: 0;
    margin: 0;
}
.codex-usage-menu .header .refresh:hover {
    color: #ffffff;
    background-color: rgba(255, 255, 255, 0.1);
}
.codex-usage-menu .section {
    padding: 8px 16px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.codex-usage-menu .section .title {
    color: rgba(255, 255, 255, 0.7);
    font-size: 13px;
    font-weight: 600;
    padding-bottom: 6px;
}
.codex-usage-menu .section .progress {
    background-color: rgba(255, 255, 255, 0.1);
    border-radius: 4px;
    min-height: 8px;
    max-height: 8px;
}
.codex-usage-menu .section .progress .fill {
    background-color: #6ccb5f;
    border-radius: 4px;
}
.codex-usage-menu .section .progress.low .fill { background-color: #ffc83d; }
.codex-usage-menu .section .progress.critical .fill { background-color: #ff6b6b; }
.codex-usage-menu .section .stats { padding-top: 7px; }
.codex-usage-menu .section .used {
    color: rgba(255, 255, 255, 0.62);
    font-size: 12px;
}
.codex-usage-menu .section .remaining {
    color: #ffffff;
    font-size: 14px;
    font-weight: 600;
}
.codex-usage-menu .section .remaining.good { color: #6ccb5f; }
.codex-usage-menu .section .remaining.low { color: #ffc83d; }
.codex-usage-menu .section .remaining.critical { color: #ff6b6b; }
.codex-usage-menu .section .timing { padding-top: 6px; }
.codex-usage-menu .section .reset {
    color: rgba(255, 255, 255, 0.68);
    font-size: 12px;
}
.codex-usage-menu .section .date {
    color: rgba(255, 255, 255, 0.48);
    font-size: 12px;
}

/* Fixed-height page area */
.codex-usage-menu .pager { background-color: transparent; }
.codex-usage-menu .page-nav {
    padding: 5px 12px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}
.codex-usage-menu .page-button,
.codex-usage-menu .month-nav {
    font-family: "Segoe Fluent Icons";
    color: rgba(255, 255, 255, 0.68);
    background-color: transparent;
    border: none;
    border-radius: 4px;
    font-size: 12px;
    min-width: 26px;
    max-width: 26px;
    min-height: 26px;
    max-height: 26px;
    padding: 0;
}
.codex-usage-menu .page-button:hover,
.codex-usage-menu .month-nav:hover {
    color: #ffffff;
    background-color: rgba(255, 255, 255, 0.08);
}
.codex-usage-menu .page-button:disabled,
.codex-usage-menu .month-nav:disabled {
    color: rgba(255, 255, 255, 0.22);
}
.codex-usage-menu .page-indicator {
    color: rgba(255, 255, 255, 0.82);
    font-size: 12px;
    font-weight: 600;
}
.codex-usage-menu .page-stack { background-color: transparent; }
.codex-usage-menu .page { padding: 12px 16px; }
.codex-usage-menu .empty-state {
    color: rgba(255, 255, 255, 0.55);
    font-size: 12px;
    padding: 18px 0;
}

/* Overview page */
.codex-usage-menu .overview-tokens { padding-bottom: 12px; }
.codex-usage-menu .section-title,
.codex-usage-menu .activity-title {
    color: rgba(255, 255, 255, 0.68);
    font-size: 12px;
    font-weight: 600;
}
.codex-usage-menu .section-title { padding-bottom: 8px; }
.codex-usage-menu .periods { padding-bottom: 4px; }
.codex-usage-menu .period-name {
    color: rgba(255, 255, 255, 0.5);
    font-size: 11px;
}
.codex-usage-menu .period-value {
    color: #ffffff;
    font-size: 16px;
    font-weight: 600;
}
.codex-usage-menu .details {
    padding-top: 12px;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
}
.codex-usage-menu .details .name {
    color: rgba(255, 255, 255, 0.56);
    font-size: 12px;
}
.codex-usage-menu .details .value {
    color: rgba(255, 255, 255, 0.9);
    font-size: 12px;
}
.codex-usage-menu .details .status.live { color: #6ccb5f; }
.codex-usage-menu .details .status.stale { color: #ffc83d; }
.codex-usage-menu .details .error {
    color: #ff6b6b;
    font-size: 11px;
    max-height: 30px;
    padding-top: 5px;
}

/* Usage-limit reset credits page */
.codex-usage-menu .reset-credits-count {
    color: rgba(255, 255, 255, 0.55);
    font-size: 11px;
}
.codex-usage-menu .reset-credit-card {
    background-color: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.09);
    border-radius: 5px;
    min-height: 44px;
    max-height: 44px;
    padding: 6px 10px;
}
.codex-usage-menu .reset-credit-title {
    color: rgba(255, 255, 255, 0.9);
    font-size: 12px;
    font-weight: 600;
}
.codex-usage-menu .reset-credit-expiration {
    color: rgba(255, 255, 255, 0.52);
    font-size: 11px;
}

/* Models page */
.codex-usage-menu .model-row {
    min-height: 27px;
    max-height: 27px;
}
.codex-usage-menu .model-name {
    color: rgba(255, 255, 255, 0.82);
    font-size: 12px;
    min-width: 96px;
    max-width: 96px;
}
.codex-usage-menu .model-value {
    color: rgba(255, 255, 255, 0.65);
    font-size: 12px;
    min-width: 52px;
    max-width: 52px;
}
.codex-usage-menu .model-bar {
    background-color: rgba(255, 255, 255, 0.11);
    border-radius: 3px;
    min-height: 7px;
    max-height: 7px;
}
.codex-usage-menu .model-bar .fill { background-color: #7d88e8; border-radius: 3px; }
.codex-usage-menu .row-2 .model-bar .fill { background-color: #b87ae7; }
.codex-usage-menu .row-3 .model-bar .fill { background-color: #e49ada; }
.codex-usage-menu .row-4 .model-bar .fill { background-color: #7eb5e8; }
.codex-usage-menu .row-5 .model-bar .fill { background-color: #7bc7a4; }

/* Activity page */
.codex-usage-menu .activity-header { padding-bottom: 7px; }
.codex-usage-menu .month-label {
    color: #ffffff;
    font-size: 12px;
    font-weight: 600;
    min-width: 106px;
    max-width: 106px;
}
.codex-usage-menu .heatmap .weekday {
    color: rgba(255, 255, 255, 0.5);
    font-size: 11px;
    min-width: 20px;
    max-width: 20px;
    padding-bottom: 2px;
}
.codex-usage-menu .history-note {
    color: rgba(255, 255, 255, 0.5);
    font-size: 11px;
    padding-top: 6px;
}
.codex-usage-menu .heatmap .cell {
    background-color: rgba(255, 255, 255, 0.08);
    border-radius: 3px;
    min-width: 20px;
    max-width: 20px;
    min-height: 20px;
    max-height: 20px;
}
.codex-usage-menu .heatmap .cell.level-1 { background-color: #244f2b; }
.codex-usage-menu .heatmap .cell.level-2 { background-color: #34713b; }
.codex-usage-menu .heatmap .cell.level-3 { background-color: #50a653; }
.codex-usage-menu .heatmap .cell.level-4 { background-color: #79d677; }
.codex-usage-menu .heatmap .cell.future,
.codex-usage-menu .heatmap .cell.outside { background-color: transparent; }
.codex-usage-menu .heatmap .cell.unavailable {
    background-color: transparent;
    border: 1px solid rgba(255, 255, 255, 0.08);
}
```

## Solución de problemas

- `Codex CLI was not found`: install Codex, add it to `PATH`, o set `codex_path` to its full path.
- `--` o a stale warning: run `codex` in a terminal y complete ChatGPT login, then middle-click el widget.
- Shared/public configuration: do not bundle a user's `.codex` directory o credentials. Each user must install y sign in to Codex under their own Windows account.
