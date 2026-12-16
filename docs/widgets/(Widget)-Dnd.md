# Configuración del widget: Do Not Disturb

Consulta y cambia el modo de concentración de Windows.

| Opción | Tipo | Predeterminado | Descripción |
| :--- | :--- | :--- | :--- |
| `label` | `str` | `"{icon}"` | Texto principal que muestra el widget. |
| `label_alt` | `str` | `"{icon} {status}"` | Texto alternativo que se muestra al ejecutar la acción `toggle_label`. |
| `class_name` | `str` | `""` | Clase CSS personalizada para el contenedor del widget. |
| `tooltip` | `bool` | `true` | Indica si se muestra una ayuda emergente con el estado al pasar el cursor. |
| `default_active_mode` | `str` | `"priority"` | Modo que se activa al cambiar desde «desactivado». Valores válidos: `"priority"` y `"alarms"`. |
| `callbacks` | `dict` | [Ver más abajo](#callbacks) | Acciones personalizadas del ratón asociadas a funciones del widget. |
| `icons` | `dict` | [Ver más abajo](#icons-options) | Diccionario que asigna a cada estado una cadena de icono o de fuente. |

<a id="icons-options"></a>
## Opciones de iconos

La opción `icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
icons:
  disabled: "\uf0f3"
  priority: "\uf186"
  alarms: "\uf1f6"
```

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_status"
  on_middle: "do_nothing"
  on_right: "cycle_status"
```

Acciones disponibles:

- `toggle_label` - Toggles between `label` y `label_alt`.
- `toggle_status` - Toggles between "disabled" y el most recent active restricted mode ("priority" o "alarms").
- `cycle_status` - Cycles el mode sequentially: `disabled` -> `priority` -> `alarms` -> `disabled`.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

## Marcadores de etiquetas

The `label` y `label_alt` options support el following placeholders:

| Placeholder | Output Example | Descripción |
| :--- | :--- | :--- |
| `{icon}` | `\uf0f3` | Icono correspondiente al estado actual. |
| `{status}` | `disabled`, `priority` o `alarms` | Identificador textual del estado actual. |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
dnd:
  type: "yasb.dnd.DndWidget"
  options:
    label: "{icon}"
    label_alt: "{icon} {status}"
    default_active_mode: "priority"
    callbacks:
      on_left: "toggle_status"
      on_right: "cycle_status"
    icons:
      disabled: "\uf0f3"
      priority: "\uf186"
      alarms: "\uf1f6"
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label**: Texto principal que muestra el widget. Puedes usar marcadores como `{icon}` y `{status}`.
- **label_alt**: Texto alternativo que se muestra al ejecutar la acción `toggle_label`.
- **class_name**: Clase CSS adicional del contenedor para aplicar estilos personalizados.
- **tooltip**: Indica si se muestra una ayuda emergente al pasar el cursor.
- **default_active_mode**: Modo que se activa la primera vez que se cambia desde `disabled`. Las opciones válidas son `"priority"` y `"alarms"`. En Windows 11, `priority` es el valor predeterminado.
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **icons**: Diccionario que asigna a cada estado una cadena de icono o de fuente. It contains:
  - **disabled**: Icono que se muestra cuando No molestar está desactivado.
  - **priority**: Icono que se muestra cuando está activo «Solo prioridad».
  - **alarms**: Icono que se muestra cuando está activo «Solo alarmas».

> **Nota:** En Windows 11, el botón nativo de No molestar de la barra de tareas solo alterna entre `disabled` (desactivado) y `priority` (activado). El estado `alarms` normalmente solo se activa desde Configuración de Windows o mediante la acción `cycle_status` de este widget.

## Estilos

```css
.dnd-widget {}
.dnd-widget .widget-container {}
.dnd-widget .widget-container .label {}
.dnd-widget .widget-container .label.alt {}
.dnd-widget .widget-container .icon {}
/* Status classes */
.dnd-widget .widget-container .label.status-disabled {}
.dnd-widget .widget-container .label.status-priority {}
.dnd-widget .widget-container .label.status-alarms {}
.dnd-widget .widget-container .icon.status-disabled {}
.dnd-widget .widget-container .icon.status-priority {}
.dnd-widget .widget-container .icon.status-alarms {}
```

## Ejemplo de estilos

```css
.dnd-widget {
    padding: 0 8px;
}

.dnd-widget .icon {
    font-size: 14px;
    margin-right: 6px;
}

.dnd-widget .label {
    font-size: 13px;
    color: #e0e0e0;
}

/* Disabled - Green */
.dnd-widget .icon.status-disabled {
    color: #a6e3a1;
}
.dnd-widget .label.status-disabled {
    color: #a6e3a1;
}

/* Priority Only - Yellow */
.dnd-widget .icon.status-priority {
    color: #f9e2af;
}
.dnd-widget .label.status-priority {
    color: #f9e2af;
}

/* Alarms Only - Red */
.dnd-widget .icon.status-alarms {
    color: #f38ba8;
}
.dnd-widget .label.status-alarms {
    color: #f38ba8;
}
```
