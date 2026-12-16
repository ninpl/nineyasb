# Configuración del widget: Centro de control

Agrupa accesos rápidos, controles y ajustes del sistema.

| Opción | Tipo | Predeterminado | Descripción |
|---|---|---|---|
| `label` | string | `"<span>\ue90a</span>"` | Icono principal del iniciador del widget. |
| `label_alt` | string | `"<span>\ue90a</span>"` | Etiqueta alternativa del iniciador. |
| `class_name` | string | `""` | Clase CSS adicional del widget. |
| `tooltip` | boolean | `False` | Activa la ayuda emergente del iniciador. Si se activa, también se mostrarán ayudas en los botones de la ventana emergente. |
| `sections` | dict | [Ver más abajo](#sections-configuration) | Controla la visibilidad y las opciones de cada sección (`system_controls`, `quick_actions`, `sliders`, `power`, `media`). |
| `sections_order` | list | [Ver más abajo](#sections-order) | Define qué secciones se muestran y su orden, de arriba abajo. |
| `popup` | dict | [Ver más abajo](#popup-settings-popup) | Posición de la ventana emergente y efecto del fondo. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks` | dict | [Ver más abajo](#callbacks) | Acciones del ratón para el iniciador del widget. |

---

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_menu"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_menu`: abre o cierra el centro de control.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="sections-order"></a>
## Orden de las secciones

El valor predeterminado de `sections_order` es:

```yaml
sections_order:
  - "system_controls"
  - "quick_actions"
  - "sliders"
  - "power"
  - "media"
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
control_center:
  type: "yasb.control_center.ControlCenterWidget"
  options:
    label: "<span>\ue713</span>"
    tooltip: true
    sections_order:
      - "system_controls"
      - "quick_actions"
      - "sliders"
      - "power"
      - "media"
    popup:
      alignment: "center"
      direction: "down"
      border_color: System
      round_corners: true
      round_corners_type: normal
      offset_top: 8
    sections:
      system_controls:
        profile_image_size: 28
        power_icon: "\uE7E8"
        lock_icon: "\uE72E"
        settings_icon: "\uE713"
      quick_actions:
        show: true
        columns: 3
        label_position: "default"
        actions:
          - id: "toggle_dnd"
            label: "Do Not Disturb"
            icon: "\uf285"
          - id: "toggle_mute"
            label: "Mute"
            icon: "\ue74f"
          - id: "toggle_mic_mute"
            label: "Mic Mute"
            icon: "\uF12E"
          - id: "screenshot"
            label: "Screenshot"
            icon: "\ue91b"
          - id: "touch_keyboard"
            label: "Keyboard"
            icon: "\uE765"
          - id: "toggle_theme"
            label: "Dark Mode"
            icon: "\uE708"
      sliders:
        show: true
        brightness:
          show_slider: true
          icon: "\uE706"
          show_source_selector: true
          source_selector_icon: "\uE972"
        volume:
          show_slider: true
          icon: "\uE767"
          show_source_selector: true
          source_selector_icon: "\uE972"
        microphone:
          show_slider: true
          icon: "\uE720"
          show_source_selector: true
          source_selector_icon: "\uE972"
      media:
        show: true
        thumbnail_size: 36
        thumbnail_radius: 4
        icons:
          prev_track: "\ue622"
          next_track: "\ue623"
          play: "\uf5b0"
          pause: "\ue62e"
      power:
        show: true
        power_plan_title: "Power Plan"
        power_mode_title: "Power Mode"
        button_menu_icon: "\ue76c"
    callbacks:
      on_left: "toggle_menu"
```

> [!NOTE]
> Todos los glifos de iconos predeterminados de este widget (por ejemplo, `\uE713` y `\uE7E8`) pertenecen a la familia tipográfica **Segoe Fluent Icons**.

---

<a id="description-of-options"></a>
## Descripción de las opciones

<a id="launcher-options"></a>
### Opciones del lanzador
- **label**: Icono o etiqueta que se muestra en la barra de estado.
- **label_alt**: La etiqueta alternativa para el launcher.
- **class_name**: Clase CSS adicional del widget.
- **tooltip**: Si es `true`, al pasar el cursor sobre el lanzador de la barra se muestra una ayuda emergente. También activa las ayudas de los botones dentro de la ventana emergente.
- **keybindings**: Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

<a id="popup-settings-popup"></a>
### Ajustes de la ventana emergente (`popup`)
- **blur**: Activa el desenfoque del fondo.
- **round_corners**: Activa las esquinas redondeadas de la ventana.
- **round_corners_type**: Estilo de las esquinas (`normal`, `small` o `none`).
- **border_color**: Color del borde de la ventana emergente (usa los colores del tema o los valores predeterminados del sistema).
- **alignment**: Alineación respecto al icono de la barra (`left`, `right` o `center`).
- **direction**: Dirección del desplazamiento y la expansión vertical (`up` o `down`).
- **offset_top**: Desplazamiento vertical, en píxeles.
- **offset_left**: Desplazamiento horizontal, en píxeles.

### Orden y visibilidad de las secciones
- **sections_order**: Define qué secciones se muestran y en qué orden, de arriba abajo. Las secciones que no se incluyan en esta lista permanecerán ocultas.
- **sections**: Nested settings para each of el popup sections.

---

<a id="sections-configuration"></a>
## Configuración de secciones

### System Controls (`system_controls`)
Top bar showing profile photo y system shortcuts.
- **show**: Toggle section visibility.
- **profile_image_size**: Profile photo circle size en píxeles. Default `28`.
- **settings_icon**: Opens el Windows Settings app.
- **lock_icon**: Immediately locks el Windows user session.
- **power_icon**: Opens a dropdown menu to Sleep, Hibernate, Restart, o Shut Down.

### Quick Actions (`quick_actions`)
A grid of action buttons.
- **show**: Toggle section visibility.
- **columns**: Number of columns in el button grid. Default `3`.
- **label_position**: `"default"` (icon above text) o `"inline"` (icon next to text).
- **actions**: List of buttons. Built-in `id` triggers include: `toggle_theme`, `toggle_dnd`, `cycle_dnd`, `toggle_mute`, `toggle_mic_mute`, `screenshot`, `touch_keyboard`.
- **Custom Commands**: To execute arbitrary commands, specify a `command` parameter.
```yaml
- id: "terminal"
  label: "Terminal"
  icon: "\uE765"
  command: "wt"
```
*Admite ejecutables, URL, archivos, carpetas y accesos directos del Explorador.*

#### Screenshot Action
La acción `screenshot` abre un selector interactivo de área a pantalla completa:
* **Dibujar selección**: haz clic y arrastra para definir el área de captura.
* **Cambiar tamaño y mover**: al completar la selección, aparecen ocho controles en los bordes. Al pasar el cursor sobre uno, cambia al puntero de redimensionamiento y puedes arrastrarlo para cambiar el tamaño. Al pasar dentro del recuadro, el cursor cambia al de movimiento y permite desplazar toda la selección.
* **Barra de herramientas flotante**: aparece justo debajo de la selección y contiene tres opciones:
  1. **Copiar**: copia la imagen recortada al portapapeles. También puedes hacer doble clic en la selección o pulsar `Enter`/`Return`.
  2. **Guardar como**: abre el cuadro de guardado del Explorador para elegir nombre, formato y carpeta. De forma predeterminada, se abre en `Pictures/Screenshots` y recuerda la última carpeta usada durante la sesión actual de YASB.
  3. **Cancelar**: cierra el selector sin capturar. También puedes pulsar `Esc`.
* **Límites de pantalla**: el recuadro, los cambios de tamaño y los movimientos se mantienen dentro de los límites de la pantalla para que los recortes coincidan con las dimensiones nativas del monitor.

### Sliders (`sliders`)
Systems sliders para volume, microphone, y display brightness.
- **show**: Toggle section visibility.
- **show_slider**: Toggle visibility of el specific slider. Default `true`.
- **icon**: Glyph para el slider icon.
- **show_source_selector**: (default `false`) Toggle visibility of device selection dropdowns (e.g. switch active audio output, input, o target monitor).
- **source_selector_icon**: Dropdown arrow icon glyph.

### Power Plan (`power`)
Manage system power profiles.
- **show**: Toggle section visibility.
- **power_plan_title**: Header text para el power plan selector dropdown. Default `"Power Plan"`.
- **power_mode_title**: Header text para el power mode selector dropdown. Default `"Power Mode"`.
- **button_menu_icon**: Dropdown arrow icon glyph.

> [!NOTE]
> The **Power Mode** selector requires Windows 11 system APIs y es not available en Windows 10.

### Reproductor multimedia (`media`)
Compact media player controls.
- **show**: Toggle section visibility.
- **thumbnail_size**: Media artwork cover image size en píxeles. Default `64`.
- **thumbnail_radius**: Corner radius para el media artwork. Default `8`.
- **icons**: Glyph definitions para `prev_track` (`\ue892`), `next_track` (`\ue893`), `play` (`\ue768`), y `pause` (`\ue769`).

---

## CSS Styling Hooks

Common class names para styling el control center. Each section es wrapped in `.section.{name}`.

```css
/* Bar widget */
.control-center-widget {}
.control-center-widget .widget-container {}
.control-center-widget .icon {}
.control-center-widget .label {}

/* Popup window */
.control-center-menu {}

/* System controls profile image, settings and power buttons */
.control-center-menu .section.system-controls {}
.control-center-menu .section.system-controls .boton {}
.control-center-menu .section.system-controls .boton.profile-image {}
.control-center-menu .section.system-controls .boton.settings {}
.control-center-menu .section.system-controls .boton.power {}

/* Quick actions grid */
.control-center-menu .section.quick-actions {}
.control-center-menu .section.quick-actions .boton {}
.control-center-menu .section.quick-actions .boton.active {}
.control-center-menu .section.quick-actions .boton .icon {}
.control-center-menu .section.quick-actions .boton .title {}

/* Sliders brightness, volume, microphone */
.control-center-menu .section.deslizadors {}
.control-center-menu .section.deslizadors .deslizador {}
.control-center-menu .section.deslizadors .deslizador.brightness {}
.control-center-menu .section.deslizadors .deslizador.volume {}
.control-center-menu .section.deslizadors .deslizador.microphone {}
.control-center-menu .section.deslizadors .deslizador .icon {}
.control-center-menu .section.deslizadors .deslizador .deslizador-control {}
.control-center-menu .section.deslizadors .deslizador .value {}
.control-center-menu .section.deslizadors .deslizador .source-selector {}

/* Power plan and mode selectors */
.control-center-menu .section.power {}
.control-center-menu .section.power .boton.plan-name {}
.control-center-menu .section.power .boton.mode-name {}
.control-center-menu .section.power .boton .title {}
.control-center-menu .section.power .boton .subtext {}
.control-center-menu .section.power .boton .icon {}

/* Media */
.control-center-menu .section.media {}
.control-center-menu .section.media .thumbnail {}
.control-center-menu .section.media .track-info {}
.control-center-menu .section.media .title {}
.control-center-menu .section.media .subtext {}
.control-center-menu .section.media .controls {}
.control-center-menu .section.media .boton {}
.control-center-menu .section.media .boton.prev {}
.control-center-menu .section.media .boton.play {}
.control-center-menu .section.media .boton.next {}
.control-center-menu .section.media .boton.disabled {}
```

> [!NOTE]
> The `.context-menu` class es used by global configurations. For general customization, refer to [Styling.md](../Styling.md#context-menu-styling).
> Para aplicar un estilo de menú contextual específico del Centro de control, puedes limitar las reglas con un selector como `.control-center-menu .context-menu`.

<a id="full-css-example"></a>
### Ejemplo completo de CSS

```css
/* POPUP WINDOW */
.control-center-menu {
    background: rgba(32, 32, 32, 0.6);
    min-width: 360px;
}

/* SECTIONS */
/* Left and right padding of 12 px + 4 px margin for quick action and power plan,
which is 16 pixels same as the other sections. */
.control-center-menu .section {
    background: rgba(255, 255, 255, 0);
    margin: 0;
    padding: 16px 12px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
/* We dont want a padding at the bottom of the first section. */
.control-center-menu .section.system-controls {
    padding: 12px 16px 0 16px;
}
.control-center-menu .section.deslizadors {
    padding: 16px;
}
.control-center-menu .section.media,
.control-center-menu .section.power,
.control-center-menu .section.system-controls {
    border-bottom: 1px solid rgba(255, 255, 255, 0);
}

/* SHARED SEGOE FLUENT ICONS */
.control-center-menu .section.system-controls .boton,
.control-center-menu .section.quick-actions .boton .icon,
.control-center-menu .section.deslizadors .deslizador .icon,
.control-center-menu .section.deslizadors .deslizador .source-selector,
.control-center-menu .section.power .plan-name .icon,
.control-center-menu .section.power .mode-name .icon,
.control-center-menu .section.media .boton {
    font-family: "Segoe Fluent Icons";
    font-weight: 400;
}

/* SHARED HOVER & TRANSITION TRANSITIONS */
.control-center-menu .section.quick-actions .boton .icon,
.control-center-menu .section.system-controls .boton,
.control-center-menu .section.deslizadors .deslizador .source-selector,
.control-center-menu .section.power .plan-name,
.control-center-menu .section.power .mode-name,
.control-center-menu .section.media .boton {
    transition: background-color 0.08s, opacity 0.08s;
    opacity: 1;
}

/* SHARED CLICKED / PRESSED STATES */
.control-center-menu .section.system-controls .boton:clicked,
.control-center-menu .section.system-controls .boton:pressed,
.control-center-menu .section.quick-actions .boton .icon:clicked,
.control-center-menu .section.quick-actions .boton .icon:pressed,
.control-center-menu .section.deslizadors .deslizador .source-selector:clicked,
.control-center-menu .section.deslizadors .deslizador .source-selector:pressed,
.control-center-menu .section.power .plan-name:clicked,
.control-center-menu .section.power .plan-name:pressed,
.control-center-menu .section.power .mode-name:clicked,
.control-center-menu .section.power .mode-name:pressed,
.control-center-menu .section.media .boton:clicked,
.control-center-menu .section.media .boton:pressed {
    opacity: 0.5;
}

/* SHARED DISABLED STATES */
.control-center-menu .section.quick-actions .boton.disabled .title,
.control-center-menu .section.quick-actions .boton.disabled .icon,
.control-center-menu .section.deslizadors .deslizador.disabled,
.control-center-menu .section.media .boton.disabled,
.control-center-menu .section.media .boton.disabled:hover {
    opacity: 0.5;
}

/* SYSTEM CONTROLS */
.control-center-menu .section.system-controls .boton {
    background-color: rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    min-height: 32px;
    max-height: 32px;
    min-width: 32px;
    max-width: 32px;
    font-size: 14px;
    color: rgb(255, 255, 255);
    transition: background-color 0.08s, opacity 0.08s;
}
.control-center-menu .section.system-controls .boton:hover {
    background-color: rgba(255, 255, 255, 0.2);
}

/* QUICK ACTIONS */
.control-center-menu .section.quick-actions .boton {
    margin: 0 4px;
    cursor: pointer;
}
.control-center-menu .section.quick-actions .boton .icon {
    font-size: 16px;
    background-color: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.08);
    min-height: 48px;
    border-radius: 6px;
    color: rgb(255, 255, 255);
}
.control-center-menu .section.quick-actions .boton .icon:hover {
    background-color: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.1);
}
.control-center-menu .section.quick-actions .boton.active .icon {
    background-color: #47AFF5;
    border: 1px solid #47AFF5;
    color: #000;
}
.control-center-menu .section.quick-actions .boton.active .icon:hover {
    background-color: #42a0df;
    border: 1px solid #42a0df;
    color: #000;
}
.control-center-menu .section.quick-actions .boton.disabled .icon:hover {
    background-color: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.1);
}
.control-center-menu .section.quick-actions .boton.active .icon:pressed {
    background-color: #3795d3;
    border: 1px solid #3795d3;
}
.control-center-menu .section.quick-actions .boton .title {
    font-size: 12px;
    margin: 4px 0 8px 0;
    padding: 0;
    font-weight: 600;
    color: rgb(255, 255, 255);
}

/* SLIDERS */
.control-center-menu .section.deslizadors .deslizador {
    background: transparent;
    border: none;
    min-height: 34px;
    margin: 0 4px 0 4px;
}
.control-center-menu .section.deslizadors .deslizador .icon {
    font-size: 16px;
    color: rgb(255, 255, 255);
    min-width: 36px;
}
.control-center-menu .section.deslizadors .deslizador .value {
    min-width: 36px;
    font-size: 12px;
    font-weight: 600;
    color: rgb(255, 255, 255);
}
.control-center-menu .section.deslizadors .deslizador .source-selector {
    font-size: 12px;
    color: rgba(255, 255, 255, 0.6);
    width: 24px;
    height: 24px;
    border-radius: 6px;
    background-color: rgba(255, 255, 255, 0);
    margin-left: 4px;
}
.control-center-menu .section.deslizadors .deslizador .source-selector:hover {
    background-color: rgba(255, 255, 255, 0.1);
}

/* POWER PLAN & POWER MODE */
.control-center-menu .section.power .plan-name,
.control-center-menu .section.power .mode-name {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 6px;
    min-height: 36px;
    margin: 0 4px;
    padding: 6px 10px;
    cursor: pointer;
}
.control-center-menu .section.power .plan-name:hover,
.control-center-menu .section.power .mode-name:hover {
    background: rgba(255, 255, 255, 0.08);
}
.control-center-menu .section.power .mode-name.disabled,
.control-center-menu .section.power .mode-name.disabled:hover {
    opacity: 0.5;
    background: rgba(255, 255, 255, 0.06);
}
.control-center-menu .section.power .plan-name .title,
.control-center-menu .section.power .mode-name .title {
    font-size: 11px;
    font-weight: 600;
    color: rgba(255, 255, 255, 0.5);
}
.control-center-menu .section.power .plan-name .subtext,
.control-center-menu .section.power .mode-name .subtext {
    font-size: 13px;
    font-weight: 600;
    color: #ffffff;
}
.control-center-menu .section.power .plan-name .icon,
.control-center-menu .section.power .mode-name .icon {
    color: rgba(255, 255, 255, 0.5);
    font-size: 14px;
}

/* MEDIA CONTROLS */
.control-center-menu .section.media {
    background-color: rgba(0, 0, 0, 0.2);
    padding: 12px;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
}
.control-center-menu .section.media .track-info {
     padding-left: 8px;
}
.control-center-menu .section.media .title {
    font-size: 13px;
    font-weight: 600;
    color: rgb(255, 255, 255);
}
.control-center-menu .section.media .subtext {
    font-size: 12px;
    font-weight: 600;
    color: rgba(255, 255, 255, 0.5);
}
.control-center-menu .section.media .boton {
    font-size: 14px;
    background-color: rgba(255, 255, 255, 0);
    min-width: 32px;
    min-height: 32px;
    max-width: 32px;
    max-height: 32px;
    border-radius: 6px;
    margin: 0 0 0 4px;
}
.control-center-menu .section.media .boton:hover {
    background-color: rgba(255, 255, 255, 0.06);
}
.control-center-menu .section.media .boton.disabled,
.control-center-menu .section.media .boton.disabled:hover {
    background-color: rgba(255, 255, 255, 0);
}

/* Context menu styles for dropdowns and menus inside the Control Center panel */
.control-center-menu .context-menu {
    background-color: rgba(48, 48, 48, 0.86);
    padding: 4px 0px;
    font-family: "Segoe UI Variable", "Segoe UI";
    font-weight: 600;
    font-size: 12px;
    color: rgba(255, 255, 255, 0.9);
}
.control-center-menu .context-menu::item {
    background-color: transparent;
    padding: 6px 12px;
    margin: 2px 6px;
    border-radius: 4px;
    min-width: 100px;
}
.control-center-menu .context-menu::item:selected  {
    background-color: rgba(255, 255, 255, 0.1);
    color: #FFFFFF;
}
.control-center-menu .context-menu::separator {
    height: 1px;
    background-color: rgb(68, 68, 68);
    margin: 4px 0;
}
.control-center-menu .context-menu::indicator:unchecked {
    width: 4px;
    height: 12px;
    margin-left: 0;
    color: transparent;
    background-color: transparent;
}
.control-center-menu .context-menu::indicator:checked {
    width: 4px;
    height: 12px;
    background-color: #47AFF5;
    border-radius: 2px;
    margin-left: 0;
}
```

## Vista previa del widget
![Control Center YASB Widget](../assets/fb7acafb-294e-41e4-86bf-0b3f829d0223.png)
