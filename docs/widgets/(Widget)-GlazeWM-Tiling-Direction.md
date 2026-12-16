# Widget: Dirección de mosaico de GlazeWM
Muestra la dirección de mosaico de GlazeWM.

| Opción | Tipo | Predeterminado | Descripción |
|----------------------|--------|-------------------------|-------------------------------------------------|
| `horizontal_label`   | string | `'\udb81\udce1'`        | Etiqueta para la disposición horizontal de ventanas. |
| `vertical_label`     | string | `'\udb81\udce2'`        | Etiqueta para la disposición vertical de ventanas.   |
| `glazewm_server_uri` | string | `'ws://localhost:6123'` | URI opcional del servidor de GlazeWM.                    |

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
- **horizontal_label:** Etiqueta de la dirección de mosaico horizontal.
- **vertical_label:** Etiqueta de la dirección de mosaico vertical.
- **glazewm_server_uri:** URI opcional del servidor de GlazeWM, por si cambia en la configuración de GlazeWM.

## Estilos
```css
.glazewm-tiling-direction {} /*Style for widget.*/
.glazewm-tiling-direction .btn {} /*Style for tiling direction button.*/
```

## Ejemplo de CSS
```css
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
