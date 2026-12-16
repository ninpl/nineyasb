<a id="widget-copilot"></a>
# Widget: Copilot

Muestra estadísticas de GitHub Copilot.

> **Nota:** Este widget requiere una suscripción **GitHub Copilot Pro**, **Pro+** o **Max**. El nivel gratuito no es compatible debido a las limitaciones de la API.

<a id="features"></a>
## Funciones

- **Seguimiento de créditos de IA:** muestra el consumo y el límite en la barra de estado.
- **Umbrales por color:** avisa visualmente cuando te acercas al límite.
- **Detailed Menu**:
  - Barra de progreso del consumo.
  - Desglose del gasto (incluido, excedente y coste total).
  - Consumo por modelo de IA (Claude, GPT-4, Gemini, etc.).
  - Gráfico de consumo diario desde el inicio del mes.
- **Planes compatibles:** Pro (1500 créditos), Pro+ (7000 créditos) y Max (20 000 créditos); se configura mediante `plan`.
- **Actualización automática:** intervalo configurable.

## Requisitos

- Suscripción individual **GitHub Copilot Pro**, **Pro+** o **Max**.
  - *Nota:* No se admiten suscripciones facturadas a una organización (como **Copilot Business** o **Copilot Enterprise**), ya que sus métricas se administran a nivel de organización y no se pueden consultar desde una cuenta personal.

## Autenticación

El widget de Copilot admite tres métodos de autenticación:

1. **Inicio de sesión OAuth (recomendado):** deja vacía la opción `token`. Al hacer clic en el widget, se abrirá un cuadro para autorizar el acceso a GitHub desde el navegador. El token se guarda automáticamente y se conserva al reiniciar.

2. **Token de acceso personal con permisos específicos:** créalo en [la configuración de tokens de GitHub](https://github.com/settings/personal-access-tokens/new), asígnale el permiso de cuenta **Plan (read)** y pégalo en la opción `token`.

3. **Variable de entorno:** define `token: env` y establece `YASB_COPILOT_TOKEN` con el valor del token.

### Almacenamiento del token

Los tokens OAuth se guardan en `%LOCALAPPDATA%\YASB\github_copilot_token`. Para cerrar sesión, elimina este archivo y reinicia YASB.

## Configuración

```yaml
copilot:
  type: "yasb.copilot.CopilotWidget"
  options:
    label: "{icon}"
    label_alt: "{used}/{allowance}"
    token: "github_pat_xxxxxxxxxxxx"
    plan: "pro" #Set your plan "pro", "pro_plus" or "max"
    tooltip: true
    update_interval: 120
    icons:
      copilot: "\uf113"
      error: "\uf071"
    thresholds:
      warning: 75
      critical: 90
    menu:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "System"
      alignment: "right"
      direction: "down"
      offset_top: 6
      offset_left: 0
      chart: true
```

### Opciones

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `label` | string | `"{icon}"` | Label format para el bar. Supports `{icon}`, `{used}`, `{allowance}`, `{percentage}`, `{total_cost}`, `{additional_usage}`, `{status}`, `{reset_date}` |
| `label_alt` | string | `"{used}/{allowance}"` | Alternative label (toggle con right-click) |
| `token` | string | `""` | GitHub token. Leave empty to use OAuth sign-in, o set to `"env"` to read de `YASB_COPILOT_TOKEN` env var |
| `plan` | string | `"pro"` | Your Copilot plan: `"pro"` (1,500 credits), `"pro_plus"` (7,000 credits) o `"max"` (20,000 credits) |
| `tooltip` | boolean | `true` | Show tooltip al pasar el cursor |
| `update_interval` | integer | `3600` | Refresh interval en segundos |
| `icons.copilot` | string | `"\uf4b8"` | Icon para Copilot (main widget y empty state) |
| `icons.error` | string | `"\uf4b9"` | Icon para error display |
| `thresholds.warning` | integer | `75` | Percentage threshold para warning state |
| `thresholds.critical` | integer | `90` | Percentage threshold para critical state |
| `menu` | dict | see [Menu](#menu) | Popup menu options. `chart` enables el daily usage chart (set to `false` to skip daily API calls) |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md) |
| `callbacks` | dict | [Ver más abajo](#callbacks) | Mouse callbacks, see [Callbacks](#callbacks) |

<a id="menu"></a>
### Menú

The `menu` option controls el popup. All keys son optional, el values below son el defaults.

```yaml
menu:
  blur: true
  round_corners: true
  round_corners_type: "normal" # "normal" or "small"
  border_color: "System"
  alignment: "right"           # "left", "center" or "right"
  direction: "down"            # "up" or "down"
  offset_top: 6
  offset_left: 0
  chart: true
```

<a id="callbacks"></a>
## Acciones de retorno

| Callback | Descripción |
|----------|-------------|
| `toggle_label` | Toggle between main y alt label |
| `toggle_popup` | Show/hide el detailed menu |
| `refresh` | Manually refresh data de API |
| `do_nothing` | Do nothing |

```yaml
callbacks:
  on_left: "toggle_popup"
  on_middle: "do_nothing"
  on_right: "toggle_label"
```

<a id="environment-variables"></a>
### Variables de entorno

Puedes utilizar una variable de entorno para no escribir el token directamente en la configuración:

```yaml
token: "env"
```

Después, configura esta variable de entorno:
- `YASB_COPILOT_TOKEN` - Your GitHub fine-grained PAT

> **Nota:** El nombre de usuario se detecta automáticamente a partir del token. Debes ajustar la opción `plan` a tu suscripción (`"pro"`, `"pro_plus"` o `"max"`), ya que la API de GitHub no proporciona esa información.

## Marcadores de etiquetas

Puedes usar los siguientes marcadores en `label` y `label_alt`:

| Marcador | Descripción |
|-------------|-------------|
| `{icon}` | Icono de Copilot |
| `{used}` | Créditos de IA utilizados este mes |
| `{allowance}` | Límite mensual de créditos según el plan |
| `{percentage}` | Porcentaje de uso |
| `{total_cost}` | Coste total de los créditos consumidos este mes |
| `{additional_usage}` | Créditos adicionales utilizados por encima del límite |
| `{status}` | Connection status (`active` o `inactive`) |
| `{reset_date}` | Cycle reset date (e.g. `Jul 01`) |

## Styling

<a id="widget-classes"></a>
### Clases del widget

```css
/* Main widget container */
.copilot-widget {}
.copilot-widget .widget-container {}
.copilot-widget .label {}
.copilot-widget .label.alt {}
.copilot-widget .icon {}

/* Warning/critical states (applied when usage exceeds thresholds) */
.copilot-widget .label.warning {}
.copilot-widget .label.critical {}
.copilot-widget .icon.warning {}
.copilot-widget .icon.critical {}
```

### Clases del menú

```css
/* Menu container */
.copilot-menu {}

/* Header */
.copilot-menu .header {}

/* Section containers */
.copilot-menu .section {}
.copilot-menu .progress-section {}
.copilot-menu .spending-section {}
.copilot-menu .model-section {}
.copilot-menu .chart-section {}
.copilot-menu .error-section {}
.copilot-menu .section-title {}

/* Progress section */
.copilot-menu .progress-bar {}
.copilot-menu .progress-bar .fill {}
.copilot-menu .progress-bar.warning {}
.copilot-menu .progress-bar.warning .fill {}
.copilot-menu .progress-bar.critical {}
.copilot-menu .progress-bar.critical .fill {}
.copilot-menu .usage-count {}
.copilot-menu .usage-percent {}
.copilot-menu .reset-date {}

/* Spending section */
.copilot-menu .stat-row {}
.copilot-menu .stat-row.total {}
.copilot-menu .stat-label {}
.copilot-menu .stat-value {}

/* Model section - each model gets model-0 to model-4 class */
.copilot-menu .model-usage-row {}
.copilot-menu .model-name {}
.copilot-menu .model-count {}
.copilot-menu .progress-bar.model-0 .fill {}
.copilot-menu .progress-bar.model-1 .fill {}
.copilot-menu .progress-bar.model-2 .fill {}
.copilot-menu .progress-bar.model-3 .fill {}
.copilot-menu .progress-bar.model-4 .fill {}

/* Chart section - use 'color' property for line/fill color */
.copilot-menu .usage-chart {}

/* Error section */
.copilot-menu .error-icon {}
.copilot-menu .error-message {}

/* Empty/loading state */
.copilot-menu .empty-icon {}
.copilot-menu .empty-message {}
```

## Ejemplo de estiloss

```css
/* Bar widget */
.copilot-widget .icon {
    font-size: 14px;
    padding-right: 1px;
}
.copilot-widget .label.warning,
.copilot-widget .icon.warning {
    color: #f59e0b;
}
.copilot-widget .label.critical,
.copilot-widget .icon.critical {
    color: #ffba44;
}
/* Menu container */
.copilot-menu {
    background: rgba(24, 25, 27, 0.5);
    min-width: 400px;
}

/* Header */
.copilot-menu .header {
    font-size: 18px;
    font-weight: 400;
    font-family: 'Segoe UI';
    padding: 12px 0 12px 12px;
    color: white;
}

/* Section containers */
.copilot-menu .section {
    background-color: rgba(0, 0, 0, 0.2);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 14px;
    margin: 6px 12px;
}
.copilot-menu .section.progress-section{
    background-color:transparent;
    border: none
}

.copilot-menu .section-title {
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 12px;
    margin-left: -3px;
    color: #fff;
    font-family: 'Segoe UI';
}
.copilot-menu .section.progress-section .section-title {
    margin-bottom: 0;
    margin-left: 0;
}
/* Progress bar - track (background) */
.copilot-menu .progress-bar {
    background-color: rgba(255, 255, 255, 0.1);
    border-radius: 4px;
}

/* Progress bar - fill (foreground) */
.copilot-menu .progress-bar .fill {
    background-color: #6366f1;
    border-radius: 4px;
}

/* Progress bar states */
.copilot-menu .progress-bar.warning .fill {
    background-color: #f59e0b;
}

.copilot-menu .progress-bar.critical .fill {
    background-color: #ef4444;
}

/* Progress section text */
.copilot-menu .usage-count {
    font-size: 12px;
    color: #b1b1b1;
    font-family: 'Segoe UI';
    font-weight: 600;
}

.copilot-menu .usage-percent {
    font-size: 12px;
    color: #b1b1b1;
    font-family: 'Segoe UI';
    font-weight: 600;
}

.copilot-menu .reset-date {
    font-size: 11px;
    color: #b1b1b1;
    font-family: 'Segoe UI';
    font-weight: 600;
}

/* Spending section */
.copilot-menu .stat-label {
    color: #b1b1b1;
    font-family: 'Segoe UI';
    font-weight: 600;
    font-size: 12px;
}

.copilot-menu .stat-value {
    color: #b1b1b1;
    font-family: 'Segoe UI';
    font-weight: 600;
    font-size: 12px;
}

.copilot-menu .stat-row.total .stat-value {
    font-weight: 600;
    font-family: 'Segoe UI';
    font-size: 12px;
    color: #10b981;
}
/* Model section - different colors for each model */
.copilot-menu .model-name {
    color: #b1b1b1;
    font-weight: 600;
    font-family: 'Segoe UI';
    font-size: 12px;
}

.copilot-menu .model-count {
    color: #b1b1b1;
    font-weight: 600;
    font-family: 'Segoe UI';
    font-size: 12px;
}

.copilot-menu .progress-bar.model-0 .fill {
    background-color: #6366f1;
}

.copilot-menu .progress-bar.model-1 .fill {
    background-color: #8b5cf6;
}

.copilot-menu .progress-bar.model-2 .fill {
    background-color: #ec4899;
}

.copilot-menu .progress-bar.model-3 .fill {
    background-color: #f59e0b;
}

.copilot-menu .progress-bar.model-4 .fill {
    background-color: #10b981;
}

/* Chart - line and fill color controlled by 'color' property */
 .copilot-menu .usage-chart {
    color: #6366f1;
}

/* Error section */
.copilot-menu .error-section {
    background:transparent;
    border: none;
    padding: 32px 0;
}

.copilot-menu .error-icon {
    color: #c0c0c0;
    font-size: 88px;
}

.copilot-menu .error-message {
    color: #c0c0c0;
    font-size: 14px;
    font-weight: 600;
    font-family: 'Segoe UI';
}

/* Empty/loading state */
.copilot-menu .empty-icon {
    padding-top: 32px;
    color: #c0c0c0;
    font-size: 88px;
}

.copilot-menu .empty-message {
    color: #c0c0c0;
    font-size: 14px;
    font-weight: 600;
    font-family: 'Segoe UI';
    padding-bottom: 32px;
}
```

## Vista previa del widget
![Copilot YASB Widget](../assets/a3f72e91-8dc4b5a0-e6f1-9c82-7d0e45f8a1b693c2.png)
