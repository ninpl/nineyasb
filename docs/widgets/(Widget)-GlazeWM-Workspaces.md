# Widget: Espacios de trabajo de GlazeWM
Muestra los espacios de trabajo de GlazeWM.

| Opción | Tipo | Predeterminado | Descripción |
|--------------------------|---------|--------------------------------------------------|-----------------------------------------------------------------------------|
| `offline_label`          | string  | `'GlazeWM Offline'`                              | Etiqueta que se muestra cuando GlazeWM no está conectado.                               |
| `populated_label`        | string  | `None`                                       | Etiqueta opcional para los espacios de trabajo ocupados.                                    |
| `empty_label`            | string  | `None`                                       | Etiqueta opcional para los espacios de trabajo vacíos.                                        |
| `active_populated_label` | string  | `None`                                       | Etiqueta opcional para el espacio de trabajo activo que contiene ventanas.    |
| `active_empty_label`     | string  | `None`                                       | Etiqueta opcional para el espacio de trabajo activo vacío. |
| `focused_populated_label`| string  | `None`                                       | Etiqueta opcional para el espacio de trabajo enfocado que contiene ventanas. Si no se define, se usa `active_populated_label`.  |
| `focused_empty_label`    | string  | `None`                                       | Etiqueta opcional para el espacio de trabajo enfocado que está vacío. Si no se define, se usa `active_empty_label`. |
| `hide_if_offline`        | boolean | `false`                                          | Indica si se oculta el widget cuando GlazeWM no está conectado.                    |
| `monitor_exclusive`      | boolean | `true`                                           | Con `true`, muestra los espacios de trabajo del monitor actual. Con `false`, reúne los espacios activos de GlazeWM IPC y los muestra en todas las barras. |
| `glazewm_server_uri`     | string  | `'ws://localhost:6123'`                          | URI opcional del servidor GlazeWM.                                                |
| `enable_scroll_switching` | boolean | `true`      | Activa el cambio de espacio de trabajo con la rueda del ratón.                                 |
| `reverse_scroll_direction` | boolean | `false`      | Invierte la dirección de desplazamiento.                                                  |
| `app_icons`    | dict    | [Ver más abajo](#app-icons-options) | Controla la visualización de los iconos de las aplicaciones abiertas en cada espacio de trabajo. Si `enabled_focused` no tiene un valor booleano, se usa `enabled_active`.  |

<a id="app-icons-options"></a>
## Opciones de iconos de aplicaciones

La opción `app_icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
app_icons:
  enabled_populated: false
  enabled_active: false
  enabled_focused: null
  size: 16
  max_icons: 0
  hide_label: false
  hide_duplicates: false
  hide_floating: false
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
glazewm_workspaces:
  type: "glazewm.workspaces.GlazewmWorkspacesWidget"
  options:
    offline_label: "GlazeWM Offline"
    hide_if_offline: false
    monitor_exclusive: true
    enable_scroll_switching: true
    app_icons:
      enabled_populated: false
      enabled_active: false
      size: 16
      max_icons: 0
      hide_label: false
      hide_duplicates: false
      hide_floating: false

    # By default workspace names are fetched from GlazeWM and "display_name" option takes priority over "name".
    # However, you can customize populated and empty labels here using {name} and {display_name} placeholders if needed.
    # {name} will be replaced with workspace name (index) from GlazeWM.
    # {display_name} will be replaced with workspace display_name from GlazeWM.

    # populated_label: "{name} {display_name} \uebb4"
    # empty_label: "{name} {display_name} \uebb5"
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **offline_label:** Etiqueta que se muestra cuando GlazeWM no está conectado.
- **populated_label:** Etiqueta opcional para los espacios de trabajo ocupados. Si no se define, se usa el `name` o `display_name` de GlazeWM.
- **empty_label:** Etiqueta opcional para los espacios de trabajo vacíos. Si no se define, se usa el `name` o `display_name` de GlazeWM.
- **active_populated_label:** Etiqueta opcional para el espacio de trabajo activo que contiene ventanas. Si no se define, se usa el `name` o `display_name` de GlazeWM.
- **active_empty_label:** Etiqueta opcional para el espacio de trabajo activo vacío. Si no se define, se usa el `name` o `display_name` de GlazeWM.
- **focused_populated_label:** Etiqueta opcional para el espacio de trabajo enfocado que contiene ventanas. Si no se define, se usa **active_populated_label** y, si tampoco está definido, el `name` o `display_name` de GlazeWM.
- **focused_empty_label:** Etiqueta opcional para el espacio de trabajo enfocado sin ventanas. Si no se define, se usa **active_empty_label** y, si tampoco está definido, el `name` o `display_name` de GlazeWM.
- **hide_if_offline:** Indica si se oculta el widget cuando GlazeWM no está conectado.
- **monitor_exclusive:** Si está activada (predeterminado), muestra los espacios de trabajo del monitor correspondiente. Si se desactiva, el widget muestra en todas las barras los espacios de trabajo activos recibidos por IPC de GlazeWM y resalta el que tiene el foco global según el estado de foco de IPC.
- **glazewm_server_uri:** URI opcional del servidor de GlazeWM, por si cambia en la configuración de GlazeWM.
- **enable_scroll_switching:** Activa el cambio de espacio de trabajo con la rueda del ratón.
- **reverse_scroll_direction:** Invierte la dirección del desplazamiento al cambiar de espacio de trabajo.
- **app_icons:** Controla la visualización de los iconos de las aplicaciones abiertas en cada espacio de trabajo.
  - **enabled_populated:** Indica si se muestran los iconos de aplicaciones en los espacios de trabajo ocupados.
  - **enabled_active:** Indica si se muestran los iconos de aplicaciones en el espacio de trabajo activo.
  - **enabled_focused:** Indica si se muestran los iconos de aplicaciones en el espacio de trabajo enfocado. Si no se define, se usa **enabled_active**.
  - **size:** Tamaño de los iconos de las aplicaciones.
  - **max_icons:** La cantidad máxima de app icons to display (0 para no limit).
  - **hide_label:** Whether to hide el label of el workspace buttons that app icons son displayed.
  - **hide_duplicates:** Whether to hide duplicate app icons.
  - **hide_floating:** Whether to hide floating window app icons.

## Nota sobre los nombres de espacios de trabajo
En la configuración de GlazeWM, usa `"1"`, `"2"`, `"3"`, etc. como valor de `name` del espacio de trabajo; no uses texto personalizado. Así se ordenarán correctamente los espacios.

Para asignar un nombre personalizado a cada espacio, usa `display_name`.

**Ejemplo:**

```yaml
workspaces:
  - name: "1"
    display_name: "Work" # Optional
  - name: "2"
    display_name: "Browser" # Optional
  - name: "3"
    display_name: "Music" # Optional
  # and so on...
```

## Estilos
```css
.glazewm-workspaces {} /*Style for widget.*/
.glazewm-workspaces .ws-btn {} /*Style for workspace buttons.*/
.glazewm-workspaces .ws-btn.active_populated {} /*Style for active populated workspace button.*/
.glazewm-workspaces .ws-btn.active_empty {} /*Style for active empty workspace button.*/
.glazewm-workspaces .ws-btn.focused_populated {} /*Style for focused populated workspace button.*/
.glazewm-workspaces .ws-btn.focused_empty {} /*Style for focused empty workspace button.*/
.glazewm-workspaces .ws-btn.populated {} /*Style for populated workspace button.*/
.glazewm-workspaces .ws-btn.empty {} /*Style for empty workspace button.*/
.glazewm-workspaces .offline-status {} /*Style for offline status label.*/
```
Note: `focused_populated` y `focused_empty` MUST COME AFTER `active_populated` y `active_empty`, respectively, otherwise el `active_*` classes will override any CSS conflicting properties set by their `focused_*` counterparts. Any property that you do not want el `focused_*` classes to inherit de their `active_*` counterparts will need to be set to an explicit value o **unset** if you both do not want to inherit a specific property y you do not want to set it to something.

If `app_icons` es enabled (either `enabled_populated`, `enabled_active`, o `enabled_focused`), el following styles son available:
```css
.glazewm-workspaces .ws-btn .label {} /*Style for workspace label in buttons.*/
.glazewm-workspaces .ws-btn .icon {} /*Style for icon in buttons.*/
.glazewm-workspaces .ws-btn .icon-1 {} /*Style for icon in first button in a workspace.*/
.glazewm-workspaces .ws-btn .icon-2 {} /*Style for icon in second button in a workspace.*/
...
```

## Ejemplo de CSS
```css
.glazewm-workspaces {
    margin: 0;
}

.glazewm-workspaces .ws-btn {
    font-size: 14px;
    background-color: transparent;
    border: none;
    padding: 0px 4px 0px 4px;
    margin: 0 2px 0 2px;
    color: #CDD6F4;
}

.glazewm-workspaces .ws-btn.active_populated {
    color: #C2DAF7;
    background-color: #727272;
}
.glazewm-workspaces .ws-btn.active_empty {
    color: #7D8B9D;
    background-color: #727272;
}

.glazewm-workspaces .ws-btn.populated {
    color: #C2DAF7;
}

.glazewm-workspaces .ws-btn.empty {
    color: #7D8B9D;
}

.glazewm-workspaces .ws-btn:hover,
.glazewm-workspaces .ws-btn.populated:hover,
.glazewm-workspaces .ws-btn.empty:hover {
    background-color: #727272;
}
```
