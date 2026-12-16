# Widget: Modo de teclas de GlazeWM
Indica el modo de teclas de GlazeWM.

| Opción | Tipo | Predeterminado | Descripción |
|------------------|----------|--------------------------------|-----------------------------------------------------------------------------|
| `label`             | string  | `'<span>{icon}</span> {binding_mode}'` | Plantilla de texto para el modo de teclas. Puedes usar `{binding_mode}` para insertar el modo activo. |
| `label_alt`         | string  | `'<span>{icon}</span> Current mode: {binding_mode}'` | Plantilla alternativa para el modo de teclas. |
| `glazewm_server_uri` | string | `'ws://localhost:6123'` | URI opcional del servidor GlazeWM. |
| `hide_if_no_active` | boolean  | `true` | Oculta el widget cuando no hay ningún modo de teclas activo. |
| `label_if_no_active` | string | `"No binding mode active"` | Etiqueta que se muestra cuando no hay ningún modo de teclas activo. |
| `default_icon` | string | `'\uf071'` | Icono predeterminado para los modos de teclas que no tengan otro icono definido. |
| `icons` | dict | `{'none': '', 'resize': '\uf071', 'pause': '\uf28c'}` | Iconos para cada modo de teclas. Si no se define un icono para un modo, se usa `default_icon`. |
| `binding_modes_to_cycle_through` | list | `['none', 'resize', 'pause']` | Nombres de los modos de teclas que recorren las acciones `next_binding_mode` y `prev_binding_mode`. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks` | dict | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el widget. |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "next_binding_mode"
  on_middle: "toggle_label"
  on_right: "disable_binding_mode"
```

Acciones disponibles:

- `toggle_label` - Toggles el label of el widget.
- `disable_binding_mode` - Disables el binding mode.
- `next_binding_mode` - Switches to el next binding mode.
- `prev_binding_mode` - Switches to el previous binding mode.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
glazewm_binding_mode:
    type: "glazewm.binding_mode.GlazewmBindingModeWidget"
    options:
      hide_if_no_active: false
      label_if_no_active: "No binding mode active"
      default_icon: "\uf071"
      icons:
        none: ""
        resize: "\uf071"
        pause: "\uf28c"
      binding_modes_to_cycle_through: [
        "none", # none handles if no binding mode is active
        "resize",
        "pause"
      ]
      callbacks:
        on_left: "next_binding_mode"
        on_middle: "toggle_label"
        on_right: "disable_binding_mode"

    # By default binding mode names are fetched from GlazeWM and "display_name" option takes priority over "name".
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** Plantilla de texto para el modo de teclas. Puedes usar `{binding_mode}` para insertar el modo activo.
- **label_alt:** Plantilla alternativa para el modo de teclas.
- **glazewm_server_uri:** URI opcional del servidor de GlazeWM, por si cambia en la configuración de GlazeWM.
- **hide_if_no_active:** Oculta el widget cuando no hay ningún modo de teclas activo.
- **label_if_no_active:** Etiqueta que se muestra cuando no hay ningún modo de teclas activo.
- **default_icon:** Icono predeterminado para los modos de teclas que no tengan otro icono definido.
- **icons:** Diccionario que asigna iconos a los modos de teclas. Las claves son los nombres de los modos y los valores son las cadenas de icono. Si un modo no tiene icono propio, se usa `default_icon`. `none` indica que no hay ningún modo activo.
- **binding_modes_to_cycle_through:** Nombres de los modos de teclas que recorren las acciones `next_binding_mode` y `prev_binding_mode`.. Use `'none'` to handle no binding mode active.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

## Nota sobre los nombres de los modos de teclas
Para asignar un nombre personalizado a cada modo de teclas, usa `display_name`.

**Ejemplo:**

```yaml
binding_modes:
  - name: "resize"
    display_name: "Resize mode"
    keybindings:
        # ...
  - name: "pause"
    display_name: "Paused mode"
    keybindings:
      # ...
  # and so on...
```

## Ejemplo de estilos
```css
.glazewm-binding-mode {
}

.glazewm-binding-mode .label {
}

.glazewm-binding-mode .label-offline {
}

.glazewm-binding-mode .icon.none {
}

.glazewm-binding-mode .icon.pause {
}

.glazewm-binding-mode .icon.resize {
}
```

<a id="ejemplo-de-estilos-for-the-binding-mode-widget"></a>
## Ejemplo de estilos para el widget de modo de teclas

```css
.glazewm-binding-mode {
    background-color: var(--crust);
    margin: 4px 0;
    border-radius: 12px;
    border: 0;
}

.glazewm-binding-mode .label {
    color: var(--text);
    font-size: 12px;
}

.glazewm-binding-mode .label-offline {
    color: var(--subtext0);
    font-size: 10px;
}

.glazewm-binding-mode .icon.none {
    color: var(--blue);
}

.glazewm-binding-mode .icon.resize {
    color: var(--yellow);
}

.glazewm-binding-mode .icon.pause {
    color: var(--red);
}
```
