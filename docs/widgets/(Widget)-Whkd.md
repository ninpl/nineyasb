# Opciones del widget: WHKD

Whkd es un servicio de atajos de teclado para Windows que ejecuta comandos al detectar pulsaciones. Consulta el [repositorio de Whkd](https://github.com/LGUG2Z/whkd).

| Opción | Tipo | Predeterminado | Descripción |
|------------------|----------|--------------------------------|-----------------------------------------------------------------------------|
| `label`          | string   | `"\uf11c"`                       | Texto de la etiqueta del botón.  |
| `special_keys`   | list     | `[]`                             | Lista de teclas especiales que se pueden usar en los atajos.  |
| `keybindings`    | list     | `[]`                             | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |

<a id="callbacks"></a>
## Acciones de retorno

| Acción | Descripción |
|----------|-------------|
| `open_popup` | Abre la ventana con la lista de atajos de WHKD. |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
  whkd:
    type: "yasb.whkd.WhkdWidget"
    options:
      label: "<span>\uf11c</span>"
      special_keys:
        - key: "win"
          key_replace: "\ue70f"
        - key: "ctrl"
          key_replace: "Ctrl"
        - key: "alt"
          key_replace: "Alt"
        - key: "shift"
          key_replace: "Shift"
        - key: "left"
          key_replace: "\u2190"
        - key: "right"
          key_replace: "\u2192"
        - key: "up"
          key_replace: "\u2191"
        - key: "down"
          key_replace: "\u2193"
```
<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Texto de la etiqueta del botón.
- **special_keys:** Lista de teclas especiales que se pueden usar en los atajos. Cada elemento es un diccionario con dos claves: `key`, que indica la tecla especial del atajo, y `key_replace`, que define el texto o icono que la sustituye.
  - **key:** Tecla especial que se usará en el atajo.
  - **key_replace:** Texto o icono que sustituye a la tecla especial.
- **keybindings:** Lista de atajos globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md). La acción disponible es `open_popup`.

> [!NOTE]
> Puedes aplicar estilos a las teclas especiales y sustituirlas por iconos personalizados. Esta configuración es opcional; si no necesitas teclas especiales, deja vacía la opción `special_keys`.

> [!NOTE]
> Para mostrar un encabezado como el de la captura, edita `whkdrc` y comenta una línea con dos almohadillas `##`. Por ejemplo: `## Abrir aplicaciones`.
## Estilos
```css
.whkd-widget {}
.whkd-widget .windget-container {}
.whkd-widget .label {}
.whkd-widget .icon {}
.whkd-popup {}
.whkd-popup .edit-config-button {}
.whkd-popup .keybind-buttons-container {}
.whkd-popup .keybind-button {}
.whkd-popup .keybind-button.special {}
.whkd-popup .keybind-row{}
.whkd-popup .plus-separator {}
.whkd-popup .filter-input {}
.whkd-popup .keybind-command {}
.whkd-popup .keybind-header {}
```

## Ejemplo de estilos
```css
.whkd-widget {
    padding: 0 6px 0 6px;
}
.whkd-widget .icon {
    font-size: 18px;
}
.whkd-popup .edit-config-button {
    background-color:#1743a1;
    color: #ffffff;
    padding: 4px 8px 6px 8px;
    font-size: 14px;
    font-weight: 600;
    border-radius: 4px;
    font-family: 'Segoe UI', sans-serif;
}

.whkd-popup .keybind-buttons-container {
    min-width: 240px;
}
.whkd-popup .keybind-button {
    background-color: #343538;
    color: white;
    padding: 4px 8px 6px 8px;
    font-size: 14px;
    font-weight: 600;
    border: 1px inset #4f5055;
    border-bottom: 2px inset #4f5055;
    border-radius: 4px;
    font-family: 'JetBrainsMono NFP';
}
.whkd-popup .keybind-button.special {
    background-color: #343538;
}
.whkd-popup .keybind-row:hover{
    background-color: rgba(136, 138, 155, 0.2);
    border-radius: 8px;
}
.whkd-popup .plus-separator {
    padding: 0 0px;
    border:none;
    font-size: 16px;
    font-weight: bold;
    background-color:transparent
}
.whkd-popup .filter-input {
    padding: 0 8px 2px 8px;
    font-size: 14px;
    font-family: 'Segoe UI', sans-serif;
    border: 1px solid #2e2e2e;
    border-radius: 4px;
    outline: none;
    color: white;
    background-color: #2e2e2e;
    min-height: 32px;
}
.whkd-popup .filter-input:focus {
    border: 1px solid #0078D4;
}
.whkd-popup .keybind-command {
    font-size: 14px;
}
.whkd-popup .keybind-header {
    font-size: 16px;
    font-weight: 600;
    color: white;
    padding: 8px 0;
    margin-top: 20px;
    background-color: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 8px;
}
```
## Vista previa del widget
![WHKD YASB Widget](../assets/765432109-1a2b3c4d-5e6f-78ab-9012-3456789abcd.png)
