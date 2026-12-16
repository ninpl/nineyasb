<a id="komorebi-menu-bandeja"></a>
<a id="desenfoque-informacion-emergente"></a>
<a id="glazewm-menu-bandeja"></a>
<a id="distribucion"></a>
<a id="informacion-emergente"></a>
<a id="estilo-de-barra"></a>
<a id="alineacion"></a>
# Archivo de configuración

La configuración usa el formato YAML y se guarda como `config` o `config.yaml`.
La ruta predeterminada es `C:/Users/{username}/.config/yasb/`. Si defines `YASB_CONFIG_HOME`, se usará esa carpeta.
Las opciones disponibles para cada widget se describen en su [documentación](../README.md#widgets).

## Variables de entorno

YASB puede cargar variables de entorno desde un archivo `.env`.
Así puedes guardar información sensible, como claves API o tokens, fuera de `config.yaml`.

- Guarda `.env` en la carpeta de configuración:
  `C:/Users/{username}/.config/yasb/.env`
  o en la ruta indicada por la variable `YASB_CONFIG_HOME`.
- Puedes referenciar las variables de `.env` desde `config.yaml` usando `env`, por ejemplo `api_key: env` o `api_key: "$env:YASB_WEATHER_API_KEY"`.
- El archivo `.env` se carga automáticamente al iniciar.

**Example `.env` file:**
```
YASB_WEATHER_API_KEY=your_api_key_here
YASB_GITHUB_TOKEN=your_github_token_here
YASB_WEATHER_LOCATION=your_location_here
# Some Qt settings
QT_SCREEN_SCALE_FACTORS="1.25;1"
QT_SCALE_FACTOR_ROUNDING_POLICY="PassThrough"
```

## Motor de fuentes de YASB
YASB admite varios motores de fuentes para mejorar la representación del texto.
Selecciona el motor con la variable `YASB_FONT_ENGINE`, ya sea en `.env` o en las variables de entorno de Windows.
Los valores admitidos son:
- `native`: Usa el motor de representación DirectWrite.
- `gdi`: Usa el motor de representación GDI.
- `freetype`: Usa el motor de representación FreeType.

> **Nota:**
> El motor predeterminado es GDI. Otros motores pueden representar las fuentes de forma distinta. Por ejemplo, con DirectWrite quizá debas cambiar `font-family: 'JetBrainsMono NFP';` por `font-family: 'JetBrainsMono Nerd Font Propo';`.


## Opciones globales
| Opción | Tipo | Predeterminado | Descripción |
|-------------------|---------|---------------|-------------|
| `watch_stylesheet`         | boolean | `true`        | Recarga la barra cuando cambian los estilos. |
| `watch_config`         | boolean    | `true`        | Recarga la barra cuando cambia la configuración. |
| `debug`      | boolean  | `false`   | Activa el modo de depuración y amplía los registros. |
| `update_check`      | boolean  | `true`   | Activa la búsqueda automática de actualizaciones. Solo funciona en una instalación. |
| `show_systray`      | boolean  | `true`   | Muestra u oculta el icono de YASB en la bandeja del sistema. |
| `system_colors`     | boolean  | `false`  | Genera automáticamente variables CSS a partir de los colores del tema de Windows. |
| `tooltip`           | object   | [Ver más abajo](#informacion-emergente) | Configuración global de la información emergente. |
| `komorebi`      | object  | [Ver más abajo](#komorebi-menu-bandeja)   | Opciones de Komorebi para el menú de la bandeja. |
| `glazewm`      | object  | [Ver más abajo](#glazewm-menu-bandeja)   | Opciones de GlazeWM para el menú de la bandeja. |

## Registros y diagnóstico
YASB guarda información para ayudar a diagnosticar problemas de widgets o de configuración.

- **Activar depuración:** establece `debug: true` en la configuración global.
- **Ver registros en la CLI:** ejecuta `yasbc log` para recibirlos en tiempo real.
- **Abrir el archivo de registro:** revisa `yasb.log` en la carpeta de configuración (de forma predeterminada, `C:/Users/{username}/.config/yasb/`).

## Información emergente
Opciones globales de los mensajes emergentes y su efecto de desenfoque.

| Opción | Tipo | Predeterminado | Descripción |
|-------------------|---------|---------------|-------------|
| `offset`          | integer | `5`           | Distancia en píxeles entre el mensaje y el elemento o la barra. |
| `blur_effect`     | object  | [Ver más abajo](#desenfoque-informacion-emergente) | Configuración global del desenfoque. |

### Desenfoque de la información emergente

| Opción | Tipo | Predeterminado | Descripción |
|-------------------|---------|---------------|-------------|
| `enabled`         | boolean | `false`       | Activa el desenfoque de los mensajes emergentes. |
| `dark_mode`       | boolean | `false`       | Activa el modo oscuro para el desenfoque. |
| `round_corners`   | boolean | `false`       | Redondea las esquinas. Solo surte efecto en Windows 11. |
| `round_corners_type` | string | `'normal'` | Tipo de esquina: `normal` o `small`. Solo surte efecto en Windows 11. |
| `border_color`    | string  | `'None'`      | Color del borde: `None`, `"system"` o un color hexadecimal como `"#ff0000"`. Solo surte efecto en Windows 11. |

> **Nota:**
> Las esquinas redondeadas, el color del borde y el tipo de esquina solo surten efecto en Windows 11.

**Ejemplo:**
```yaml
tooltip:
  offset: 5
  blur_effect:
    enabled: true
    dark_mode: false
    round_corners: true
    round_corners_type: "small"
    border_color: "None"
```


## Komorebi en el menú de la bandeja
Añade un submenú de Komorebi al menú del icono de YASB. No hay comandos definidos de forma predeterminada. El submenú aparece si Komorebi está instalado y has definido al menos un comando; solo mostrará las acciones configuradas.

| Opción | Tipo | Predeterminado | Descripción |
|-------------------|---------|---------------|-------------|
| `start_command`         | string | `None` | Comando para iniciar Komorebi. |
| `stop_command`         | string    | `None` | Comando para detener Komorebi. |
| `reload_command`      | string  | `None` | Comando para recargar la configuración de Komorebi. |

**Ejemplo:**
```yaml
komorebi:
  start_command: "komorebic start --whkd"
  stop_command: "komorebic stop --whkd"
  reload_command: "komorebic reload-configuration"
```


## GlazeWM en el menú de la bandeja
Añade un submenú de GlazeWM al menú del icono de YASB. No hay comandos definidos de forma predeterminada. El submenú aparece si GlazeWM está instalado y has definido al menos un comando; solo mostrará las acciones configuradas.

| Opción | Tipo | Predeterminado | Descripción |
|-------------------|---------|---------------|-------------|
| `start_command`         | string | `None` | Comando para iniciar GlazeWM. |
| `stop_command`         | string    | `None` | Comando para detener GlazeWM. |
| `reload_command`      | string  | `None` | Comando para recargar la configuración de GlazeWM. |

**Ejemplo:**
```yaml
glazewm:
  start_command: "glazewm.exe start"
  stop_command: "glazewm.exe command wm-exit"
  reload_command: "glazewm.exe command wm-exit && glazewm.exe start"
```


## Configuración de la barra
| Opción | Tipo | Predeterminado | Descripción |
|-------------------|---------|---------------|-------------|
| `enabled`         | boolean | `true`        | Activa o desactiva la barra. |
| `screens`         | list    | `['*']`       | Pantallas donde se mostrará la barra. Usa `['*']` para las pantallas no asignadas, `['**']` para todas o indica nombres como `['DELL P2419H (1)']`. |
| `class_name`      | string  | `"yasb-bar"`  | Nombre de la clase CSS de la barra. |
| `style`           | string  | `"bar"`       | Estilo visual: `"bar"` o `"adaptive"`. [Consulta la descripción](#estilo-de-barra). |
| `style_adaptive_exclude` | list | `[]`          | Widgets que `"adaptive"` deja fuera de la superficie dibujada. [Consulta la descripción](#estilo-de-barra). |
| `context_menu`    | boolean | `true`        | Activa el menú contextual al hacer clic derecho en la barra. |
| `alignment`       | object  | [Ver más abajo](#alineacion) | Alineación de la barra. |
| `blur_effect`     | object  | [Ver más abajo](#desenfoque) | Efecto de desenfoque de la barra. |
| `window_flags`    | object  | [Ver más abajo](#opciones-de-ventana) | Indicadores de ventana de la barra. |
| `dimensions`      | object  | `{width: "100%", height: 30}` | Dimensiones de la barra. El ancho puede ser un número de píxeles, un porcentaje como `"100%"` o `"50%"`, o `"auto"` para ajustarse al contenido. Con `"auto"`, el ancho se adapta a los widgets sin superar el ancho disponible de pantalla menos el relleno. |
| `padding`         | object  | `{top: 0, left: 0, bottom: 0, right: 0}` | Relleno de la barra. |
| `animation`       | object  | `{enabled: true, duration: 500}` | Animación de la barra. La duración se expresa en milisegundos y se usa al mostrarla u ocultarla. |
| `widgets`         | list  | `left[], center[], right[]` | Widgets activos y su ubicación. |
| `layouts`         | object  | [Ver más abajo](#distribucion) | Distribución de widgets en cada sección (`left`, `center`, `right`). |

> **note:**
> No se recomienda `"auto"` si usas widgets que actualizan datos constantemente (CPU, memoria, reloj, etc.). La barra podría cambiar de tamaño continuamente y parpadear o consumir más recursos.

> **Nota:**
> `screens` acepta una lista de nombres de pantalla. Usa `['*']` para las pantallas no asignadas o `['primary']` para mostrar la barra siempre en la principal.


### Estilo de la barra

| Option    | Description |
|-----------|-------------|
| `"bar"`      | Predeterminado: un rectángulo sólido con el `background-color` de `.yasb-bar`. |
| `"adaptive"` | La superficie sigue el contenido. Se dibuja un borde fino a lo largo de la barra y cada grupo (`left`, `center`, `right`) forma una isla alrededor de sus widgets. El espacio entre islas es transparente y deja ver el fondo. Puedes desactivar las islas desde la hoja de estilos para usar una barra de ancho completo. |

```yaml
bars:
  primary-bar:
    style: "adaptive"
```

La altura del borde, el radio de las esquinas, el relleno de cada grupo y la opción de dibujar islas
se controlan desde la hoja de estilos y se recargan con el tema. Consulta
[el estilo de barra adaptativa](Styling.md#adaptive-bar-style) para ver las propiedades disponibles.

> **Nota:**
> Las islas necesitan espacio entre grupos. Con ellas activadas, deja espacio suficiente
> entre los grupos. Una barra con `dimensions.width: "auto"`, o cuyos widgets ocupen
> todo el ancho, se dibuja como un rectángulo normal.

`style_adaptive_exclude` enumera los widgets bajo los que no se dibuja la isla. Esta termina
antes del widget y continúa después; así, un widget en medio de un grupo lo divide en
dos islas. No tiene efecto si desactivas las islas en la hoja de estilos, pues queda
una sola superficie.

```yaml
bars:
  primary-bar:
    style: "adaptive"
    style_adaptive_exclude: ["systray", "weather"]
```

Los nombres se toman de la sección `widgets`. El widget se dibuja normalmente, pero la superficie
desaparece bajo él. Los widgets dentro de un Agrupador no se excluyen por separado; al excluirlo,
se excluye el grupo completo.

### Alineación
| Opción | Tipo | Predeterminado | Descripción |
|-------------------|---------|---------------|-------------|
| `position`        | string  | `"top"`       | Posición de la barra: `"top"` o `"bottom"`. |
| `align`          | string |  `"center"` | Alineación de la barra: `"left"`, `"center"` o `"right"`. |

### Animación
Configura la transición de la barra al aparecer o desaparecer:

| Opción | Tipo | Predeterminado | Descripción |
|------------|---------|-----------|-------------|
| `enabled`  | boolean | `true`    | Anima la barra al mostrarla u ocultarla. |
| `duration` | integer | `500`     | Duración de la animación en milisegundos. |
| `type`     | string  | `"slide"` | Tipo de animación: `"slide"` (entra desde el borde de la pantalla) o `"fade"` (aparece o desaparece gradualmente). |


### Desenfoque
| Opción | Tipo | Predeterminado | Descripción |
|-------------------|---------|---------------|-------------|
| `enabled`         | boolean | `false`       | Activa el desenfoque. |
| `dark_mode`       | boolean | `false`       | Activa el modo oscuro y una sombra más marcada bajo la barra. |
| `round_corners`   | boolean | `false`       | Redondea las esquinas de la barra. Solo surte efecto en Windows 11. |
| `round_corners_type` | string | `'normal'` | Tipo de esquina: `normal` o `small`. Solo surte efecto en Windows 11. |
| `border_color`    | string  | `'system'`   | Color del borde: `None`, `"system"` o un color hexadecimal como `"#ff0000"`. Solo surte efecto en Windows 11. |

> **Nota:**
> Las esquinas redondeadas, el color del borde y el tipo de esquina solo surten efecto en Windows 11.

### Opciones de ventana
| Opción | Tipo | Predeterminado | Descripción |
|-------------------|---------|---------------|-------------|
| `always_on_top`   | boolean | `false`       | Mantiene la barra sobre las demás ventanas. |
| `windows_app_bar` | boolean | `false`       | Hace que la barra se comporte como una barra de aplicaciones de Windows. |
| `hide_on_fullscreen` | boolean | `false`    | Oculta la barra cuando una ventana está en pantalla completa. |
| `hide_on_maximized` | boolean | `false`    | Oculta la barra cuando una ventana está maximizada en su pantalla. Solo funciona si `windows_app_bar` es `false`. |
| `auto_hide` | boolean | `false`    | Oculta automáticamente la barra cuando no se usa. |

### Distribución
Cada sección (`left`, `center`, `right`) admite estas opciones:

| Opción | Tipo | Predeterminado | Descripción |
|-------------------|---------|---------------|-------------|
| `alignment`       | string  | Section-dependent | Alineación de los widgets dentro de la sección (`left`, `center`, `right`). |
| `stretch`         | boolean | `true`        | Estira los widgets para ocupar el espacio disponible. |

Example:
```yaml
layouts:
  left:
    alignment: "left"
    stretch: true
  center:
    alignment: "center"
    stretch: true
  right:
    alignment: "right"
    stretch: true
```

## Ejemplo con varias barras
> **Nota:**
> Para mostrar barras distintas en cada pantalla, define el nombre del monitor en `screens`. Puedes consultar los nombres con `yasbc monitor-information`.

### Asignar pantallas
- `screens: ['*']` - Muestra la barra en todas las pantallas **no asignadas** a otra barra.
- `screens: ['**']` - Muestra la barra en **todas las pantallas**, incluidas las ya asignadas.
- `screens: ['SCREEN_NAME']` - Muestra la barra en las pantallas indicadas.

```yaml
bars:
  status-bar:
    screens: ['DELL P2419H (1)']  # Show only on monitor 1
    widgets:
      left: ["clock"]
      center: ["cpu"]
      right: ["memory"]

  status-bar-2:
    screens: ['DELL P2419H (2)']  # Show only on monitor 2
    widgets:
      left: ["active_window"]
      center: ["media"]
      right: ["volume","power_menu"]

  status-bar-3:
    screens: ['*']  # Show on all unassigned screens
    widgets:
      center: ["weather"]

  global-taskbar:
    screens: ['**']  # Show on ALL screens (including monitors 1 and 2)
    widgets:
      left: ["taskbar"]

widgets:
    ...
```
