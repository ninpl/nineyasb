# Widget: Agrupador
Agrupa varios widgets en un contenedor.

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|---------|-----------------------------------------------------------|-----------------------------------------------------------------------|
| `class_name`        | string  | `'grouper'`                                               | Identificador de clase de esta instancia del agrupador.                 |
| `widgets`           | list    | `[]`                                                      | Lista de nombres de widgets que se agrupan en este contenedor.        |
| `hide_empty`        | boolean | `False`                                                   | Si es `true`, el agrupador se oculta cuando todos sus widgets secundarios están ocultos. |
| `collapse_options`  | dict    | [Ver más abajo](#collapse-options) | Opciones para contraer y expandir el agrupador.                        |
| `keybindings`       | list    | `[]`                                                      | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md) y el actions below. |

<a id="collapse-options"></a>
## Opciones para contraer

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|---------|-----------|-----------------------------------------------------------------------|
| `enabled`           | boolean | `False`   | Activa o desactiva la función para contraer el agrupador.                                |
| `exclude_widgets`   | list    | `[]`      | Lista de widgets (de `widgets`) que no se contraen. Permanecen visibles aunque el agrupador esté contraído. |
| `expanded_label`    | string  | `"\uf054"`| Icono o etiqueta que se muestra cuando el agrupador está expandido. |
| `collapsed_label`   | string  | `"\uf053"`| Icono o etiqueta que se muestra cuando el agrupador está contraído. |
| `label_position`    | string  | `"right"` | Posición del botón para contraer: `"left"` o `"right"`.                   |

<a id="keybinding-actions"></a>
## Acciones de atajos de teclado
| Acción            | Descripción |
|-------------------|--------------------------------------------------|
| `toggle_collapse` | Alterna entre los estados contraído y expandido del agrupador. |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
systeminfo-grouper:
  type: "yasb.grouper.GrouperWidget"
  options:
    class_name: "systeminfo-grouper"
    widgets: [
      "memory",
      "disk",
      "battery"
    ]

systeminfo-grouper:
  type: "yasb.grouper.GrouperWidget"
  options:
    class_name: "systeminfo-grouper"
    widgets: [
      "memory",
      "disk",
      "battery"
    ]
    collapse_options:
      enabled: true
      exclude_widgets: ["battery"]  # Battery widget stays visible when collapsed
      expanded_label: "\uf054"
      collapsed_label: "\uf053"
      label_position: "right"

glazewm-grouper:
  type: "yasb.grouper.GrouperWidget"
  options:
    class_name: "glazewm-grouper"
    widgets: [
      "glazewm_workspaces",
      "glazewm_binding_mode",
      "active_window"
    ]
    collapse_options:
      enabled: false  # Disable collapse functionality

systeminfo-grouper-with-keybindings:
  type: "yasb.grouper.GrouperWidget"
  options:
    class_name: "systeminfo-grouper"
    widgets: [
      "memory",
      "disk",
      "battery"
    ]
    collapse_options:
      enabled: true
      exclude_widgets: ["battery"]
      expanded_label: "\uf054"
      collapsed_label: "\uf053"
      label_position: "right"
    keybindings:
      - keys: "ctrl+g"
        action: "toggle_collapse"
```

## Nota de uso

En la configuración de widgets, añade solo el widget Grouper, no los widgets que se hayan definido dentro de él. Estos aparecerán dentro del contenedor de Grouper. Si también los añades por separado, se mostrarán dos veces.

```yaml
widgets:
  left: [
      "glazewm-grouper",
  ]
  center: [
      "clock",
    ]
  right: [
      "systeminfo-grouper", # no añadas aquí los widgets que estén dentro de Grouper; por ejemplo, "memory", "disk" y "battery" no deben repetirse
      "github",
      "weather",
      "power_menu",
  ]
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **class_name:** Identificador único de esta instancia de Grouper. Se usa para aplicar estilos CSS.
- **widgets:** Lista de nombres de widgets que se agrupan en este contenedor. Deben coincidir con los nombres definidos en el archivo de configuración. Se muestran horizontalmente y en el orden indicado.
- **hide_empty:** Si es `true`, Grouper se oculta automáticamente cuando todos sus widgets secundarios están ocultos.
- **collapse_options:** Opciones del comportamiento plegable de Grouper:
  - **enabled:** Si es `true`, añade un botón para mostrar u ocultar los widgets agrupados.
  - **exclude_widgets:** Nombres de los widgets de la lista `widgets` que permanecerán visibles al plegar el grupo. Útil para mantener siempre visibles los widgets importantes.
  - **expanded_label:** Icono o texto del botón cuando el grupo está desplegado.
  - **collapsed_label:** Icono o texto del botón cuando el grupo está plegado.
  - **label_position:** Posición del botón respecto a los widgets agrupados (`left` o `right`).

## Estilos

```css
.grouper .container {} /* Style for the container holding grouped widgets */
.grouper .grouper-button {} /* Style for the collapse/expand button */
```

## Ejemplo de CSS
```css
.systeminfo-grouper .container { /* The name of the css class is the name given in the config */
    background-color: rgba(46, 52, 64, 0.8);
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin: 4 0px;
    border-radius: 12px;
}

.systeminfo-grouper .grouper-button {
    font-size: 12px;
    color: #ffffff;
    padding: 0 8px;
    background-color: transparent;
    border: none;
}

.systeminfo-grouper .grouper-button:hover {
    color: #88c0d0;
}

.glazewm-grouper .container {
    background-color: rgba(46, 52, 64, 0.8);
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin: 4 0px;
    border-radius: 12px;
}
```
