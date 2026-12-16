# Widget: Dirección de mosaico de GlazeWM
Shows whether new windows in GlazeWM will open side-by-side (horizontally) or stacked (vertically). It updates in real-time and lets you use custom labels or directional arrows.

| Opción | Tipo | Predeterminado | Descripción |
|----------------------|--------|-------------------------|-------------------------------------------------|
| `horizontal_label`   | string | `'\udb81\udce1'`        | The label used for horizontal tiling direction. |
| `vertical_label`     | string | `'\udb81\udce2'`        | The label used for vertical tiling direction.   |
| `glazewm_server_uri` | string | `'ws://localhost:6123'` | Optional GlazeWM server uri.                    |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
glazewm_tiling_direction:
  type: "glazewm.tiling_direction.GlazewmTilingDirectionWidget"
  options:
    horizontal_label: "\udb81\udce1"
    vertical_label: "\udb81\udce2"
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **horizontal_label:** Label used for horizontal tiling direction.
- **vertical_label:** Label for vertical tiling direction.
- **glazewm_server_uri:** Optional GlazeWM server uri if it ever changes on GlazeWM side.

## Estilos
```css
.glazewm-tiling-direction {} /*Style for widget.*/
.glazewm-tiling-direction .btn {} /*Style for tiling direction button.*/
```

## Ejemplo de CSS```css
.glazewm-tiling-direction {
    background-color: transparent;
    padding: 0;
    margin: 0;
}

.glazewm-tiling-direction .btn {
    font-size: 18px;
    width: 14px;
    padding: 0 4px 0 4px;
    color: #CDD6F4;
    border: none;
}

.glazewm-tiling-direction .btn:hover {
    background-color: #727272;
}
```
