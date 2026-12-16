# Opciones del widget: OBS

Muestra información de OBS Studio.

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `connection` | dict | `{host: "localhost", port: 4455, password: ""}` | Datos de conexión al servidor OBS WebSocket. |
| `icons` | dict | [Ver más abajo](#icons-options) | Iconos para la grabación, la cámara virtual, el modo de estudio y la transmisión. |
| `hide_when_not_recording` | boolean | `false` | Oculta el widget cuando no se está grabando. |
| `blinking_icon` | boolean | `true` | Hace parpadear el icono de grabación o transmisión cuando está activo. |
| `show_record_time` | boolean | `false` | Muestra la duración de la grabación. |
| `show_virtual_cam` | boolean | `false` | Muestra el estado de la cámara virtual. |
| `show_studio_mode` | boolean | `false` | Muestra el estado del modo de estudio. |
| `show_stream` | boolean | `false` | Muestra el estado de la transmisión. |
| `show_stream_time` | boolean | `false` | Muestra la duración de la transmisión. |
| `show_scene_name` | boolean | `false` | Muestra el nombre de la escena actual de OBS. |
| `show_stream_stats` | boolean | `false` | Muestra la tasa de bits de la transmisión (kb/s) y los fotogramas perdidos. |
| `tooltip` | boolean | `true` | Activa o desactiva las ayudas emergentes de los botones. |
| `keybindings` | list | `[]` | Atajos de teclado opcionales. Consulta [Acciones (solo atajos)](#callbacks-hotkey-only) y [Combinaciones de teclas](../Keybindings.md). |


<a id="icons-options"></a>
## Opciones de iconos

La opción `icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
icons:
  recording: "\ueba7"
  stopped: "\ueba7"
  paused: "\ueba7"
  virtual_cam_on: "\udb81\udda0"
  virtual_cam_off: "\udb81\udda0"
  studio_mode_on: "\udb84\uddd8"
  studio_mode_off: "\udb84\uddd8"
  streaming: "\udb82\udd02"
  streaming_stopped: "\udb82\udd02"
```

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
obs:
  type: "yasb.obs.ObsWidget"
  options:
    connection:
      host: "localhost"
      port: 4455
      password: "your_password"
    icons:
      recording: "\ueba7"
      stopped: "\ueba7"
      paused: "\ueba7"
      virtual_cam_on: "\udb81\udda0"
      virtual_cam_off: "\udb81\udda0"
      studio_mode_on: "\udb84\uddd8"
      studio_mode_off: "\udb84\uddd8"
      streaming: "\udb82\udd02"
      streaming_stopped: "\udb82\udd02"
    hide_when_not_recording: false
    blinking_icon: true
    show_record_time: true
    show_virtual_cam: true
    show_studio_mode: true
    show_stream: true
    show_stream_time: true
    show_scene_name: true
    show_stream_stats: true
    tooltip: true
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **connection:** Datos de conexión al servidor OBS WebSocket.. Go to Tools -> WebSocket Server Settings in OBS to enable el WebSocket server.
- **icons:** Icons para different states:
  - `recording`, `stopped`, `paused` - Record button states
  - `virtual_cam_on`, `virtual_cam_off` - Virtual camera button states
  - `studio_mode_on`, `studio_mode_off` - Studio mode button states
  - `streaming`, `streaming_stopped` - Stream button states
- **hide_when_not_recording:** Hide el entire widget cuando no hayt recording.
- **blinking_icon:** Blink el record/stream icon cuando está activo (opacity toggles between 0.6 y 1.0).
- **show_record_time:** Display recording duration next to el record button.
- **show_virtual_cam:** Show a clickable button para virtual camera status.
- **show_studio_mode:** Show a clickable button para studio mode status.
- **show_stream:** Show a clickable button para stream status.
- **show_stream_time:** Display streaming duration next to el stream button.
- **show_scene_name:** Display el current OBS program scene name. Updates automatically when el scene changes.
- **show_stream_stats:** Display stream bitrate (kbps) y dropped frames count (e.g. `3500 kbps 5/2400 dropped`) while streaming. Updates every second.
- **tooltip:** Activa o desactiva las ayudas emergentes al pasar el cursor sobre los botones.

## Comportamiento de los clics

Cada botón del widget responde al clic izquierdo:

| Botón | Acción del clic izquierdo |
|--------|-------------------|
| Botón de grabación | Iniciar o detener la grabación |
| Botón de cámara virtual | Activar o desactivar la cámara virtual |
| Botón de modo estudio | Activar o desactivar el modo estudio |
| Botón de transmisión | Iniciar o detener la transmisión |

<a id="callbacks-hotkey-only"></a>
## Acciones de retorno (Hotkey Only)

Callbacks son available only via keybindings y cannot be assigned to mouse clicks en el widget.

| Callback | Descripción |
|----------|-------------|
| `toggle_record` | Toggle recording on/off |
| `start_record` | Start recording |
| `stop_record` | Stop recording |
| `pause_record` | Pause recording |
| `resume_record` | Resume recording |
| `toggle_record_pause` | Toggle pause/resume |
| `toggle_virtual_cam` | Toggle virtual camera |
| `toggle_studio_mode` | Toggle studio mode |
| `toggle_stream` | Toggle stream on/off |
| `start_stream` | Start streaming |
| `stop_stream` | Stop streaming |

<a id="keybinding-example"></a>
### Ejemplo de atajos de teclado

```yaml
obs:
  type: "yasb.obs.ObsWidget"
  options:
    # ... other options
    keybindings:
      - keys: "ctrl+shift+r"
        action: "toggle_record"
      - keys: "ctrl+shift+p"
        action: "toggle_record_pause"
      - keys: "ctrl+shift+v"
        action: "toggle_virtual_cam"
      - keys: "ctrl+shift+b"
        action: "toggle_stream"
```

## Ejemplo de estilos

```css
.obs-widget {
    padding: 0 5px;
}
.obs-widget .widget-container {
    /* Container for all buttons */
}
/* Icon styles (all icons) */
.obs-widget .icon {
    min-width: 20px;
    max-width: 20px;
    font-size: 14px;
    min-height: 24px;
}
/* Record button states (icon class) */
.obs-widget .icon.record.recording {
    color: #ff3b3b;
}
.obs-widget .icon.record.paused {
    color: #bfc93b;
}
.obs-widget .icon.record.stopped {
    color: #90939c;
}

/* Record time label (label class) */
.obs-widget .label.record-time {
    font-size: 12px;
    font-family: "Segoe UI";
    color: #ffffff;
}

/* Virtual camera button (icon class) */
.obs-widget .icon.virtual-cam.on {
    color: #c4ff3b;
}
.obs-widget .icon.virtual-cam.off {
    color: #90939c;
}

/* Studio mode button (icon class) */
.obs-widget .icon.studio-mode.on {
    color: #3ba0ff;
}
.obs-widget .icon.studio-mode.off {
    color: #90939c;
}

/* Stream button (icon class) */
.obs-widget .icon.stream.on {
    color: #ff3b3b;
}
.obs-widget .icon.stream.off {
    color: #90939c;
}
.obs-widget .icon.stream.starting {
    color: #ffaa3b;
}
.obs-widget .icon.stream.stopping {
    color: #ffaa3b;
}

/* Stream time label (label class) */
.obs-widget .label.stream-time {
    font-size: 12px;
    font-family: "Segoe UI";
    color: #ffffff;
}

/* Scene name label (label class) */
.obs-widget .label.scene-name {
    font-size: 12px;
    font-family: "Segoe UI";
    color: #c4ff3b;
}

/* Stream stats label (label class) */
.obs-widget .label.stream-stats {
    font-size: 12px;
    font-family: "Segoe UI";
    color: #aaaaaa;
}
```
