# Configuración del widget: Disco

Muestra el espacio utilizado en los discos.

| Opción            | Tipo    | Predeterminado                                                                 | Descripción |
|-------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`           | string  | `'{volume_label} {space[used][percent]}'`                        | Plantilla de texto del widget de disco. |
| `label_alt`       | string  | `'{volume_label} {space[used][gb]} / {space[total][gb]}'`        | Plantilla alternativa de texto del widget de disco. |
| `class_name`      | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `volume_label`       | string  | `'C'`        | Partición que se muestra en la barra. |
| `decimal_display` | integer | `1`                                                                  | Cantidad de decimales que se muestran. El valor predeterminado es `1` (mínimo `0`, máximo `3`). |
| `update_interval` | integer | `60`                                                                  | Intervalo en segundos para actualizar el widget (de `0` a `3600`). |
| `group_label` | dict | [Ver más abajo](#group-label-options) | Etiquetas para agrupar varios discos. Muestra sus etiquetas en una ventana emergente. |
| `keybindings`     | list    | `[]`                                                                    | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks`       | dict    | [Ver más abajo](#callbacks) | Acciones asociadas a los eventos del ratón. |
| `disk_thresholds` | dict  | `{'low': 25, 'medium': 50, 'high': 90}`                                 | Umbrales de uso del disco. |
| `progress_bar`       | dict    | [Ver más abajo](#progress-bar-options) | Ajustes de la barra de progreso.    |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_label"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_label`: alterna entre `label` y `label_alt`.
- `toggle_group`: abre o cierra la ventana emergente del grupo.
- `update_label`: actualiza la etiqueta ahora.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="group-label-options"></a>
## Opciones de etiqueta de grupo

La opción `group_label` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
group_label:
  volume_labels: ["C"]
  show_label_name: true
  blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "System"
  alignment: "right"
  direction: "down"
  offset_top: 6
  offset_left: 0
```

<a id="progress-bar-options"></a>
## Opciones de la barra de progreso

La opción `progress_bar` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
progress_bar:
  enabled: false
  progress_type: "circular"
  size: 18
  thickness: 3
  radius: 0
  color: "#00C800"
  background_color: "#3C3C3C"
  position: "left"
  animation: true
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
disk:
  type: "yasb.disk.DiskWidget"
  options:
      label: "{volume_label} {space[used][percent]}"
      label_alt: "{volume_label} {space[used][gb]} / {space[total][gb]}"
      volume_label: "C"
      update_interval: 60
      group_label:
        volume_labels: ["C", "D", "E", "F"]
        show_label_name: true
        blur: True
        round_corners: True
        round_corners_type: "small"
        border_color: "System"
        alignment: "right"
        direction: "down"
      callbacks:
        on_left: "toggle_group"
        on_middle: "toggle_label"
        on_right: "exec explorer C:\\" # Open disk C in file explorer
      disk_thresholds:
          low: 25
          medium: 50
          high: 90
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Plantilla de texto del widget de disco.
- **label_alt:** Plantilla alternativa de texto del widget de disco.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **volume_label:** Partición o volumen que se muestra en la barra.
- **decimal_display:** Cantidad de decimales que se muestran. El valor predeterminado es `1` (mínimo `0`, máximo `3`)..
- **update_interval:** Intervalo en segundos para actualizar el widget (de `0` a `3600`).
- **disk_thresholds:** Diccionario con los umbrales de uso del disco. Las claves son `low`, `medium` y `high`; sus valores indican porcentajes. Según el uso actual, se aplica a la etiqueta una clase CSS: `status-low`, `status-medium`, `status-high` o `status-critical`.
- **group_label:** Etiquetas para agrupar varios discos. Muestra sus etiquetas en una ventana emergente.
  - **volume_labels:** Lista de etiquetas de volumen que se muestran en el grupo.
  - **show_label_name:** Indica si se muestra el nombre de la etiqueta en el grupo.
  - **blur:** Activa el efecto de desenfoque de la etiqueta del grupo.
  - **round_corners:** Activa las esquinas redondeadas de la etiqueta del grupo.
  - **round_corners_type:** Tipo de esquinas de la etiqueta del grupo: `normal` o `small`. Predeterminado: `normal`.
  - **border_color:** Color del borde de la etiqueta del grupo: `None`, `System` o un color hexadecimal como `#ff0000`.
  - **alignment:** Alineación de la etiqueta del grupo: `left`, `center` o `right`.
  - **direction:** Dirección de apertura de la etiqueta del grupo: `up` o `down`.
  - **offset_top:** Desplazamiento desde la parte superior de la pantalla.
  - **offset_left:** Desplazamiento desde el lado izquierdo de la pantalla.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **progress_bar**: Diccionario con los ajustes de la barra de progreso. Incluye:
  - **enabled**: Indica si la barra de progreso está activada.
  - **progress_type**: Tipo de barra de progreso: `"circular"`, `"linear_horizontal"` o `"linear_vertical"`.
  - **position**: Posición de la barra: `"left"` o `"right"`.
  - **size**: Longitud de la barra (o diámetro si es circular). El mínimo es 1 y el máximo, 200.
  - **thickness**: Grosor de la barra. El mínimo es 1 y el máximo, 100.
  - **radius**: Radio de las esquinas de la barra lineal. El mínimo es 0 y el máximo, 100.
  - **color**: Color de la barra. Puede ser un color único o un degradado. Por ejemplo: `color: "#57948a"` o `color: ["#57948a", "#ff0000"]`.
  - **background_color**: Color de fondo de la barra.
  - **animation**: Indica si se activa la transición suave del valor de la barra de progreso.

## Variables del formato de etiqueta
Puedes usar las siguientes variables en `label` y `label_alt`:

| Variable | Descripción | Ejemplo |
|----------|-------------|----------------|
| `{volume_label}` | Letra de unidad |
| `{space[total][mb]}` | Espacio total en MB |
| `{space[total][gb]}` | Espacio total en GB |
| `{space[total][tb]}` | Total space in TB | `0.91TB` |
| `{space[free][mb]}` | Free space in MB | `476837.16MB` |
| `{space[free][gb]}` | Free space in GB | `465.66GB` |
| `{space[free][tb]}` | Free space in TB | `0.45TB` |
| `{space[free][percent]}` | Free space percentage | `50.0%` |
| `{space[used][mb]}` | Used space in MB | `476837.16MB` |
| `{space[used][gb]}` | Used space in GB | `465.85GB` |
| `{space[used][tb]}` | Used space in TB | `0.45TB` |
| `{space[used][percent]}` | Used space percentage | `50.0%` |

<a id="disk-threshold-classes"></a>
## Clases de umbral del disco
Based en `disk_thresholds` configuration, el widget applies CSS classes to style el label based en disk usage:

| Disk Usage | CSS Class Applied |
|------------|-------------------|
| 0% - `low` | `status-low` |
| `low` - `medium` | `status-medium` |
| `medium` - `high` | `status-high` |
| Above `high` | `status-critical` |

## Estilos del widget
```css
.disk-widget {}
.disk-widget.your_class {} /* If you are using class_name option */
.disk-widget .widget-container {}
.disk-widget .widget-container .label {}
.disk-widget .widget-container .label.alt {}
.disk-widget .widget-container .icon {}
/* Threshold status classes */
.disk-widget .widget-container .label.status-low {}
.disk-widget .widget-container .label.status-medium {}
.disk-widget .widget-container .label.status-high {}
.disk-widget .widget-container .label.status-critical {}
/* Group label style */
.disk-group {}
.disk-group-row {}
.disk-group-label {}
.disk-group-label-size {}
.disk-group-label-bar {}
.disk-group-label-bar::chunk {}

/* Disk progress bar styles if enabled */
.disk-widget .progress-container {}
```

<a id="ejemplo-de-estilos-for-threshold-classes"></a>
## Ejemplo de estilos para las clases de umbral
```css
.disk-widget .widget-container .label.status-low {
    color: #a6e3a1; /* Green */
}
.disk-widget .widget-container .label.status-medium {
    color: #f9e2af; /* Yellow */
}
.disk-widget .widget-container .label.status-high {
    color: #fab387; /* Orange */
}
.disk-widget .widget-container .label.status-critical {
    color: #f38ba8; /* Red */
}
```

## Ejemplo de estilos para Group Label
```css
.disk-group {
    background-color:rgba(17, 17, 27, 0.75);
}
.disk-group-row {
    min-width: 220px;
    max-width: 220px;
    max-height: 40px;
    margin: 0;
    padding: 0;
    border-radius: 6px;
    border: 1px solid rgba(128, 128, 128, 0);
}
.disk-group-row:hover {
    background-color:rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1)
}
.disk-group-label-bar{
    max-height:8px;
    border:0px solid rgba(128, 128, 128, 0);
    background-color: rgba(137, 180, 250, 0.1);
    border-radius: 4px
}
.disk-group-label-bar::chunk{
    background-color: rgba(137, 180, 250, 0.3);
    border-radius: 4px
}
.disk-group-label {
    font-size: 10px
}
.disk-group-label-size {
    font-size: 10px;
    color: #585b70
}
```

## Ejemplo de ajustes para la etiqueta de grupo y el menú
```yaml
  disk:
    type: "yasb.disk.DiskWidget"
    options:
        label: "<span>\uf473</span>"
        label_alt: "<span>\uf473</span>"
        group_label:
          volume_labels: ["C", "D", "E", "F"]
          show_label_name: true
          blur: True
          round_corners: True
          round_corners_type: "normal"
          border_color: "System"
          alignment: "right"
          direction: "down"
          offset_top: 6
        callbacks:
          on_left: "toggle_group"
```

## Estilos para Group Label y show menu
```css
.disk-widget {
    padding: 0 6px 0 6px;
}
.disk-group {
    background-color:rgba(17, 17, 27, 0.4);
}
.disk-group-row {
    min-width: 220px;
    max-width: 220px;
    max-height: 40px;
    margin: 0;
    padding: 0;
    border-radius: 6px;
    border: 1px solid rgba(128, 128, 128, 0);
}
.disk-group-row:hover {
    background-color:rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
}
.disk-group-label-bar{
    max-height:8px;
    border:0px solid rgba(128, 128, 128, 0);
    background-color: rgba(137, 180, 250, 0.1);
    border-radius: 4px;
}
.disk-group-label-bar::chunk{
    background-color: rgba(61, 135, 255, 0.3);
    border-radius: 4px;
}
.disk-group-label {
    font-size: 10px;
}
.disk-group-label-size {
    font-size: 10px;
    color: #666879;
}
```

## Vista previa del widget
![Disk YASB Widget](../assets/758425162-b61ef748-4280-0884-dc5f59c2ba8d.png)
