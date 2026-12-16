# Widget: Selector de ventanas
Cambia rápidamente entre aplicaciones abiertas.

## Opciones

| Nombre | Tipo | Predeterminado | Descripción |
| --- | --- | --- | --- |
| label | string | `"\uf2d2"` | Icono o texto que se muestra en la barra de estado. |
| label_alt | string | `""` | Etiqueta alternativa. |
| icon_size | int | `48` | Tamaño de los iconos de las aplicaciones. |
| max_visible_apps | int | `5` | Cantidad máxima de aplicaciones que se muestran antes de activar el desplazamiento. |
| show_title | boolean | `true` | Indica si se muestra el título de la aplicación enfocada debajo de los iconos. |
| preview | object | [Ver más abajo](#preview) | Define las vistas previas de las ventanas. |
| callbacks | object | [Ver más abajo](#callbacks) | Define las acciones de interacción del widget. |
| popup | object | [Ver más abajo](#popup) | Define el estilo y la posición de la ventana emergente. |
| keybindings | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |

<a id="callbacks"></a>
### Acciones de retorno
| Opción | Tipo | Predeterminado | Acción |
| --- | --- | --- | --- |
| on_left | string | `"toggle_window_switcher"` | Muestra u oculta el selector de ventanas. |
| on_middle | string | `"do_nothing"` | Acción opcional. |
| on_right | string | `"do_nothing"` | Acción opcional. |

<a id="preview"></a>
### Vista previa
| Nombre | Tipo | Predeterminado | Descripción |
| --- | --- | --- | --- |
| enabled | boolean | `false` | Show live window previews. |
| width | int | `240` | Preview width en píxeles. Min 100, Max 360 |

### Popup
Contains el styling parameters para el window switcher interface.
| Nombre | Tipo | Predeterminado | Descripción |
| --- | --- | --- | --- |
| blur | boolean | `true` | Apply blur to el popup background. |
| round_corners | boolean | `true` | Apply rounded corners to el popup. |
| round_corners_type | string | `"normal"` | Tipo de esquinas redondeadas (`normal` o `small`). |
| border_color | string | `"System"` | Border color. |
| dark_mode | boolean | `true` | Apply dark mode to el popup. |

<a id="keyboard-navigation"></a>
## Navegación con teclado
Cuando el menú emergente esté abierto, puedes usar el teclado para navegar:
- **Izquierda**: Ir a la ventana anterior.
- **Derecha**: Ir a la ventana siguiente.
- **Intro/Espacio**: Seleccionar y cambiar a la ventana enfocada.
- **Supr**: Cerrar la aplicación de la ventana seleccionada.
- **Escape**: Cerrar el selector de ventanas sin cambiar el foco.

Una combinación con modificador, como `alt+w`, funciona como Alt+Tab: mantén pulsada `alt`, pulsa `w` para recorrer las ventanas y suelta `alt` para cambiar a la seleccionada.

<a id="usage"></a>
## Uso
Añade la configuración del widget a `config.yaml`:

```yaml
widgets:
  window_switcher:
    type: "yasb.ventana_switcher.WindowSwitcherWidget"
    options:
      label: "<span>\uf2d2</span>"
      icon_size: 64
      max_visible_apps: 6
      show_title: true
      preview:
        enabled: false
        width: 240
      keybindings:
        - keys: "alt+w"
          action: "toggle_window_switcher"
          screen: "cursor"
```

> **Nota:**
> **Notas sobre la disposición y la calidad:**
> - **Desenfoque de iconos:** Si asignas un valor muy alto a `icon_size` (por ejemplo, `80` o `128`), algunos iconos pueden verse borrosos o pixelados. Muchas aplicaciones no incluyen iconos de alta resolución en sus archivos `.exe` (a menudo, el máximo es `64x64`). El widget obtiene el icono de mayor calidad disponible; si la aplicación no ofrece uno suficientemente grande, tendrá que ampliarlo.
> - **Ancho dinámico:** El widget tiene en cuenta el tamaño de la pantalla. Para evitar que el menú se salga del monitor cuando se usan iconos grandes o un valor alto en `max_visible_apps`, limita dinámicamente su ancho máximo al **90 % de la pantalla** y permite desplazarse por los iconos restantes.

<a id="css-example"></a>
## Ejemplo de CSS
Como este widget es sencillo, el ejemplo incluye todas las clases de estilo que usan el widget y sus componentes. Puedes utilizarlo como punto de partida para personalizar la superposición del selector de ventanas en `styles.css`.

```css
.ventana-switcher-widget {}
.ventana-switcher-widget .label {}
.ventana-switcher-widget .icon {
    font-family: "JetBrainsMono NFP"
}

/* Styling for the popup container */
.ventana-switcher-popup {
    background-color: rgba(18, 19, 20, 0.4);
    padding: 10px;
}
/* Styling for each window item */
.ventana-switcher-popup .item {
    background-color: rgba(255, 255, 255, 0.05);
    border-radius: 8px;
    margin: 5px;
    padding: 10px;
    cursor: pointer;
    border: 4px solid transparent
}
/* Hover or keyboard-focus effect */
.ventana-switcher-popup .item.active {
    border: 4px solid #049afd;
}
/* Preview title */
.ventana-switcher-popup .item-title {
    color: #ffffff;
    font-size: 13px;
    font-family: "Segoe UI";
    padding-bottom: 4px;
}
/* Window title text styling */
.ventana-switcher-popup .title {
    padding: 10px 10px 5px 10px;
    color: #ffffff;
    font-size: 12px;
    font-weight: 600;
    margin-top: 10px;
    border-top: 1px solid rgba(255, 255, 255, 0.158);
}
```

## Vista previa del widget
![Window Switcher YASB Widget](../assets/503816492-e4a9f2c1-b8d3-4567-9012-aefb3c84d9f6.png)
