# Configuración del widget: Taskbar

Muestra y administra aplicaciones abiertas.

| Opción            | Tipo    | Predeterminado                                                                 | Descripción |
|-------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `icon_size`           | integer  | 16                        | Tamaño de los iconos. |
| `show_only_visible` | boolean | `false` | Indica si la barra muestra solo las aplicaciones visibles. |
| `strict_filtering` | boolean | `true` | Indica si se aplica un filtrado estricto de las aplicaciones según sus propiedades. |
| `ignore_apps`       | dict    | `processes:[], titles[], classes:[]` | Omite aplicaciones según el nombre del proceso, el título o la clase. |
| `tooltip`  | boolean  | `False`       | Si se debe mostrar el tooltip al pasar el cursor. |
| `title_label`       | dict    | [Ver más abajo](#title-label-options) | Opciones de la etiqueta que muestra los títulos de ventana.                     |
| `monitor_exclusive` | boolean | `False` | Indica si la aplicación se limita a este monitor. |
| `hide_empty`        | boolean | `False` | Indica si se oculta la barra de tareas cuando no hay aplicaciones que mostrar. |
| `callbacks`         | dict    | [Ver más abajo](#callbacks) | Acciones para los eventos del ratón en el widget.                                   |
| `preview`           | dict    | [Ver más abajo](#preview-options) | Opciones de las miniaturas de vista previa de ventanas.                                |
| `grouping`          | dict    | `{'enabled': False, 'show_count': True}` | Agrupa en un solo botón todas las ventanas de la misma aplicación. |
| `animation`         | dict    | `{'enabled': True, 'duration': 200}` | Opciones de las animaciones al cambiar de aplicación. |
| `keybindings`       | list    | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_window"
  on_middle: "do_nothing"
  on_right: "context_menu"
```

Acciones disponibles:

- `toggle_window` - Bring el window of el button under el cursor to el foreground, restoring it if minimized. For a pinned app, launch it.
- `close_app` - Close el window of el button under el cursor.
- `context_menu` - Show el context menu.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="title-label-options"></a>
## Opciones de la etiqueta del título

La opción `title_label` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
title_label:
  enabled: false
  show: "focused"
  min_length: 10
  max_length: 30
```

<a id="preview-options"></a>
## Opciones de vista previa
La opción `preview` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
preview:
  enabled: false
  width: 240
  delay: 400
  padding: 8
  margin: 8
  blur: false
  peek: false
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
taskbar:
  type: "yasb.taskbar.TaskbarWidget"
  options:
    icon_size: 16
    tooltip: true
    show_only_visible: false
    strict_filtering: true
    monitor_exclusive: false
    animation:
      enabled: true
      duration: 200
    preview:
      enabled: false
      width: 240
      delay: 400
      padding: 8
      margin: 8
      blur: false
      peek: false
    grouping:
      enabled: false
      show_count: true
    title_label:
      enabled: false
      show: "always"
      min_length: 10
      max_length: 30
    ignore_apps:
      processes: []
      titles: []
      classes: []
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **icon_size:** Tamaño de los iconos que se muestran en el widget. Usa `0` para ocultarlos y mostrar solo las etiquetas de título.
- **show_only_visible:** Si es `True`, solo se muestran las aplicaciones visibles en pantalla.
- **strict_filtering:** Si es `True`, filtra estrictamente las aplicaciones según sus propiedades, como si se pueden minimizar o si son ventanas de herramientas o pantallas de presentación. Útil para mostrar solo aplicaciones válidas en la barra de tareas.
- **tooltip:** Indica si se muestra una ayuda emergente al pasar el cursor.
- **title_label:** Diccionario con la configuración de las etiquetas de título de ventana:
  - `enabled`: Activa o desactiva las etiquetas de título.
  - `show`: Comportamiento de visualización: `focused` o `always`.
  - `min_length`: Longitud mínima de la etiqueta.
  - `max_length`: Longitud máxima de la etiqueta.
- **monitor_exclusive:** Indica si la aplicación solo debe aparecer en un monitor. Si es `True`, solo se muestra en el monitor donde se está ejecutando.
- **ignore_apps:** Diccionario con las aplicaciones que se excluirán del widget:
  - `processes`: Lista de nombres de procesos que se ignorarán.
  - `titles`: Lista de títulos de ventanas que se ignorarán.
  - `classes`: Lista de clases de ventana que se ignorarán.
- **hide_empty:** Indica si se oculta el widget cuando no hay aplicaciones que mostrar. Si es `True`, se oculta automáticamente cuando no hay ventanas abiertas que cumplan los filtros.
- **animation:** Diccionario con la configuración de las animaciones al cambiar entre aplicaciones:
  - `enabled`: Activa o desactiva las animaciones. Predeterminado: `true`.
  - `duration`: Duración de la animación en milisegundos. Predeterminado: `200`.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **preview:** Diccionario con la configuración de las miniaturas de vista previa de ventanas:
  - `enabled`: Activa o desactiva la agrupación de ventanas.
  - `width`: Ancho de la miniatura en píxeles (mínimo: 100).
  - `delay`: Retraso en milisegundos antes de mostrar la vista previa al pasar el cursor sobre un icono.
  - `padding`: Relleno alrededor de la miniatura.
  - `margin`: Margen entre la miniatura y el widget de la barra de tareas.
  - `blur`: Aplica el desenfoque de fondo de Windows detrás de la miniatura.
  - `peek`: Atenúa las demás ventanas del escritorio al pasar el cursor sobre una miniatura, igual que Aero Peek.
- **grouping:** Diccionario que define cómo se agrupan las ventanas de una misma aplicación:
  - `enabled`: Activa o desactiva las vistas previas.
  - `show_count`: Indica si se muestra el número de ventanas en el botón agrupado. El contador se oculta cuando el botón contiene una sola ventana.

> Nota:
> Al activar **preview**, las ayudas **tooltip** se desactivan automáticamente para evitar que se superpongan.

> Nota:
> Las aplicaciones se agrupan con el mismo identificador que se usa para fijarlas; por eso, el botón agrupado ocupa también el lugar de la aplicación fijada. Las ventanas del Explorador de archivos se identifican por su carpeta, lo que permite fijar carpetas por separado y agruparlas según corresponda. La carpeta se determina al abrir la ventana; navegar dentro de una ventana existente no la cambia de grupo.

## Clases CSS disponibles
```css
.taskbar-widget {} /* Main container for the taskbar widget */
.taskbar-widget .widget-container {} /* Container for the widget */
/* Application containers */
.taskbar-widget .app-container {} /* container for each app */
.taskbar-widget .app-container.foreground {} /* container for the focused app */
.taskbar-widget .app-container.flashing {} /* flashing container for the app (window is flashing) */
.taskbar-widget .app-container.running {} /* container for running apps (not focused) */
.taskbar-widget .app-container.running.minimized {} /* container for apps whose windows are all minimized */
.taskbar-widget .app-container.grouped {} /* container holding more than one window of the same app */
.taskbar-widget .app-container .app-icon {} /* Icon inside the container */
.taskbar-widget .app-container .app-title {} /* Label inside the container */
.taskbar-widget .app-container .app-count {} /* Window counter, only shown on grouped containers */
/* Taskbar preview popup is very limited in styling options, do not use margins/paddings here */
.taskbar-preview {}
.taskbar-preview .preview-item {} /* One window inside the preview: header, thumbnail and the padding around them */
.taskbar-preview .preview-item:hover {} /* Hovered window of a grouped preview */
.taskbar-preview .header {}
.taskbar-preview .header .title {}
.taskbar-preview .close-button {} /* Close button on the preview */
```

<a id="estilos-example"></a>
## Ejemplo de estilos
```css
.taskbar-widget .app-container {
    margin: 0 2px;
    border-radius: 4px;
    padding: 0 8px;
    border: 1px solid transparent
}
.taskbar-widget .app-container.foreground {
    background-color: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.1);
}
.taskbar-widget .app-container.running {
    background-color: transparent;
}
.taskbar-widget .app-container.running.minimized {
    opacity: 0.5;
}
.taskbar-widget .app-container:hover {
    background-color: rgba(255, 255, 255, 0.15);
}
.taskbar-widget .app-container .app-title {
    padding-left: 4px;
    font-size: 12px;
}
.taskbar-widget .app-container .app-count {
    background-color: rgba(255, 255, 255, 0.1);
    padding: 0 4px;
    margin-left: 4px;
    margin-right: 0;
    border-top-right-radius: 4px;
    border-bottom-right-radius: 4px;
    font-size: 12px;
}
.taskbar-widget .app-container.grouped {
    background-color: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.1);
    padding-right: 0;
}
/* Flashing always needs to go last so it doesn't get overwritten. */
.taskbar-widget .app-container.flashing {
    background-color: rgba(241, 127, 127, 0.45);
}
.taskbar-widget .app-container.flashing .app-count {
    background-color: rgba(241, 127, 127, 0.3);
}

/* The taskbar preview is really limited on styling options, so don't use margins or paddings here. Use the config for that instead. */
.taskbar-preview {
    border-radius: 8px;
    background-color: rgba(38, 38, 38, 0.8);
}
.taskbar-preview .preview-item {
    background-color: rgba(38, 38, 38, 0.01);
}
.taskbar-preview .preview-item:hover {
    background-color: rgba(255, 255, 255, 0.1);
}
.taskbar-preview .preview-item.flashing {
    background-color: rgba(241, 127, 127, 0.45);
}
.taskbar-preview .header {
    padding-bottom: 8px;
    padding-top: 0;
}
.taskbar-preview .preview-item .header .title {
    color: #d6d6d6;
    font-family: "Segoe UI";
    font-weight: 600;
    font-size: 13px;
}
.taskbar-preview .preview-item .close-button {
    font-size: 10px;
    min-width: 24px;
    min-height: 24px;
    border-radius: 4px;
    color: #eee;
    background-color: transparent;
    font-family: "Segoe Fluent Icons";
}
.taskbar-preview .preview-item .close-button:hover {
    color: #ffffff;
    background-color: #c42b1c;
}
```
