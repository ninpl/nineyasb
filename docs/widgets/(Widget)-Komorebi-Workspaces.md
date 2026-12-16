# Widget: Espacios de trabajo de Komorebi
Muestra los espacios de trabajo de Komorebi.

| Opción | Tipo | Predeterminado | Descripción |
|----------------------------|---------|--------------------------|-----------------------------------------------------------------------------|
| `label_offline`          | string  | `'Komorebi Offline'`     | Etiqueta que se muestra cuando Komorebi no está conectado.                              |
| `label_workspace_btn`    | string  | `'{index}'`              | Plantilla de texto de los botones de los espacios de trabajo.                                    |
| `label_workspace_active_btn` | string | `'{index}'`              | Plantilla de texto del botón del espacio de trabajo activo.                          |
| `label_workspace_populated_btn` | string | `'{index}'`              | Plantilla de texto del botón de un espacio de trabajo ocupado.                          |
| `label_default_name`       | string  | `''`                     | Nombre predeterminado de los espacios de trabajo.                                            |
| `label_float_override`     | string  | `'Override Active'`                     | Etiqueta que se muestra cuando la anulación del modo flotante de Komorebi está activa. |
| `toggle_workspace_layer`  | dict    | [Ver más abajo](#toggle-workspace-layer-options) | Controla el cambio entre las capas de mosaico y flotante.  |
| `app_icons`    | dict    | [Ver más abajo](#app-icons-options) | Controla la visualización de los iconos de las aplicaciones abiertas en cada espacio de trabajo. |
| `hide_if_offline`       | boolean | `false`         | Indica si se oculta el widget cuando Komorebi no está conectado.                          |
| `label_zero_index`        | boolean | `false`    | Indica si la numeración de los espacios de trabajo empieza en cero.                    |
| `hide_empty_workspaces`  | boolean | `false`      | Indica si se ocultan los espacios de trabajo vacíos.                                           |
| `enable_scroll_switching` | boolean | `false`      | Activa el cambio de espacio de trabajo con la rueda del ratón.                                 |
| `reverse_scroll_direction` | boolean | `false`      | Invierte la dirección de desplazamiento.                                                  |

<a id="toggle-workspace-layer-options"></a>
## Opciones para alternar la capa de espacios de trabajo

La opción `toggle_workspace_layer` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
toggle_workspace_layer:
  enabled: false
  tiling_label: "Tiling"
  floating_label: "Floating"
```

<a id="app-icons-options"></a>
## Opciones de iconos de aplicaciones

La opción `app_icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
app_icons:
  enabled_populated: false
  enabled_active: false
  size: 16
  max_icons: 0
  hide_label: false
  hide_duplicates: false
  hide_floating: false
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
komorebi_workspaces:
  type: "komorebi.workspaces.WorkspaceWidget"
  options:
    label_offline: "Komorebi Offline"
    label_workspace_btn: "\udb81\udc3d"
    label_workspace_active_btn: "\udb81\udc3e"
    label_workspace_populated_btn: "\udb81\udc3e"
    label_default_name: ""
    label_zero_index: false
    hide_empty_workspaces: false
    hide_if_offline: false
    toggle_workspace_layer:
      enabled: false
      tiling_label: "Tiling"
      floating_label: "Floating"
    app_icons:
      enabled_populated: false
      enabled_active: false
      size: 12
      max_icons: 0
      hide_label: false
      hide_duplicates: false
      hide_floating: false
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label_offline:** Etiqueta que se muestra cuando Komorebi no está conectado.
- **label_workspace_btn:** Formato de texto para workspace buttons, can be icon, {name} o {index}.
- **label_workspace_active_btn:** Formato de texto para el active workspace button, can be icon, {name} o {index}.
- **label_workspace_populated_btn:** Formato de texto para el populated workspace button, can be icon, {name} o {index}.
- **label_default_name:** Nombre predeterminado de los espacios de trabajo.
- **label_float_override:** Etiqueta que se muestra when Komorebi es Float Override Active.
- **toggle_workspace_layer:** Controla el cambio entre las capas de mosaico y flotante.
  - **enabled:** Si se debe activar el workspace layer toggle functionality.
  - **tiling_label:** Etiqueta que se muestra para el tiling layer.
  - **floating_label:** Etiqueta que se muestra para el floating layer.
- **app_icons:** Controla la visualización de los iconos de las aplicaciones abiertas en cada espacio de trabajo.
  - **enabled_populated:** Si se debe mostrar app icons in populated workspaces.
  - **enabled_active:** Si se debe mostrar app icons in el active workspace.
  - **size:** El tamaño de el app icons.
  - **max_icons:** La cantidad máxima de app icons to display (0 para no limit).
  - **hide_label:** Whether to hide el label of el workspace buttons that app icons son displayed.
  - **hide_duplicates:** Whether to hide duplicate app icons.
  - **hide_floating:** Whether to hide floating window app icons.
- **hide_if_offline:** Indica si se oculta el widget cuando Komorebi no está conectado.
- **label_zero_index:** Indica si la numeración de los espacios de trabajo empieza en cero.
- **hide_empty_workspaces:** Indica si se ocultan los espacios de trabajo vacíos.
- **enable_scroll_switching:** Activa el cambio de espacio de trabajo con la rueda del ratón.
- **reverse_scroll_direction:** Invierte la dirección de desplazamiento.

## Estilos
```css
.komorebi-workspaces {} /*Style for widget.*/
.komorebi-workspaces .offline-status {} /*Style for offline status text.*/
.komorebi-workspaces .widget-container {} /*Style for widget container.*/
.komorebi-workspaces .ws-btn {} /*Style for buttons.*/
.komorebi-workspaces .ws-btn.empty {} /*Style for empty workspace buttons.*/
.komorebi-workspaces .ws-btn.populated {} /*Style for buttons which contain window and are not empty.*/
.komorebi-workspaces .ws-btn.active {} /*Style for the active workspace button.*/
.komorebi-workspaces .ws-btn.boton-1 {} /*Style for first button.*/
.komorebi-workspaces .ws-btn.boton-2 {} /*Style for second  button.*/
.komorebi-workspaces .float-override {} /*Style for float override text and icon.*/
.komorebi-workspaces .workspace-layer {} /*Style for workspace layer text and icon.*/
.komorebi-workspaces .workspace-layer.tiling {} /*Style for workspace layer text and icon when in tiling mode.*/
.komorebi-workspaces .workspace-layer.floating {} /*Style for workspace layer text and icon when in floating mode.*/
```
If `app_icons` es enabled (either `enabled_populated` o `enabled_active`), you can't use `.ws-btn` to style label. Add el following styles:
```css
.komorebi-workspaces .ws-btn .label {} /*Style for label text in buttons.*/
.komorebi-workspaces .ws-btn.populated .label {} /*Style for label text in populated buttons.*/
.komorebi-workspaces .ws-btn.active .label {} /*Style for label text in active buttons.*/
.komorebi-workspaces .ws-btn .icon {} /*Style for icon in buttons.*/
.komorebi-workspaces .ws-btn .icon-1 {} /*Style for icon in first button.*/
.komorebi-workspaces .ws-btn .icon-2 {} /*Style for icon in second button.*/
.komorebi-workspaces .ws-btn.active .icon {} /*Style for icon in active buttons.*/
```

> [!NOTE]
> Puedes usar `button-x` para aplicar estilos a cada botón por separado. `x` representa el índice del botón.
> Si `app_icons` está activado, puedes usar `icon-x` para aplicar estilos a cada icono por separado. `x` representa el índice del icono.
