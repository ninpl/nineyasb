<a id="button-labels-options"></a>
# Configuración del widget: Controles de ventana

Minimiza, maximiza y cierra la ventana activa.

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `class_name`        | string  | `""`                                                                    | Clase CSS adicional del widget.                                   |
| `show_app_name`     | boolean | `false`                                                                 | Muestra junto a los botones el nombre descriptivo de la aplicación (por ejemplo, «Firefox» o «Windows Terminal»). |
| `app_name_position` | string  | `"right"`                                                               | Posición del nombre de la aplicación respecto a los botones: `left` o `right`. |
| `maximized_only`    | boolean | `true`                                                                  | Con `true`, el widget solo aparece para ventanas maximizadas; con `false`, aparece para cualquier ventana enfocada. |
| `buttons`           | list    | `["minimize", "maximize", "close"]`                                     | Lista ordenada de botones que se muestran. Valores válidos: `minimize`, `maximize` y `close`. |
| `button_labels`     | dict    | [Ver más abajo](#button-labels-options) | Etiquetas o iconos personalizados para cada botón. |
| `monitor_exclusive` | boolean | `true`                                                                  | Indica si el widget solo responde a ventanas del mismo monitor. |
| `animation_duration`| integer | `120`                                                                   | Duración de la animación al mostrar u ocultar el widget, en milisegundos (de 0 a 2000). Usa `0` para desactivarla. |

<a id="boton-labels-options"></a>
## Opciones de etiquetas de botones

La opción `button_labels` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
button_labels:
  minimize: "\uea71"
  maximize: "\uea71"
  restore: "\uea71"
  close: "\uea71"
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
window_controls:
  type: "yasb.ventana_controls.WindowControlsWidget"
  options:
    show_app_name: true
    app_name_position: "left"
    maximized_only: false
    buttons: ["minimize", "maximize", "close"]
    button_labels:
      minimize: "\uea71"
      maximize: "\uea71"
      restore: "\uea71"
      close: "\uea71"
    monitor_exclusive: true
    animation_duration: 120
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **show_app_name:** Si es `true`, muestra junto a los botones el nombre descriptivo de la aplicación (por ejemplo, "Firefox", "Windows Terminal" o "Visual Studio Code").
- **app_name_position:** Define dónde aparece el nombre de la aplicación respecto a los botones. Usa `left` para mostrarlo antes o `right` (predeterminado) para mostrarlo después.
- **maximized_only:** Si es `true` (predeterminado), el widget solo aparece cuando la ventana enfocada está maximizada y se oculta al restaurarla. Si es `false`, aparece para cualquier ventana enfocada, independientemente de su estado.
- **buttons:** Lista ordenada de botones que se mostrarán. Puedes incluir `minimize`, `maximize` y `close` en cualquier orden. El botón `maximize` alterna automáticamente entre los iconos de maximizar y restaurar según el estado de la ventana.
- **button_labels:** Diccionario que asigna a cada botón el texto o icono que se mostrará. El botón `maximize` usa la etiqueta `maximize` cuando la ventana está en estado normal y `restore` cuando está maximizada.
- **monitor_exclusive:** Si es `true`, el widget solo aparece cuando la ventana enfocada está en el mismo monitor que la barra que lo contiene. Si es `false`, aparece para cualquier ventana enfocada, sin importar el monitor.
- **animation_duration:** Duración en milisegundos de la animación de desplazamiento y fundido al mostrar u ocultar el widget. Debe estar entre 0 y 2000. Usa `0` para desactivarla y mostrar u ocultar el widget inmediatamente.


## Estilos disponibles
```css
.ventana-controls-widget {}
.ventana-controls-widget.your_class {} /* If you are using class_name option */
.ventana-controls-widget .widget-container {}
.ventana-controls-widget .app-name {}
.ventana-controls-widget .btn {}
.ventana-controls-widget .btn.minimize {}
.ventana-controls-widget .btn.maximize {}
.ventana-controls-widget .btn.restore {}
.ventana-controls-widget .btn.close {}
```

## Ejemplo de estilos
```css
.ventana-controls-widget {
    padding: 0;
    margin: 0;
}
.ventana-controls-widget .btn {
    font-family: "JetBrainsMono NFP";
    font-size: 18px;
    min-width: 18px;
    min-height: 18px;
    margin: 0;
    background-color: transparent;
    border: none;
}
.ventana-controls-widget .btn.minimize {
    color: #FFBD2E;
}
.ventana-controls-widget .btn.minimize:hover {
    color: #ffc853;
}
.ventana-controls-widget .btn.maximize {
    color: #28C840;
}
.ventana-controls-widget .btn.maximize:hover {
    color: #60ff78;
}
.ventana-controls-widget .btn.restore {
    color: #28C840;
}
.ventana-controls-widget .btn.restore:hover {
    color: #60ff78;
}
.ventana-controls-widget .btn.close {
    color: #FF5F57;
}
.ventana-controls-widget .btn.close:hover {
    color: #ff8a84;
}
.ventana-controls-widget .app-name {
    font-family: "Segoe UI";
    font-size: 12px;
    padding-left: 4px;
    font-weight: 600;
}
```
