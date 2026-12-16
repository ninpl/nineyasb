# Widget: Acceso rápido
Buscador configurable con proveedores y acciones.

<a id="widget-options"></a>
## Opciones del widget

| Opción | Tipo | Predeterminado | Descripción |
| -------------------- | ------ | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `label`              | string | `"\uf002"`                                                                          | Etiqueta o icono del widget en la barra.                                                                               |
| `search_placeholder` | string | `"Search applications..."`                                                          | Texto provisional del campo de búsqueda.                                                                                  |
| `remember_last_query`| bool   | `false`                                                                             | Si se activa, la ventana emergente recuerda la última búsqueda y muestra sus resultados al volver a abrir el widget.             |
| `max_results`        | int    | `50`                                                                                | Cantidad máxima de resultados que se muestran (1–500).                                                                            |
| `show_icons`         | bool   | `true`                                                                              | Muestra iconos junto a los resultados de búsqueda.                                                                                      |
| `icon_size`          | int    | `32`                                                                                | Tamaño de los iconos de los resultados, en píxeles.                                                                                         |
| `home_page`          | bool   | `false`                                                                             | Muestra accesos directos a los proveedores cuando el campo de búsqueda está vacío.                                                                      |
| `compact_mode`       | bool   | `false`                                                                             | Si se activa, la ventana emergente se abre contraída y solo muestra la barra de búsqueda; se expande para mostrar resultados cuando empiezas a escribir. |
| `compact_text`       | bool   | `false`                                                                             | Si se activa, cada resultado ocupa una sola línea: la descripción aparece a la derecha del título en lugar de debajo. |
| `providers`          | dict   | [Ver más abajo](#providers) | Configuración de cada proveedor de búsqueda.                                                                                 |
| `popup`              | dict   | [Ver más abajo](#popup-options) | Ajustes de apariencia de la ventana emergente.                                                                                       |
| `keybindings`        | list   | `[]`                                                                                | Atajos de teclado globales para mostrar u ocultar la ventana emergente.                                                                              |
| `callbacks`          | dict   | [Ver más abajo](#callbacks) | Acciones para los botones del ratón.                                                                                                  |

<a id="callbacks"></a>
## Acciones de retorno

La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_quick_launch"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_quick_launch` - Open o close el quick launch popup.
- `do_nothing`: no hace nada.
- `exec <command>`: ejecuta un comando, por ejemplo `exec cmd.exe /c start ms-settings:network`.

<a id="popup-options"></a>
## Opciones de la ventana emergente

| Opción | Tipo | Predeterminado | Descripción |
| -------------------- | ------ | ---------- | ------------------------------------------------------------------------- |
| `width`              | int    | `720`      | Ancho de la ventana emergente, en píxeles.                                      |
| `height`             | int    | `480`      | Alto de la ventana emergente, en píxeles.                                     |
| `blur`               | bool   | `true`     | Activa el desenfoque del fondo (Windows 11).                               |
| `round_corners`      | bool   | `true`     | Redondea las esquinas de la ventana emergente.                               |
| `round_corners_type` | string | `"normal"` | Tipo de redondeado de las esquinas (`"normal"` o `"small"`).                           |
| `border_color`       | string | `"System"` | Color del borde de la ventana emergente (`"System"`, un valor hexadecimal o `"None"`).           |
| `dark_mode`          | bool   | `true`     | Fuerza los colores del modo oscuro en la ventana emergente (Windows 11).                        |

### Modos de pantalla

La opción `screen` de un atajo de teclado selecciona la pantalla donde se abre la ventana emergente:

| Mode        | Descripción |
| ----------- | --------------------------------------------------------------- |
| `"active"`  | Muestra la ventana emergente en la pantalla de la ventana enfocada. |
| `"cursor"`  | Muestra la ventana emergente en la pantalla donde está el cursor.             |
| `"primary"` | Siempre muestra la ventana emergente en el monitor principal.                       |

> [!NOTE]
> Si usas varios monitores con una barra en cada pantalla, solo se muestra una ventana emergente a la vez, independientemente de qué pantalla la haya activado.

## Proveedores

Acceso rápido usa proveedores basados en complementos. Cada proveedor gestiona un tipo de búsqueda y se puede activar de forma independiente. Se inicia automáticamente o al escribir su prefijo en el campo de búsqueda.

**Índice de proveedores**

- [Aplicaciones](#apps-provider)
- [Binance](#binance-provider)
- [Marcadores](#bookmarks-provider)
- [Calculadora](#calculator-provider)
- [Historial del portapapeles](#clipboard-history-provider)
- [Color](#color-provider)
- [Divisas](#currency-provider)
- [Herramientas para desarrolladores](#developer-tools-provider)
- [Emoji](#emoji-provider)
- [Búsqueda de archivos](#file-search-provider)
- [Notificaciones de GitHub](#github-notifications-provider)
- [Hacker News](#hacker-news-provider)
- [Información de IP y red](#ip-and-network-info-provider)
- [Finalizar proceso](#kill-process-provider)
- [Visor de puertos](#port-viewer-provider)
- [Configuración](#settings-provider)
- [Fragmentos de texto](#snippets-provider)
- [Conexiones SSH](#ssh-provider)
- [Comandos del sistema](#system-commands-provider)
- [Conversor de unidades](#unit-converter-provider)
- [VS Code](#vscode-provider)
- [Búsqueda web](#web-search-provider)
- [Selector de ventanas](#window-switcher-provider)
- [Windows Terminal](#windows-terminal-provider)
- [Reloj mundial](#world-clock-provider)
- [WSL](#wsl-provider)

### Proveedor de aplicaciones

Busca las aplicaciones instaladas (accesos directos del menú Inicio). Es el proveedor predeterminado cuando no se escribe un prefijo.

| Opción | Tipo | Predeterminado | Descripción |
| ------------------ | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`          | bool   | `true`  | Activa o desactiva el proveedor de aplicaciones.                                                    |
| `prefix`           | string | `"*"`   | Prefijo de activación. `"*"` incluye el proveedor en los resultados predeterminados.                             |
| `priority`         | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |
| `show_recent`      | bool   | `true`  | Muestra primero las aplicaciones usadas recientemente.                                              |
| `max_recent`       | int    | `10`    | Cantidad máxima de aplicaciones recientes que se muestran.                                            |
| `show_description` | bool   | `true`  | Muestra una descripción breve de la aplicación.                                         |

### Proveedor de Binance

Obtiene las cotizaciones de criptomonedas de Binance y permite convertir rápidamente entre pares de divisas.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | --------------------- | ------------------------------------------------------------------------- |
| `enabled`  | bool   | `false`               | Activa o desactiva el proveedor de Binance.                                      |
| `prefix`   | string | `crypto`              | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                  |
| `priority` | int    | `0`                   | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |
| `pairs`    | list   | `["BTC/USDT"]`        | Pares de intercambio que se consultan de forma predeterminada si no se indica uno concreto (por ejemplo, `["BTC/USDT", "ETH/USDT"]`).         |
| `round`    | int    | `2`                   | Cantidad de decimales del resultado.                                   |
| `open_url` | bool   | `false`               | Abre la página de intercambio de Binance en vez de limitarse a copiar el resultado.         |
| `domain`   | string | `api-gcp.binance.com` | Dominio de la API de Binance.             |

### Consultas compatibles

- `btc`: usa los pares configurados.
- `eth usdt` o `eth/usdt`: consulta directa de un par.
- `5 btc usdt` o `5 btc to usdt`: conversión de una cantidad.
- `52.4k sol/eth`: admite los sufijos `k`, `m`, `b` y `t`.

> [!NOTE]
> Los endpoints `*.binance.com` no están disponibles en Estados Unidos. Si estás allí, usa los endpoints correspondientes `*.binance.us`.

### Proveedor de marcadores

Busca y abre marcadores del navegador. Escribe `*` seguido de una búsqueda (por ejemplo, `*github` o `*recetas`). Compatible con Chrome, Edge, Brave, Vivaldi, Chromium y Firefox.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ----------- | ------------------------------------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false`     | Activa o desactiva el proveedor de marcadores.                                                                             |
| `prefix`   | string | `"*"`       | Prefijo de activación. `"*"` incluye el proveedor en los resultados predeterminados.                                                           |
| `priority` | int    | `0`         | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero.                               |
| `browser`  | string | `"all"`     | Navegador del que se leen los marcadores: `"all"`, `"chrome"`, `"edge"`, `"brave"`, `"firefox"`, `"vivaldi"` o `"zen"`. |
| `profile`  | string | `"Default"` | Nombre del perfil del navegador Chromium (por ejemplo, `"Default"` o `"Profile 1"`).                                                  |

Los marcadores se guardan en memoria y se vuelven a cargar cuando cambia su archivo. La búsqueda compara el título, la URL y la carpeta.

> [!NOTE]
> Con `browser: "all"` (valor predeterminado), se cargan marcadores de todos los navegadores compatibles instalados. Se conservan los duplicados. Para limitar la búsqueda a uno, indica su nombre en `browser`.

### Proveedor de calculadora

Evalúa expresiones matemáticas. Escribe `=` seguido de una expresión (por ejemplo, `=2+2` o `=sqrt(144)`).

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de calculadora.                                              |
| `prefix`   | string | `"="`   | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

### Proveedor del historial del portapapeles

Consulta y recupera elementos del historial del portapapeles de Windows. Escribe `cb` para ver los recientes, `cb <término>` para filtrar o `cb clear` para mostrar la acción «Borrar historial del portapapeles». Admite texto sin formato, texto enriquecido (HTML) e imágenes con vista previa. Pulsa Intro para copiar un elemento al portapapeles.

| Opción | Tipo | Predeterminado | Descripción |
| ----------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`      | bool   | `false` | Activa o desactiva el proveedor del historial del portapapeles.                                       |
| `prefix`       | string | `"cb"`  | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority`     | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |
| `max_items`    | int    | `30`    | Cantidad máxima de elementos del historial que se muestran.                                   |
| `show_preview` | bool   | `true`  | Muestra un panel de vista previa del texto o la imagen. Pulsa `Alt+P` para mostrarlo u ocultarlo. |

Usage:

- Pulsa Intro en un resultado para copiarlo al portapapeles.
- Haz clic derecho en un resultado para copiarlo o eliminarlo del historial.

> [!NOTE]
> El proveedor requiere que el historial del portapapeles de Windows esté activado. Si la función está desactivada o no se puede acceder a ella, Acceso rápido mostrará un aviso y permitirá abrir la configuración del portapapeles.

### Proveedor de color

Selecciona colores de la pantalla y convierte entre los formatos HEX, RGB, HSL, HSV, HWB, LAB, LCH, OKLAB y OKLCH. Escribe `c:` seguido de un color (por ejemplo, `c:#FF5500`, `c:rgb(255,85,0)` o `c:coral`).

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `true`  | Activa o desactiva el proveedor de color.                                                   |
| `prefix`   | string | `"c:"`  | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

Formatos de entrada admitidos:

- HEX: `#FF5500`, `#F50`, `FF5500`
- RGB: `rgb(255, 85, 0)` o `255, 85, 0`
- HSL: `hsl(20, 100%, 50%)`
- HWB: `hwb(20, 0%, 0%)`
- LAB: `lab(62.83, 51.28, 64.35)`
- LCH: `lch(62.83, 82.34, 51.42)`
- OKLAB: `oklab(0.6726, 0.0834, 0.1221)`
- OKLCH: `oklch(0.6726, 0.148, 55.65)`
- Named colors: `coral`, `steelblue`, `crimson`, etc.

Muestra las nueve representaciones (HEX, RGB, HSL, HSV, HWB, LAB, LCH, OKLAB y OKLCH). Pulsa Intro en un resultado para copiar su valor.

### Proveedor de divisas

Convierte divisas con los tipos diarios del Banco Central Europeo (BCE). Escribe `$` seguido de una cantidad y los códigos de las divisas (por ejemplo, `$100 usd eur` o `$50 gbp jpy`). Los tipos se guardan localmente durante 12 horas; se puede usar la caché sin conexión.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de divisas.                                                |
| `prefix`   | string | `"$"`   | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

Formatos de entrada:

- `$100 usd eur`: convierte 100 USD a EUR.
- `$50 gbp to jpy`: convierte 50 GBP a JPY. La palabra `to` es opcional.
- `$usd eur`: muestra el tipo de cambio de 1 USD a EUR.
- `$usd`: muestra la conversión de 1 USD a las divisas más comunes.
- `$eur`: muestra un resumen de los tipos de cambio del euro.

Haz clic en un resultado para copiar el valor convertido al portapapeles.

> [!NOTE]
> Los tipos de cambio se obtienen del BCE y se guardan en caché durante 12 horas. Si no hay conexión ni datos en caché, se muestra un aviso. Si la red no está disponible, se usan los datos almacenados, aunque estén desactualizados.

### Proveedor de herramientas para desarrolladores

Colección de utilidades habituales para desarrolladores, disponible desde Acceso rápido. Todas las operaciones se ejecutan localmente: no requieren conexión ni claves API y ofrecen resultados inmediatos.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | -------------------------------------------- |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de herramientas para desarrolladores. |
| `prefix`   | string | `"dev"` | Prefijo que activa el proveedor.             |
| `priority` | int    | `0`     | Prioridad de visualización (los valores altos aparecen primero).     |

**Herramientas disponibles:**

| Comando  | Descripción | Ejemplo                     |
| -------- | -------------------------------------------------- | --------------------------- |
| `uuid`   | Genera identificadores UUID v4 (cantidad opcional).           | `dev uuid` o `dev uuid 10` |
| `hash`   | Calcula hashes MD5, SHA1, SHA256 o SHA512.                   | `dev hash hello world`      |
| `base64` | Codifica en Base64 y decodifica automáticamente si el texto es válido.           | `dev base64 hello`          |
| `url`    | Codifica o decodifica una URL con codificación porcentual.                          | `dev url hello world`       |
| `jwt`    | Decodifica el contenido de un token JWT.                           | `dev jwt eyJhbG...`         |
| `lorem`  | Genera párrafos o palabras Lorem ipsum.              | `dev lorem`                 |
| `ts`     | Convierte marcas de tiempo Unix a fechas y viceversa.          | `dev ts 1700000000`         |
| `pw`     | Genera contraseñas aleatorias seguras (longitud opcional). | `dev pw` o `dev pw 32`     |

**Ejemplos de uso:**

- Escribe `dev` para ver todas las herramientas disponibles.
- Escribe `dev uuid` para generar 5 UUID aleatorios. Haz clic en uno para copiarlo.
- Escribe `dev hash mypassword` para calcular hashes MD5, SHA1, SHA256 y SHA512.
- Escribe `dev base64 hello` para codificar texto; pega un texto Base64 para decodificarlo.
- Escribe `dev jwt <token>` para decodificar el contenido JWT y mostrar las marcas de tiempo.
- Escribe `dev ts` para ver la marca de tiempo Unix actual; usa `dev ts 1700000000` para convertir una marca.
- Escribe `dev pw 24` para generar una contraseña de 24 caracteres.

> [!NOTE]
> Todas las herramientas para desarrolladores funcionan sin conexión y usan la biblioteca estándar de Python. Haz clic en un resultado para copiarlo al portapapeles.

### Proveedor de emoji

Busca y copia emojis al portapapeles. Escribe `:` seguido de un nombre (por ejemplo, `:smile`, `:fire` o `:heart`).

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de emoji.                                                   |
| `prefix`   | string | `":"`   | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

Busca por nombre, alias o etiqueta del emoji. Haz clic en un resultado para copiar el carácter al portapapeles.

### Proveedor de búsqueda de archivos

Busca archivos y carpetas del sistema. Escribe `/` seguido del nombre de archivo (por ejemplo, `/readme.txt`). Admite patrones glob como `/*.mp3` o `/config*.json`.

| Opción | Tipo | Predeterminado | Descripción |
| ----------- | ------ | -------- | ------------------------------------------------------------------------------------ |
| `enabled`      | bool   | `false`  | Activa o desactiva el proveedor de búsqueda de archivos.                                             |
| `prefix`       | string | `"/"`    | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority`     | int    | `0`      | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |
| `backend`      | string | `"auto"` | Motor de búsqueda: `"auto"`, `"everything"`, `"index"` o `"disk"`.                    |
| `show_path`    | bool   | `true`   | Muestra la ruta de la carpeta contenedora y el tamaño del archivo en la descripción del resultado.                 |
| `show_preview` | bool   | `false`  | Muestra un panel de vista previa con el icono del archivo y sus metadatos. Pulsa `Alt+P` para mostrarlo u ocultarlo. |

#### Backends

| Backend        | Descripción |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `"auto"`       | Prueba primero Everything, luego el índice y, como último recurso, el disco.                                                                                                                                                      |
| `"everything"` | Usa el SDK integrado de [Everything](https://www.voidtools.com/) para buscar en el índice. Everything debe estar en ejecución. Admite instalaciones normales, portátiles o mediante [Scoop](https://scoop.sh/). |
| `"index"`      | Usa el indexador de búsqueda de Windows mediante ADODB/SystemIndex. Solo busca en ubicaciones indexadas.                                                                                                                                 |
| `"disk"`       | Busca todo el disco con Win32 `FindFirstFileExW`. No requiere un índice y funciona en cualquier sistema, aunque es más lento que Everything.                                                                                                       |

> [!NOTE]
> El widget incluye la biblioteca DLL del SDK de Everything, por lo que no hace falta configurarla manualmente. Para obtener el mejor rendimiento, instala [Everything](https://www.voidtools.com/) de voidtools. El widget detecta instalaciones hechas con el instalador oficial, Scoop o la carpeta estándar de archivos de programa. Si Everything no está en ejecución, te ofrecerá iniciarlo.

> [!NOTE]
> El motor `"disk"` solo examina unidades locales fijas. Omite las unidades extraíbles (USB), de red y CD/DVD, además de carpetas del sistema y directorios habituales de caché o compilación como `Windows`, `$Recycle.Bin`, `node_modules` y `.git`.

### Proveedor de notificaciones de GitHub

Consulta notificaciones de GitHub desde Acceso rápido. Escribe `gh` para verlas agrupadas por estado de lectura y ordenadas de más reciente a más antigua. Al hacer clic en una notificación, se abre en el navegador y se marca como leída. Usa la misma capa de API de GitHub que el widget de la barra.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de notificaciones de GitHub.                                    |
| `prefix`   | string | `"gh"`  | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |
| `token`    | string | `"env"` | Token de acceso personal de GitHub. Usa `"env"` para leer la variable de entorno `YASB_GITHUB_TOKEN` o escribe directamente el token. |

**Ejemplos de uso:**

- Escribe `gh` para cargar y mostrar todas las notificaciones. Se obtienen datos nuevos cada vez que se abre la ventana emergente.
- Escribe `gh review` para filtrar por título, repositorio, tipo o motivo.
- Haz clic en una notificación para abrirla en el navegador y marcarla como leída.
- Haz clic derecho en una notificación para:
  - **Copiar URL:** copia la dirección de la notificación.
  - **Marcar como leída:** marca una notificación como leída.
  - **Marcar todas como leídas:** marca todas las notificaciones como leídas.

> [!NOTE]
> El proveedor consulta notificaciones nuevas cada vez que se abre la ventana emergente; no usa una caché antigua. Si el widget de la barra y este proveedor usan el mismo token, el widget se actualiza al consultar o marcar notificaciones como leídas.

**Autenticación:**

Puedes indicar un [token de acceso personal clásico](https://github.com/settings/tokens) con el ámbito `notifications` en la opción `token`, usar `"env"` para leer `YASB_GITHUB_TOKEN` o dejar el campo vacío. Si no hay un token configurado, al seleccionar el resultado `gh` se abrirá un cuadro para iniciar sesión y autorizar GitHub desde el navegador. El token OAuth se guarda en `%LOCALAPPDATA%\YASB\github_token`.

### Proveedor de Hacker News

Consulta y busca noticias de Hacker News desde Acceso rápido. Escribe `hn` para ver temas (Front Page, Newest, Best, Ask HN, Show HN, Jobs, Best Comments y Active) y selecciona uno para cargar las historias. También puedes añadir una palabra para filtrar (por ejemplo, `hn newest rust`) o buscarla en todo Hacker News (por ejemplo, `hn python`).

Al hacer clic en una historia, se abre en el navegador predeterminado. Haz clic derecho para abrir sus comentarios o copiar su URL.

| Opción | Tipo | Predeterminado | Descripción |
| ----------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`   | bool   | `false` | Activa o desactiva el proveedor de Hacker News.                                             |
| `prefix`    | string | `"hn"`  | Prefijo que activa el proveedor.                                             |
| `priority`  | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |
| `cache_ttl` | int    | `300`   | Tiempo de caché de los resultados del canal, en segundos.                   |
| `max_items` | int    | `30`    | Cantidad máxima de historias que se obtienen por tema (el límite de hnrss.org es 100).               |

**Temas disponibles:**

| Tema           | Descripción |
| -------------- | ---------------------------------------------- |
| `frontpage`    | Historias destacadas de la portada de HN               |
| `newest`       | Historias enviadas más recientemente                |
| `best`         | Historias con más votos                  |
| `ask`          | Publicaciones y debates de Ask HN                   |
| `show`         | Proyectos y lanzamientos de la comunidad Show HN        |
| `jobs`         | Ofertas de trabajo de empresas de YC                 |
| `bestcomments` | Comentarios con más votos de Hacker News  |
| `active`       | Publicaciones con debates activos |

**Ejemplos de uso:**

- `hn`: muestra todos los temas.
- `hn frontpage`: carga las historias de portada.
- `hn newest rust`: busca «rust» entre las historias recientes.
- `hn python`: busca «python» en todo HN.
- `hn ask`: consulta las publicaciones de Ask HN.

Cada resultado de historia muestra:

- **Título:** título de la historia.
- **Descripción:** votos, cantidad de comentarios, autor y tiempo transcurrido (por ejemplo, `42 puntos │ 15 comentarios │ autor │ hace 3 h`).

**Acciones del menú contextual:**

- **Abrir comentarios de HN:** abre la página de debate de Hacker News.
- **Copiar URL:** copia la dirección de la historia.

> [!NOTE]
> El proveedor de Hacker News usa los canales RSS de [hnrss.org](https://hnrss.org). Guarda resultados en memoria y en disco para reducir las consultas de red. No requiere una clave API.

### Proveedor de información de IP y red

Muestra datos de las interfaces de red locales, consulta la IP pública, calcula subredes, analiza direcciones IP, consulta DNS y enumera direcciones MAC. Todas las operaciones, salvo la consulta de IP pública, funcionan sin conexión.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ---------------------------------------------- |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de información de IP y red. |
| `prefix`   | string | `"ip"`  | Prefijo que activa el proveedor.               |
| `priority` | int    | `0`     | Prioridad de visualización (los valores altos aparecen primero).       |

**Herramientas disponibles:**

| Comando  | Descripción | Ejemplo                  |
| -------- | -------------------------------------------------- | ------------------------ |
| `info`   | Muestra las interfaces locales (IP, MAC y máscara de subred).       | `ip info`                |
| `public` | Consulta tu IP externa, proveedor de Internet y ubicación (requiere conexión).     | `ip public`              |
| `calc`   | Calculadora de subredes con notación CIDR.               | `ip calc 192.168.1.0/24` |
| `check`  | Analiza una IP (tipo, clase, formato binario, hexadecimal y DNS inverso). | `ip check 10.0.0.1`      |
| `dns`    | Resuelve un nombre de host a direcciones IP.                   | `ip dns google.com`      |
| `mac`    | Enumera las direcciones MAC de todos los adaptadores.                     | `ip mac`                 |

**Ejemplos de uso:**

- Escribe `ip` para ver todas las herramientas.
- Escribe `ip info` para ver las interfaces locales IPv4 e IPv6, las direcciones MAC y las máscaras de subred.
- Escribe `ip public` para consultar tu IP pública, proveedor, ubicación y zona horaria.
- Escribe `ip calc 10.0.0.0/16` para ver la red, la dirección de difusión, el intervalo de hosts y el total de hosts.
- Escribe `ip check 172.16.5.1` para ver el tipo (privada), la clase (B) y las representaciones binaria y hexadecimal.
- Escribe `ip dns github.com` para resolver direcciones IPv4 e IPv6.
- Escribe `ip mac` para enumerar las direcciones MAC de los adaptadores.

> [!NOTE]
> La consulta de IP pública usa [ip-api.com](http://ip-api.com).

### Proveedor para finalizar procesos

Busca y finaliza procesos en ejecución. Escribe `!` seguido del nombre de un proceso (por ejemplo, `!notepad`).

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor para finalizar procesos.                                            |
| `prefix`   | string | `"!"`   | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

### Proveedor del visor de puertos

Muestra los puertos TCP/UDP (mediante `netstat`), el PID asociado y el nombre del proceso.

Escribe `pv` seguido de filtros opcionales (por ejemplo, `pv 80`, `pv tcp 443` o `pv kill 80`):

- `pv 80`: muestra las entradas del puerto local 80.
- `pv tcp 443`: muestra las entradas TCP del puerto local 443.
- `pv udp 53`: muestra las entradas UDP del puerto local 53.
- `pv chrome`: muestra los puertos de los procesos cuyo nombre coincide con «chrome» (incluye todos los estados TCP).
- `pv kill 80`: finaliza el proceso asociado al puerto 80, si se puede identificar.
- `pv kill 12345`: finaliza el proceso con PID 12345. Los números superiores a 65 535 se interpretan como PID.
- `pv kill chrome`: finaliza los procesos cuyo nombre coincide con «chrome».

Los números de puerto se buscan por coincidencia parcial. Por ejemplo, `pv udp 5` puede coincidir con `500`, `5353`, `5985`, etc. Los filtros de texto buscan en los nombres de procesos, direcciones, protocolos y estados.

Al seleccionar un resultado normal (que no sea `kill`), se copia un resumen al portapapeles.

| Opción | Tipo | Predeterminado | Descripción |
| --------------------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`             | bool   | `false` | Activa o desactiva el proveedor del visor de puertos.                                             |
| `prefix`              | string | `"pv"`  | Trigger prefix.                                                                      |
| `priority`            | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |
| `tcp_listening_only`  | bool   | `true`  | De forma predeterminada, solo muestra las entradas TCP `LISTENING`.                                        |
| `include_established` | bool   | `false` | Incluye entradas TCP que no estén en estado `LISTENING` (por ejemplo, `ESTABLISHED`).                            |

<a id="settings-provider"></a>
### Proveedor de configuración de Windows

Accede rápidamente a las páginas de Configuración de Windows. Escribe `@` seguido del nombre de un ajuste (por ejemplo, `@wifi`, `@bluetooth` o `@display`).

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de configuración.                                                |
| `prefix`   | string | `"@"`   | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

### Proveedor de fragmentos de texto

Guarda y escribe fragmentos de texto en la ventana que estaba enfocada. Escribe `;` para verlos ordenados por uso reciente o `;meeting` para filtrarlos por nombre o contenido. Al seleccionar un fragmento, se cierra la ventana emergente y se escribe el texto en la ventana anterior mediante SendInput. También puedes crear y editar fragmentos desde el panel de vista previa.

Los fragmentos admiten variables de plantilla, que se sustituyen cuando los usas:

| Variable            | Descripción |
| ------------------- | ------------------------------------------ |
| `{{date}}`          | Fecha actual (formato predeterminado: AAAA-MM-DD). |
| `{{date:%d/%m/%Y}}` | Fecha actual con un formato personalizado.         |
| `{{time}}`          | Hora actual (formato predeterminado: HH:MM:SS).   |
| `{{time:%I:%M %p}}` | Hora actual con un formato personalizado.         |
| `{{datetime}}`      | Fecha y hora actuales.                     |
| `{{clipboard}}`     | Texto actual del portapapeles.                    |
| `{{username}}`      | Nombre de usuario de Windows.                          |

Haz clic derecho en un fragmento para copiarlo, editarlo o eliminarlo.

| Opción | Tipo | Predeterminado | Descripción |
| ------------ | ------ | ------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `enabled`    | bool   | `true`  | Activa o desactiva el proveedor de fragmentos.                                                                                             |
| `prefix`     | string | `";"`   | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                                                                          |
| `priority`   | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero.                                              |
| `type_delay` | int    | `200`   | Retraso en milisegundos antes de escribir, una vez cerrada la ventana emergente. Auméntalo si la ventana de destino necesita más tiempo para recuperar el foco. |

### Proveedor SSH

Consulta e inicia conexiones SSH definidas en `~/.ssh/config`. Escribe `ssh` para enumerar los hosts. Puedes abrir una terminal normalmente o como administrador, y copiar el comando SSH al portapapeles.

| Opción | Tipo | Predeterminado | Descripción |
| ----------------- | ------ | ------------------ | ------------------------------------------------------------------------------------ |
| `enabled`         | bool   | `false`            | Activa o desactiva el proveedor SSH.                                                     |
| `prefix`          | string | `"ssh"`            | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority`        | int    | `0`                | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |
| `ssh_config_path` | string | `""`              | Ruta al archivo de configuración SSH. Si se deja vacía, se usa `~/.ssh/config`.          |

**Ejemplos de uso:**

- Escribe `ssh` para ver todos los hosts definidos en la configuración SSH.
- Escribe `ssh webserver` para filtrar por alias, nombre de host o nombre de usuario.
- Haz clic en un host para abrir una sesión de terminal.
- Haz clic derecho en un host para **Abrir**, **Abrir como administrador**, **Copiar comando SSH** o **Editar conexión**.
- Selecciona **Editar conexión** para abrir un formulario en el panel de vista previa. Puedes cambiar el alias, el nombre o IP del host, el usuario, el puerto y el archivo de identidad. Los cambios se guardan en el archivo SSH al guardar el formulario.

> [!NOTE]
> Se omiten los hosts con comodines (por ejemplo, `Host *`). El proveedor vuelve a leer el archivo de configuración al abrirse, por lo que detecta inmediatamente los hosts nuevos. Al editar un host, solo se modifica su bloque `Host`; se conservan las demás entradas, comentarios y líneas vacías.

<a id="system-commands-provider"></a>
### Proveedor de comandos del sistema

Ofrece acciones habituales del sistema. Escribe `>` seguido de un comando (por ejemplo, `>shutdown` o `>lock`).

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de comandos del sistema.                                         |
| `prefix`   | string | `">"`   | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

Comandos disponibles: `shutdown`, `restart`, `sleep`, `hibernate`, `lock`, `sign out`, `force shutdown`, `force restart`.

### Proveedor de conversión de unidades

Convierte unidades de medida. Escribe `~` seguido de una cantidad y unidades (por ejemplo, `~10 kg to lb` o `~100 f to c`). Admite longitud, peso, volumen, velocidad, datos, tiempo y temperatura.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false` | Activa o desactiva el conversor de unidades.                                          |
| `prefix`   | string | `"~"`   | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

Categorías compatibles:

- **Length:** mm, cm, m, km, in, ft, yd, mi, nmi
- **Weight:** mg, g, kg, t, oz, lb, st
- **Volume:** ml, l, gal, qt, pt, cup, floz, tbsp, tsp
- **Speed:** m/s, km/h, mph, knots, ft/s
- **Data:** b, kb, mb, gb, tb, pb
- **Time:** ms, s, min, h, d, wk, yr
- **Temperature:** c, f, k

Si no indicas la unidad de destino, se muestran conversiones habituales de la misma categoría. Haz clic en un resultado para copiar el valor.

### Proveedor de VS Code

Busca y abre proyectos, carpetas y archivos recientes directamente en Visual Studio Code. Escribe `vsc` (o el prefijo configurado) para ver el historial reciente, o `vsc <consulta>` para buscar por coincidencia aproximada. Los resultados se ordenan según la consulta.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ---------------------------------------- |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de VS Code.      |
| `prefix`   | string | `"vsc"` | Prefijo que activa el proveedor.         |
| `priority` | int    | `0`     | Prioridad de visualización (los valores altos aparecen primero). |
| `state_storage_path` | string | `''` | Ruta absoluta a la carpeta que contiene los datos del editor. Consulta los ejemplos más abajo. |

**Ejemplos de uso:**

- Escribe `vsc` para ver los proyectos recientes de VS Code, ordenados por fecha.
- Escribe `vsc yasb` para buscar carpetas o archivos recientes que coincidan aproximadamente con «yasb».
- Al seleccionar un proyecto, se abre inmediatamente mediante el comando `code`.

> [!NOTE]
> El proveedor consulta en modo de solo lectura la base SQLite interna de VS Code (`state.vscdb`) para evitar bloqueos. VS Code no necesita estar en ejecución.
> **state_storage_path** es la ruta absoluta al archivo `state.vscdb`. Por ejemplo: `C:\Users\user\.vscode-shared\sharedStorage\state.vscdb` para Visual Studio Code o `C:\Users\user\AppData\Roaming\Windsurf\User\globalStorage\state.vscdb` para Windsurf. Si se deja vacía, se usa la ruta predeterminada de Visual Studio Code.

### Proveedor de búsqueda web

Abre una búsqueda web en el navegador predeterminado. Escribe `?` seguido de una consulta (por ejemplo, `?python docs`). El motor configurado aparece **primero** en los resultados, seguido del resto de motores disponibles.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ---------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false`    | Activa o desactiva el proveedor de búsqueda web.                                              |
| `prefix`   | string | `"?"`      | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`        | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |
| `engine`   | string | `"google"` | Motor de búsqueda preferido, que aparece primero. Debajo se muestran los demás motores.               |
| `custom_engines` | list[{engine: string, name: string, url: string, description: string, icon: string}] | [] | Lista de motores de búsqueda personalizados que no se incluyen de forma predeterminada. El icono debe ser una cadena SVG. Si no se define, se usa un icono predeterminado. |
| `remove_engines` | list[str]  | []  | Motores predeterminados que quieres quitar de los resultados. |

Motores predeterminados:

| Engine            | Descripción |
| ----------------- | ----------------------------------- |
| `"google"`        | Búsqueda web de Google (predeterminado)         |
| `"bing"`          | Búsqueda web de Bing                     |
| `"brave"`         | Búsqueda privada con Brave       |
| `"duckduckgo"`    | Búsqueda privada de DuckDuckGo           |
| `"wikipedia"`     | Búsqueda de artículos de Wikipedia            |
| `"github"`        | Búsqueda de repositorios y código en GitHub |
| `"youtube"`       | Búsqueda de vídeos de YouTube                |
| `"reddit"`        | Búsqueda de publicaciones y comunidades de Reddit |
| `"stackoverflow"` | Preguntas y respuestas de programación en Stack Overflow      |
| `"x"`             | Búsqueda de publicaciones en X (antes Twitter)    |

Puedes añadir tus propios motores en `custom_engines` y quitar los predeterminados que no quieras, como en este ejemplo:
```yaml
      web_search:
        enabled: true
        prefix: "?"
        priority: 19
        engine: "brave"
        custom_engines:
          - engine: "brave"
            name: "Brave"
            url: "https://search.brave.com/search?q={}"
            description: "Private Búsqueda web"
            icon: '<svg viewBox="0 0 300 345" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid"><defs><linearGradient x1="0%" y1="50.017894%" x2="100.096998%" y2="50.017894%" id="linearGradient-1"><stop stop-color="#fff" offset="0%"/><stop stop-color="#fff" stop-opacity="0.9576" offset="14.13%"/><stop stop-color="#fff" stop-opacity="0.7" offset="100%"/></linearGradient><linearGradient x1="-0.0390588235%" y1="49.9824538%" x2="100%" y2="49.9824538%" id="linearGradient-2"><stop stop-color="#F1F1F2" offset="0%"/><stop stop-color="#E4E5E6" offset="9.191442%"/><stop stop-color="#D9DADB" offset="23.57%"/><stop stop-color="#D2D4D5" offset="43.8%"/><stop stop-color="#D0D2D3" offset="100%"/></linearGradient></defs><rect width="300" height="345" rx="70" ry="70" fill="#F15A22"/><g transform="translate(22,22)"><path d="M256 97.1 246.7 72l6.4-14.4c.8-1.9.4-4-1-5.5l-17.5-17.7c-7.7-7.7-19.1-10.4-29.4-6.8l-4.9 1.7L173.5.3 128.2 0h-.3L82.3.4 55.6 29.6l-4.8-1.7c-10.4-3.7-21.9-.9-29.6 7L3.4 52.8c-1.2 1.2-1.5 2.9-.9 4.4l6.7 15-9.2 25.1 6 22.7 27.2 103.3c3.1 11.9 10.3 22.3 20.4 29.5 0 0 33 23.3 65.5 44.4 2.9 1.9 5.9 3.2 9.1 3.2s6.2-1.3 9.1-3.2c36.6-24 65.5-44.5 65.5-44.5 10-7.2 17.2-17.6 20.3-29.5l27-103.3 5.9-22.8z" fill="#F15A22" stroke="#fff" stroke-width="8" stroke-linejoin="round"/><path d="M134 184.801c-1.2-.5-2.5-.9-2.9-.9h-1.6-1.6c-.4 0-1.7.4-2.9.9l-13 5.4c-1.2.5-3.2 1.4-4.4 2l-19.6 10.2c-1.2.6-1.3 1.7-.2 2.5l17.3 12.2c1.1.8 2.8 2.1 3.8 3l7.7 6.6c1 1 2.6 2.4 3.6 3.3l7.4 6.6c1 1 2.6 1 3.6 0l7.6-6.6c1-.9 2.6-2.3 3.6-3.3l7.7-6.7c1-.9 2.7-2.2 3.8-3l17.3-12.3c1.1-.8 1-1.9-.2-2.5l-19.6-10c-1.2-.6-3.2-1.5-4.4-2l-13-5.4z" fill="#fff" stroke="#fff" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M227.813 101.557c.4-1.3.4-1.8.4-1.8 0-1.3-.1-3.5-.3-4.8l-1-2.9c-.6-1.2-1.6-3.1-2.4-4.2l-11.3-16.7c-.7-1.1-2-2.8-2.9-3.9l-14.6-18.3c-.8-1-1.6-1.9-1.7-1.8h-.2s-1.1.2-2.4.4l-22.3 4.4c-1.3.3-3.4.7-4.7.9l-.4.1c-1.3.2-3.4.1-4.7-.3l-18.7-6c-1.3-.4-3.4-1-4.6-1.3 0 0-3.8-.9-6.9-.8-3.1 0-6.9.8-6.9.8-1.3.3-3.4.9-4.6 1.3l-18.7 6c-1.3.4-3.4.5-4.7.3l-.4-.1c-1.3-.2-3.4-.7-4.7-.9l-22.5-4.2c-1.3-.3-2.4-.4-2.4-.4h-.2c-.1 0-.9.8-1.7 1.8L47.713 67.457c-.8 1-2.1 2.8-2.9 3.9l-11.3 16.7c-.7 1.1-1.8 3-2.4 4.2l-1 2.9c-.2 1.3-.4 3.5-.3 4.8 0 0 0 .4.4 1.8.7 2.4 2.4 4.6 2.4 4.6.8 1 2.3 2.7 3.2 3.6l33.1 35.2c.9 1 1.2 2.8.7 4l-6.9 16.3c-.5 1.2-.6 3.2-.1 4.5l1.9 5.1c1.6 4.3 4.3 8.1 7.9 11l6.7 5.4c1 .8 2.8 1.1 4 .5l21.2-10.1c1.2-.6 3-1.8 4-2.7l15.2-13.7c2.2-2 2.3-5.4.3-7.6l-31.9-21.5c-1.1-.7-1.5-2.3-.9-3.5l14-26.4c.6-1.2.7-3.1.2-4.3l-1.7-3.9c-.5-1.2-2-2.6-3.2-3.1l-41.1-15.4c-1.2-.5-1.2-1 0-1.1l26.5-2.5c1.3-.1 3.4.1 4.7.4l23.6 6.6c1.3.4 2.1 1.7 1.9 3l-8.2 44.9c-.2 1.3-.2 3.1.1 4.1.3 1 1.6 1.9 2.9 2.2l16.4 3.5c1.3.3 3.4.3 4.7 0l15.3-3.5c1.3-.3 2.6-1.3 2.9-2.2.3-1 .4-2.8.1-4.1l-8.1-44.9c-.2-1.3.6-2.6 1.9-3l23.6-6.6c1.3-.4 3.4-.5 4.7-.4l26.5 2.5c1.2.1 1.3.6 0 1.1l-41.1 15.4c-1.2.5-2.7 1.9-3.2 3.1l-1.7 3.9c-.5 1.2-.5 3.1.2 4.3l14.1 26.4c.6 1.2.2 2.8-.9 3.5l-31.9 21.5c-2.1 2.1-1.9 5.6.3 7.6l15.2 13.7c1 .9 2.8 2.1 4 2.7l21.3 10.1c1.2.6 3 .3 4-.5l6.7-5.4c3.6-2.9 6.3-6.7 7.8-11l1.9-5.1c.5-1.2.4-3.2-.1-4.5l-6.9-16.3c-.5-1.2-.2-3 .7-4l33.1-35.2c.9-.9 2.3-2.6 3.2-3.6-.2-.3 1.6-2.5 2.2-4.9z" fill="#fff" stroke="#fff" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/></g></svg>'
        remove_engines:
          - "google"
          - "bing"
```

### Proveedor del selector de ventanas

Busca y cambia rápidamente entre ventanas de aplicaciones abiertas. Escribe `win` seguido del título de la ventana o el nombre de la aplicación para filtrar la lista. Si no indicas una consulta, las ventanas aparecen en orden Z.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false`  | Activa o desactiva el proveedor del selector de ventanas.                                         |
| `prefix`   | string | `"win"` | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

### Proveedor de Windows Terminal

Consulta e inicia perfiles de Windows Terminal. Escribe `wt` para enumerar los perfiles de las versiones instaladas (Stable, Preview y Canary). Se agrupan por instalación y se pueden abrir normalmente o como administrador desde el menú contextual.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de Windows Terminal.                                        |
| `prefix`   | string | `"wt"`  | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

**Ejemplos de uso:**

- Escribe `wt` para ver los perfiles de todas las versiones de terminal instaladas.
- Escribe `wt powershell` para filtrar los perfiles por nombre.
- Haz clic en un perfil para iniciarlo.
- Haz clic derecho en un perfil para **Abrir** o **Abrir como administrador**.

**Versiones de terminal compatibles:**

| Variante | Familia de paquetes                                      |
| -------------------------- | --------------------------------------------------- |
| Windows Terminal (Stable)  | `Microsoft.WindowsTerminal_8wekyb3d8bbwe`           |
| Windows Terminal Preview   | `Microsoft.WindowsTerminalPreview_8wekyb3d8bbwe`    |
| Windows Terminal Canary    | `Microsoft.WindowsTerminalCanary_8wekyb3d8bbwe`     |

> [!NOTE]
> El proveedor vuelve a buscar terminales instalados cada vez que se abre la ventana emergente, por lo que detecta automáticamente las nuevas versiones y perfiles.

### Proveedor de WSL

Consulta y administra las distribuciones del Subsistema de Windows para Linux (WSL). Escribe `wsl` para ver las distribuciones instaladas y su estado. Puedes iniciarlas, detenerlas, abrir un shell, establecer la predeterminada o anular su registro. También puedes mostrar distribuciones disponibles en el catálogo en línea.

| Opción | Tipo | Predeterminado | Descripción |
| ------------- | ------ | -------- | ------------------------------------------------------------------------------------ |
| `enabled`     | bool   | `false`  | Activa o desactiva el proveedor de WSL.                                                     |
| `prefix`      | string | `"wsl"`  | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority`    | int    | `0`      | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |
| `show_online` | bool   | `true`   | Muestra debajo de las instaladas las distribuciones disponibles en el catálogo en línea. |

**Ejemplos de uso:**

- Escribe `wsl` para enumerar las distribuciones instaladas.
- Escribe `wsl ubuntu` para filtrar por nombre.
- Pulsa **Intro** en una distribución en ejecución para **detenerla**.
- Pulsa **Intro** en una distribución detenida para **iniciarla**.
- Haz clic derecho en una distribución para **Abrir el shell**, **Iniciar/Detener**, **Establecer como predeterminada** o **Anular el registro**.
- Escribe `wsl` y pulsa Intro en una distribución en línea para abrir una terminal y ejecutar `wsl --install -d <name>`.

### Proveedor de reloj mundial

Muestra la hora actual en ciudades de todo el mundo. Escribe `tz` para ver las ciudades fijadas (o una lista predeterminada si no has fijado ninguna), o `tz tokyo` para filtrar por ciudad. Haz clic en un resultado para copiar la hora al portapapeles. Haz clic derecho en una ciudad para fijarla o quitarla. Las ciudades fijadas aparecen primero y se muestran de forma predeterminada.

| Opción | Tipo | Predeterminado | Descripción |
| ---------- | ------ | ------- | ------------------------------------------------------------------------------------ |
| `enabled`  | bool   | `false` | Activa o desactiva el proveedor de reloj mundial.                                             |
| `prefix`   | string | `"tz"`  | Prefijo de activación. Usa `"*"` para incluirlo en los resultados predeterminados.                             |
| `priority` | int    | `0`     | Orden cuando varios proveedores comparten prefijo. Los valores más bajos aparecen primero. |

Cada resultado muestra:

- **Título:** nombre de la ciudad y hora actual (por ejemplo, `Tokio - 2:30`).
- **Descripción:** fecha, diferencia con UTC y diferencia con la hora local (por ejemplo, `mié., 14 feb. - UTC+9 (14 h por delante)`).

> [!NOTE]
> El reloj mundial usa el módulo integrado `zoneinfo` de Python; no requiere llamadas a API ni dependencias externas. La hora se actualiza en tiempo real.

## Referencia de prefijos de proveedores

El prefijo de cada proveedor se puede configurar. Asigna `"*"` a `prefix` para incluirlo en los resultados predeterminados, sin prefijo. Estos son los valores predeterminados:

| Prefijo | Proveedor             | Ejemplo            |
| ------ | -------------------- | ------------------ |
| `*`    | Aplicaciones                 | `notepad`          |
| `*`    | Marcadores            | `*github`          |
| `=`    | Calculadora           | `=2*pi`            |
| `cb`   | Historial del portapapeles    | `cb notepad`       |
| `c:`   | Color                | `c:#FF5500`        |
| `$`    | Divisas             | `$100 usd eur`     |
| `dev`  | Herramientas para desarrolladores      | `dev uuid`         |
| `:`    | Emoji                | `:fire`            |
| `/`    | Búsqueda de archivos          | `/report.docx`     |
| `gh`   | Notificaciones de GitHub | `gh review`        |
| `hn`   | Hacker News          | `hn frontpage`     |
| `ip`   | Información de IP y red    | `ip info`          |
| `!`    | Finalizar proceso         | `!chrome`          |
| `pv`   | Visor de puertos          | `pv 80`            |
| `@`    | Configuración             | `@wifi`            |
| `;`    | Fragmentos de texto             | `;meeting notes`   |
| `ssh`  | Conexiones SSH      | `ssh webserver`    |
| `>`    | Comandos del sistema      | `>lock`            |
| `~`    | Conversor de unidades       | `~10 kg to lb`     |
| `vsc`  | VS Code               | `vsc project`      |
| `?`    | Búsqueda web           | `?python tutorial` |
| `win`  | Selector de ventanas      | `win notepad`      |
| `wt`   | Windows Terminal     | `wt powershell`    |
| `tz`   | Reloj mundial          | `tz tokyo`         |
| `wsl`  | WSL                  | `wsl ubuntu`       |

## Configuración mínima de ejemplo para activar solo el proveedor de aplicaciones
```yaml
quick_launch:
  type: "yasb.quick_launch.QuickLaunchWidget"
  options:
    label: "<span>\uf002</span>"
    search_placeholder: "Search applications..."
    max_results: 30
    show_icons: true
    icon_size: 32
    popup:
      width: 720
      height: 480
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
      dark_mode: true
    callbacks:
      on_left: "toggle_quick_launch"
    keybindings:
      - keys: "alt+space"
        action: "toggle_quick_launch"
```

## Ejemplo de configuración enabling multiple providers

```yaml
quick_launch:
  type: "yasb.quick_launch.QuickLaunchWidget"
  options:
    label: "<span>\uf002</span>"
    search_placeholder: "Search applications..."
    max_results: 50
    show_icons: true
    icon_size: 32
    providers:
      apps:
        enabled: true
        prefix: "*"
        priority: 0
        show_recent: true
        max_recent: 5
        show_description: true
      bookmarks:
        enabled: true
        prefix: "*"
        priority: 1
        browser: "all"
        profile: "Default"
      calculator:
        enabled: true
        prefix: "="
        priority: 2
      clipboard_history:
        enabled: true
        prefix: "cb"
        priority: 3
        max_items: 30
      color:
        enabled: true
        prefix: "c:"
        priority: 4
      currency:
        enabled: true
        prefix: "$"
        priority: 5
      dev_tools:
        enabled: true
        prefix: "dev"
        priority: 6
      emoji:
        enabled: true
        prefix: ":"
        priority: 7
      file_search:
        enabled: true
        prefix: "/"
        priority: 8
        backend: "auto"
        show_path: true
      github_notifications:
        enabled: true
        prefix: "gh"
        priority: 9
        token: "env"
      hacker_news:
        enabled: true
        prefix: "hn"
        priority: 10
        cache_ttl: 300
        max_items: 30
      ip_info:
        enabled: true
        prefix: "ip"
        priority: 11
      kill_process:
        enabled: true
        prefix: "!"
        priority: 12
      port_viewer:
        enabled: true
        prefix: "pv"
        priority: 13
        tcp_listening_only: true
        include_established: false
      settings:
        enabled: true
        prefix: "@"
        priority: 14
      snippets:
        enabled: true
        prefix: ";"
        priority: 15
        type_delay: 200
      system_commands:
        enabled: true
        prefix: ">"
        priority: 16
      unit_converter:
        enabled: true
        prefix: "~"
        priority: 17
      vscode:
        enabled: true
        prefix: "vsc"
        priority: 18
      web_search:
        enabled: true
        prefix: "?"
        priority: 19
        engine: "google"
      window_switcher:
        enabled: true
        prefix: "win"
        priority: 20
      windows_terminal:
        enabled: true
        prefix: "wt"
        priority: 21
      world_clock:
        enabled: true
        prefix: "tz"
        priority: 22
      wsl:
        enabled: true
        prefix: "wsl"
        priority: 23
        show_online: true
    popup:
      width: 720
      height: 480
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
      dark_mode: true
    callbacks:
      on_left: "toggle_quick_launch"
    keybindings:
      - keys: "alt+space"
        action: "toggle_quick_launch"
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Etiqueta o icono que se muestra en la barra. Puede incluir HTML y fuentes de iconos.
- **search_placeholder:** Texto provisional que aparece cuando el campo de búsqueda está vacío.
- **max_results:** Cantidad máxima de resultados que se muestran entre todos los proveedores.
- **show_icons:** Indica si se muestran iconos junto a cada resultado.
- **icon_size:** Tamaño de los iconos de aplicaciones, en píxeles. Solo se aplica a iconos de imagen.
- **home_page:** Si está activado, muestra accesos directos a los proveedores cuando el campo de búsqueda está vacío.
- **providers:** Configuración de cada proveedor de búsqueda. Se pueden activar y configurar por separado.
    - **_apps:_** busca aplicaciones y ordena los resultados según la frecuencia y la recencia de uso. Consulta la tabla del proveedor de aplicaciones.
    - **_binance:_** cotizaciones de criptomonedas en Binance y conversiones rápidas con el prefijo `crypto`. Permite configurar `pairs`, `round`, `open_url` y `domain`.
    - **_bookmarks:_** busca y abre marcadores de Chrome, Edge, Brave, Vivaldi, Chromium y Firefox. Permite configurar `browser` y `profile`.
    - **_calculator:_** evalúa expresiones matemáticas con el prefijo `=`.
    - **_clipboard_history:_** consulta y recupera texto, texto enriquecido e imágenes del historial del portapapeles de Windows. Usa `max_items` para limitar los resultados.
    - **_color:_** selecciona colores de la pantalla y los convierte entre HEX, RGB, HSL, HSV, HWB, LAB, LCH, OKLAB y OKLCH con el prefijo `c:`.
    - **_currency:_** convierte divisas con los tipos diarios del BCE mediante el prefijo `$`. Los tipos se guardan en caché durante 12 horas.
    - **_dev_tools:_** utilidades para desarrolladores (UUID, hashes, Base64, JWT, Lorem ipsum, marcas de tiempo y contraseñas) con el prefijo `dev`.
    - **_emoji:_** busca y copia emojis con el prefijo `:`.
    - **_file_search:_** busca archivos y carpetas con el prefijo `/`. Usa Everything, el indexador de Windows o un análisis completo del disco.
    - **_github_notifications:_** consulta notificaciones de GitHub con el prefijo `gh`. Requiere un token de acceso personal.
    - **_hacker_news:_** consulta y busca historias de Hacker News con el prefijo `hn`. Admite la exploración por temas y la búsqueda por palabras.
    - **_ip_info:_** muestra información de red local, consulta la IP pública, calcula subredes y consulta DNS con el prefijo `ip`.
    - **_kill_process:_** busca y finaliza procesos con el prefijo `!`.
    - **_port_viewer:_** muestra puertos TCP/UDP y el PID y nombre del proceso asociado (mediante `netstat`). Admite filtros y finalización de procesos.
    - **_settings:_** acceso directo a páginas de Configuración de Windows con el prefijo `@`.
    - **_snippets:_** guarda y escribe fragmentos de texto con el prefijo `;`. Admite variables de plantilla y edición integrada.
    - **_system_commands:_** acciones del sistema (apagar, reiniciar, bloquear, etc.) con el prefijo `>`.
    - **_unit_converter:_** convierte unidades de longitud, peso, volumen, velocidad, datos, tiempo y temperatura con el prefijo `~`.
    - **_vscode:_** abre archivos y carpetas recientes en Visual Studio Code con el prefijo `vsc`. Usa búsqueda aproximada.
    - **_web_search:_** busca en la web desde el navegador con el prefijo `?`. Muestra primero el motor preferido.
    - **_window_switcher:_** busca y cambia entre ventanas abiertas con el prefijo `win`.
    - **_windows_terminal:_** consulta e inicia perfiles de Windows Terminal (Stable, Preview y Canary) con el prefijo `wt`.
    - **_world_clock:_** muestra la hora de ciudades de todo el mundo con el prefijo `tz`. Fija ciudades con el botón derecho.
    - **_wsl:_** consulta y administra distribuciones WSL con el prefijo `wsl`. Permite iniciarlas, detenerlas, abrir un shell, establecer la predeterminada y anular su registro. También puede mostrar el catálogo en línea.
- **compact_text:** Si está activado, cada resultado ocupa una sola línea y la descripción aparece a la derecha. Resulta útil para mostrar más elementos a la vez.
- **popup:** Ajustes de apariencia de la ventana emergente.
    - **_width:_** Ancho de la ventana emergente, en píxeles.
    - **_height:_** Alto de la ventana emergente, en píxeles.
    - **_blur:_** Activa el desenfoque del fondo (requiere Windows 11).
    - **_round_corners:_** Redondea las esquinas de la ventana emergente.
    - **_round_corners_type:_** Tipo de redondeado de las esquinas (`"normal"` o `"small"`).
    - **_border_color:_** Color del borde de la ventana emergente: `"System"` para usar el color de énfasis del sistema, un valor hexadecimal o `"None"`.
    - **_dark_mode:_** Fuerza los colores del modo oscuro en la ventana emergente (Windows 11).
- **keybindings:** Lista de atajos de teclado globales. Cada entrada debe indicar `keys` (la combinación, por ejemplo, `"win+space"`) y `action` (la acción que se ejecuta, por ejemplo, `"toggle_quick_launch"`). `screen` es opcional; admite `"active"`, `"cursor"` o `"primary"` y, de forma predeterminada, vale `"active"`. Selecciona la pantalla donde aparece la ventana emergente. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los botones del ratón. Consulta [Acciones](#callbacks).

## Ejemplo de estilos

```css
/* Quick Launch Widget */
.quick-launch-widget .icon {
	font-size: 14px;
	padding: 0 4px;
}
.quick-launch-widget .icon:hover {
	color: #fff;
}

/* Quick Launch Popup - main window */
.quick-launch-popup .container {
	background-color: rgba(29, 29, 29, 0.452);
}
/* Search bar container */
.quick-launch-popup .search {
	padding: 12px 16px;
	background-color: transparent;
	border-bottom: 1px solid rgba(255, 255, 255, 0.15);
}
/* Search loader line color */
.quick-launch-popup .search .cargador-line {
	color: #449bff;
}
.quick-launch-popup .search .search-icon {
	font-family: "Segoe Fluent Icons";
	font-size: 18px;
	color: rgba(255, 255, 255, 0.6);
	padding-right: 8px;
	min-width: 18px;
}
.quick-launch-popup .search .search-submit-icon {
	font-family: "Segoe Fluent Icons";
	font-size: 18px;
	color: rgba(255, 255, 255, 0.6);
	min-width: 18px;
}
.quick-launch-popup .search .search-input {
	background: transparent;
	border: none;
	color: #ffffff;
	font-size: 16px;
	font-family: "Segoe UI";
	font-weight: 400;
	padding: 4px 0;
}
/* Search prefix styling (e.g., ">" for commands) */
.quick-launch-popup .search .prefix {
	background: #2167d8;
	border-radius: 6px;
	color: #ffffff;
	padding: -2px 8px 0px 8px;
	margin-top: 2px;
	margin-right: 4px;
	font-size: 13px;
	font-weight: 600;
	font-family: "Segoe UI";
	max-height: 28px;
}

/* Results list */
.quick-launch-popup .results {
	background: transparent;
	padding: 8px;
}
/* Individual result item here you can set font size for title */
.quick-launch-popup .results-list-view {
	font-size: 16px;
	font-family: "Segoe UI";
	font-weight: 600;
	color: #ffffff;
}
.quick-launch-popup .results-list-view .description {
	color: rgba(255, 255, 255, 0.6);
	font-size: 11px;
	font-family: "Segoe UI";
	font-weight: 600;
}
.quick-launch-popup .results-list-view .separator {
    color: rgba(255, 255, 255, 0.6);
    font-size: 13px;
    font-family: 'Segoe UI';
    font-weight: 600;
    padding: 4px 0 4px 12px;
}
/* Result item hover and selected states */
.quick-launch-popup .results-list-view::item {
	padding: 12px;
	border-radius: 8px;
}
.quick-launch-popup .results-list-view::item:hover,
.quick-launch-popup .results-list-view::item:selected {
	background-color: rgba(128, 130, 158, 0.1);
}
/* Empty state when no results found */
.quick-launch-popup .results-empty-text {
	font-size: 24px;
	font-family: "Segoe UI";
	color: rgb(255, 255, 255);
	padding-top: 8px;
}

/* Preview Pane */
.quick-launch-popup .preview {
	background: rgba(0, 0, 0, 0);
	border-left: 1px solid rgba(255, 255, 255, 0.06);
}
.quick-launch-popup .preview .preview-text {
	font-size: 13px;
	color: rgba(255, 255, 255, 0.85);
	padding: 8px 12px;
	font-family: "Segoe UI";
	background-color: rgba(255, 255, 255, 0.03);
	border: none;
}
.quick-launch-popup .preview .preview-image {
	background-color: rgba(255, 255, 255, 0.03);
	padding: 8px 12px;
}
.quick-launch-popup .preview .preview-meta {
	padding: 6px 12px;
	border-top: 1px solid rgba(255, 255, 255, 0.06);
	font-family: "Segoe UI";
}
.quick-launch-popup .preview .preview-meta .preview-title {
	font-size: 14px;
	font-weight: 600;
	color: rgb(255, 255, 255);
	font-family: "Segoe UI";
	margin-bottom: 10px;
	margin-left: -2px;
}

.quick-launch-popup .preview .preview-meta .preview-subtitle {
	font-size: 12px;
	color: rgba(255, 255, 255, 0.8);
	font-family: "Segoe UI";
	padding-bottom: 1px;
}

/* Preview inline edit form (.preview.edit) */
.quick-launch-popup .preview.edit .preview-title {
	font-size: 13px;
	font-family: "Segoe UI";
	font-weight: 600;
	color: #ffffff;
	padding: 8px 12px 4px 12px;
}
.quick-launch-popup .preview.edit .preview-line-edit {
	background: rgba(255, 255, 255, 0.06);
	border: 1px solid rgba(255, 255, 255, 0.12);
	border-radius: 4px;
	color: #ffffff;
	font-size: 13px;
	font-family: "Segoe UI";
	padding: 6px 8px;
	margin: 0 12px;
}
.quick-launch-popup .preview.edit .preview-line-edit:focus {
	border-color: rgba(255, 255, 255, 0.3);
}
.quick-launch-popup .preview.edit .preview-text-edit {
	background: rgba(255, 255, 255, 0.06);
	border: 1px solid rgba(255, 255, 255, 0.12);
	border-radius: 4px;
	color: #ffffff;
	font-size: 13px;
	font-family: "Segoe UI";
	padding: 6px 8px;
	margin: 0 12px;
}
.quick-launch-popup .preview.edit .preview-text-edit:focus {
	border-color: rgba(255, 255, 255, 0.3);
}
.quick-launch-popup .preview.edit .preview-actions {
	padding: 8px 12px;
}
.quick-launch-popup .preview.edit .preview-btn {
	background: rgb(45, 46, 48);
	border: none;
	border-radius: 4px;
	color: rgba(255, 255, 255, 0.8);
	font-size: 12px;
	font-family: "Segoe UI";
	font-weight: 600;
	padding: 4px 16px;
}
.quick-launch-popup .preview.edit .preview-btn:hover {
	background: rgb(59, 60, 63);
}
.quick-launch-popup .preview.edit .preview-btn.save {
	background: rgb(12, 81, 190);
	color: #ffffff;
}
.quick-launch-popup .preview.edit .preview-btn.save:hover {
	background: rgb(19, 90, 204);
}
```

> [!NOTE]
> Este widget usa iconos SVG de forma predeterminada, que no se pueden modificar con CSS. Algunos elementos también tienen opciones de estilo limitadas.

> [!IMPORTANT]
> El widget Acceso rápido usa `QMenu`, que admite varios estilos. Puedes personalizar el menú con CSS. Consulta la sección sobre [estilos de menús contextuales](../Styling.md#context-menu-styling).

## Vista previa del widget

![Widget Acceso rápido de YASB](../assets/3c5a8b2f-e7d1f4a9-6c8b-4d2e-9f1a3e5c7b2d.png)
