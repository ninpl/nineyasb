# Estilos y temas

## Archivo de estilos

Los estilos se definen en CSS y se guardan en `styles.css`.

La ruta predeterminada es `C:/Users/{username}/.config/yasb/`, o la que indiques en `YASB_CONFIG_HOME`.

## Temas de la comunidad

Si no quieres diseñar una barra ni escribir CSS desde cero, usa el **Administrador de temas** (`yasb_themes.exe`) para explorar, previsualizar e instalar estilos de la comunidad.

### Usar el Administrador de temas

Puedes abrirlo de estas formas:
* **Menú de la bandeja:** haz clic derecho en el icono de YASB y elige **Obtener temas**.
* **Abrir directamente:** ejecuta `yasb_themes.exe` desde la carpeta de instalación.

En la interfaz puedes:
* **Buscar y filtrar:** filtra los temas por nombre.
* **Leer la descripción:** consulta las funciones, los atajos y los widgets opcionales de cada tema.
* **Ampliar capturas:** coloca el puntero sobre una imagen para verla con la lupa.
* **Instalar con un clic:** descarga y activa un tema; antes se guarda una copia de tus archivos de configuración.

### Enlaces de instalación de temas (`yasb-themes://`)

YASB registra el protocolo `yasb-themes://` en Windows. Al pulsar instalar en un tema de [yasb.dev](https://yasb.dev), se abre el Administrador de temas y descarga el tema seleccionado.

***

## Estilos de la barra

Puedes aplicar estilos a la ventana principal con este selector:
- `.yasb-bar`

## Estilos de los grupos de widgets

Puedes aplicar estilos a cada grupo de widgets por separado con estos selectores:
- `.container-left`
- `.container-center`
- `.container-right`

<a id="adaptive-bar-style"></a>

## Estilo de barra adaptativa

Una barra con `style: "adaptive"` recibe la clase `.adaptive` y dibuja su propia forma en lugar de un rectángulo. De forma predeterminada, una línea fina recorre el borde y cada grupo de widgets forma una isla debajo. Los espacios entre islas son transparentes. Puedes desactivarlas para usar una barra de ancho completo y conservar las esquinas exteriores curvas.

El `background-color` de `.yasb-bar` rellena la forma y mantiene tus colores actuales. La forma se controla desde la hoja de estilos y se recarga con el tema.

```css
.yasb-bar.adaptive {
    background-color: rgba(20, 20, 22, 0.94);
    -qproperty-railheight: 4;
    -qproperty-islandradius: 16;
    -qproperty-grouppadding: 8;
}
```

| Propiedad | Predeterminado | Descripción |
|----------|---------|-------------|
| `-qproperty-railheight` | `4` | Altura de la línea que recorre el borde exterior. |
| `-qproperty-islandradius` | `16` | Radio de la curva entre la línea y la isla. El máximo es `(height - railheight) / 2`; en una barra de 40 px con una línea de 4 px, el límite es `18`. |
| `-qproperty-grouppadding` | `8` | Espacio alrededor del contenido del grupo. Aumenta la isla sin mover los widgets. Para moverlos, usa `padding` en `.container-left` y los selectores relacionados. |
| `-qproperty-islands` | `true` | Usa `false` para dibujar una barra sólida de ancho completo en vez de varias islas. `railheight`, `islandradius`, `grouppadding` y `style_adaptive_exclude` no tienen efecto en este modo. `edgeradius` sigue funcionando y curva las esquinas exteriores. |
| `-qproperty-edgeradius` | `0` | Curva las islas exteriores hacia los bordes de la pantalla. `0` desactiva la opción; [consulta abajo](#curving-into-the-screen-edges). |
| `-qproperty-borderwidth` | `0` | Ancho del borde interior que la propiedad CSS `border` no puede seguir. `0` lo desactiva; [consulta abajo](#bordering-the-shape). |
| `-qproperty-bordercolor` | transparent | Color de ese borde. Admite colores CSS, incluido `rgba()`. |

> **Nota:**
> Estas propiedades usan el prefijo `-qproperty-`, no el `qproperty-` de Qt. El guion inicial
> hace que los editores y analizadores lo reconozcan como un prefijo de proveedor y no lo marquen
> como desconocido. YASB elimina el guion antes de enviar la hoja de estilos a Qt, por lo que el
> efecto es el mismo. Escribe `-qproperty-`, no `qproperty-`.

> **Nota:**
> Los nombres de las propiedades van en minúsculas y solo funcionan con `style: "adaptive"`.
> Limítalas a `.yasb-bar.adaptive` para que las demás barras las ignoren.

> **Nota:**
> Qt lee cada `qproperty` una sola vez, cuando prepara el widget, y no borra el valor si eliminas
> la propiedad ([documentación de Qt](https://doc.qt.io/qt-6/stylesheet-syntax.html#setting-qobject-properties)).
> Los cambios se aplican al guardar, pero al borrar una línea el valor anterior permanece hasta
> reiniciar YASB. Restablece el valor predeterminado en vez de eliminar la línea.

La propiedad CSS `border` no sigue la forma: Qt la dibuja en el rectángulo de la barra antes de recortarlo. Por eso `border-bottom` solo aparece donde una isla toca el borde inferior y desaparece si `edgeradius` baja la isla. Desactiva `border` y usa fondos transparentes en los widgets para que las islas parezcan una sola superficie.

```css
.yasb-bar.adaptive {
    border: none;
}
.yasb-bar.adaptive .widget {
    background-color: transparent;
}
```

<a id="bordering-the-shape"></a>

### Dibujar el borde de la forma

`-qproperty-borderwidth` y `-qproperty-bordercolor` dibujan un borde siguiendo las esquinas de las islas, las curvas junto a los espacios y los bordes exteriores. El borde va dentro de la forma y no cambia su silueta.

```css
.yasb-bar.adaptive {
    border: none;
    -qproperty-borderwidth: 1;
    -qproperty-bordercolor: #ffffff;
}
```

El borde sigue el lado de la barra donde están los espacios y termina ahí; no recorre los bordes de la pantalla. Debes configurar ambas propiedades.

<a id="curving-into-the-screen-edges"></a>

### Curvar hacia los bordes de pantalla

`-qproperty-edgeradius` redondea las esquinas donde la barra se une a los bordes de la pantalla.

```css
.yasb-bar.adaptive {
    -qproperty-edgeradius: 14;
}
```

La ventana de la barra crece esos píxeles para dejar espacio a la curva. Los widgets no se mueven y Windows sigue reservando `dimensions.height` más `padding`.

> **Nota:**
> La barra debe llegar hasta los bordes de la pantalla; la opción se ignora si
> `dimensions.width` no ocupa todo el ancho. También se dibuja fuera de la barra, por lo que
> las pequeñas zonas de las esquinas interceptan los clics que se harían en el escritorio.

## Estilo general de widgets

El selector `.widget` afecta a todos los widgets. Para aplicar cambios concretos, usa selectores más específicos como `.*-widget`.
Por ejemplo, para modificar el widget del reloj:
```css
.clock-widget {
	border-top-left-radius: 18px;
	border-bottom-left-radius: 18px;
}
```

## Estilo predeterminado de los elementos

```css
* { font-size: 13px;color: #cdd6f4; }
```

El ejemplo establece el tamaño y el color predeterminados de todos los elementos, salvo que se sobrescriban después.


## Estilos de iconos

Puedes aplicar estilos a los iconos con este selector:
- `.icon`

La clase `.icon` afecta a los iconos dentro de etiquetas `span` en la configuración.
`label: "<span>\uf4bc</span> {virtual_mem_free}"`
También puedes indicar otra clase para el icono en la configuración:

```yaml
label: "<span class=\"icon-1\">\uf4bc</span> {virtual_mem_free}"
```

> **Nota:**
> Para evitar que los iconos se recorten por los lados, se recomienda usar la versión proporcional de Nerd Font, por ejemplo `JetBrainsMono Nerd Font Propo`.


## Estilos de texto

Puedes aplicar estilos al texto con este selector:
- `.label`

## Estilos del contenedor de widgets

Cada icono y texto está dentro de un contenedor. Puedes aplicarle estilos con este selector:
- `.widget-container`

Ejemplo para seleccionar el contenedor de un widget:

```css
.clock-widget .widget-container {
    background-color: #1e1e1e;
    border-radius: 10px;
}
.media-widget .widget-container {
    background-color: #1e1e1e;
    border-radius: 10px;
}
```

> **Nota:**
> YASB está escrito en Python y usa Qt junto con un motor CSS propio; algunos estilos pueden diferir de CSS3 estándar.

## Animaciones
Puedes animar widgets con la propiedad [transition](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition). Usa la sintaxis de CSS, pero se procesa con un [motor de animación](https://github.com/Video-Nomad/qt-css-engine) para PyQt6/PySide6.

Ejemplo de transición de color al pasar el puntero:
```css
.glazewm-workspaces .ws-btn {
    /* other properties... */
    background: transparent;
    transition: background 200ms ease-in-out;
}

.glazewm-workspaces .ws-btn:hover {
    /* This will be animated on mouse hover */
    background: gray;
}
```
Ejemplo de transición del tamaño y el fondo cuando cambia la clase, usando `all` y `padding`:
```css
.glazewm-workspaces .ws-btn {
    /* other properties... */
    padding: 1px 4px;
    transition: all 200ms ease-out;
}

.glazewm-workspaces .ws-btn.focused_populated,
.glazewm-workspaces .ws-btn.focused_empty {
     /* These two properties be animated on workspace change */
    padding: 1px 50px;
    background: gray;
}
```
También puedes animar `width` y `height`, o `min/max-width` y `min/max-height` si el widget lo necesita, por ejemplo cuando contiene otros widgets como GlazeWM con iconos:
```css
.glazewm-workspaces .ws-btn {
    /* other properties */
    transition: all 200ms ease-out;
}

.glazewm-workspaces .ws-btn.focused_populated,
.glazewm-workspaces .ws-btn.focused_empty {
    /* Size will be animated from the default to the min/max values*/
    min-width: 50px;
    max-width: 50px;
}
```
Transición global de opacidad para crear un leve efecto de desvanecimiento al pulsar los contenedores:
```css
.widget-container {
    opacity: 1.0;
    transition: opacity 80ms;
}

.widget-container:clicked,
.widget-container:pressed {
    opacity: 0.5;
}
```
Puedes añadir un `delay` como segundo valor temporal: `transition: all 200ms 50ms ease-out`. Un retardo negativo inicia la animación inmediatamente, como si ya hubiera transcurrido ese tiempo.

También puedes usar funciones de aceleración como `ease-in-out` o `cubic-bezier(0.5, 0.2, 0.3, 0.9)`. Consulta esta [visualización de cubic-bezier](https://cubic-bezier.com).

[Steps](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/steps) también es compatible.

## Pseudoclases compatibles con animaciones
- `:hover`
- `:focus`
- `:active` (indica el foco de la ventana; no equivale a `:active` de CSS estándar)
- `:pressed` (equivale a `:active` de CSS estándar)
- `:checked`
- `:clicked` (caso especial: reproduce la animación completa al hacer clic)

## Otras propiedades CSS compatibles
- `opacity`
- `box-shadow`
- `text-shadow`
- `cursor` (no se puede animar)

## Limitaciones de las animaciones
No se pueden animar subcontroles como `::item` o `::chunk`; en ellos solo se admite el estilo Qt CSS habitual.

## Funciones de color compatibles (no animables)
- `linear-gradient()`
- `radial-gradient()`
- `conic-gradient()`

## Seguir el tema de Windows
YASB puede seguir el tema de Windows. Si el modo oscuro está activo, añade la clase `.dark` al elemento raíz. Usa CSS como este para definir estilos claros y oscuros:

```css
.yasb-bar {
    /* background color for light style */
    background-color: #f3f3f3;
}
.dark.yasb-bar {
    /* background color for dark style */
    background-color: #1e1e1e;
}
.yasb-bar .label {
    /* text color for light style */
    color: #000000;
}
.dark.yasb-bar .label {
    /* text color for dark style */
    color: #ffffff;
}
.icon {
    color: #cdd6f4;
}

```

<a id="context-menu-styling"></a>

## Estilos del menú contextual
Puedes personalizar los menús contextuales de YASB con la clase `.context-menu`.
> **Nota:**
> Para definir un estilo distinto en cada widget, consulta la documentación de ese widget.
> Añade la clase `dark` al menú si quieres aplicarle un estilo distinto en el modo oscuro.

Ejemplo de estilo para menús contextuales:
```css
/* Global context menu style */
.context-menu,
.context-menu .menu-checkbox {
    background-color: #202020;
    border: none;
    padding: 4px 0px;
    font-family: 'Segoe UI';
    font-size: 12px;
    color: #FFFFFF;
}
/* Dark style (optional) */
.dark.context-menu,
.dark.context-menu .menu-checkbox {
    background-color: #202020;
    color: #FFFFFF;
}
.context-menu::right-arrow {
    width: 8px;
    height: 8px;
    padding-right: 24px;
}
.context-menu::item,
.context-menu .menu-checkbox {
    background-color: transparent;
    padding: 6px 12px;
    margin: 2px 6px;
    border-radius: 6px;
    min-width: 100px;
}
.context-menu::item:selected,
.context-menu .menu-checkbox:hover {
    background-color: #3a3a3a;
    color: #FFFFFF;
}
.context-menu::separator {
    height: 1px;
    background-color: #404040;
    margin: 4px 8px;
}
.context-menu::item:disabled {
    color: #666666;
    background-color: transparent;
}
.context-menu .menu-checkbox .checkbox {
    border: none;
    padding: 8px 16px;
    font-size: 12px;
    margin: 0;
    color: #FFFFFF;
    font-family: 'Segoe UI'
}
.context-menu .submenu::item:disabled {
    margin: 0;
    padding-left: 16px;
}
.context-menu .menu-checkbox .checkbox:unchecked {
    color: #999
}
.context-menu .menu-checkbox .checkbox::indicator {
    width: 12px;
    height: 12px;
    margin-left: 0px;
    margin-right: 8px;
}
.context-menu .menu-checkbox .checkbox::indicator:unchecked {
    background: #444444;
    border-radius: 2px;
}
.context-menu .menu-checkbox .checkbox::indicator:checked {
    background: #007acc;
    border-radius: 2px;
}
.context-menu .menu-checkbox .checkbox:focus {
    outline: none;
}
.context-menu::item:checked {
    background-color: #0078d7;
    color: white;
}
```

> **Nota:**
> Consulta la [documentación de Qt](https://doc.qt.io/qt-6/stylesheet-examples.html#customizing-qmenu) para más información sobre los menús contextuales.

<a id="tooltip-styling"></a>

## Estilos de información emergente
Personaliza la apariencia de los mensajes emergentes de YASB con la clase `.tooltip`.

Ejemplo de estilo para mensajes emergentes:
```css
.tooltip {
    background-color: #18191a;
    border: 1px solid #36383a;
    border-radius: 4px;
    color: #a6adc8;
    padding: 6px 12px;
    font-size: 13px;
    font-family: 'Segoe UI';
    font-weight: 600;
    margin-top: 4px;
}
/* Dark style (optional) */
.dark.tooltip {
    background-color: #18191a;
    border: 1px solid #36383a;
    color: #a6adc8;
}
```

## Colores del sistema
YASB puede obtener los colores de énfasis de Windows y exponerlos como variables CSS. Para activarlo, establece `system_colors: true` en `config.yaml`.

YASB generará `yasb_colors.css` en la carpeta de configuración. Impórtalo al principio de `styles.css` para usar las variables:

```css
@import "yasb_colors.css";

.yasb-bar {
    /* Solid color */
    background-color: var(--yasb-background);
}

.clock-widget {
    /* Mix color with 50% opacity using the -rgb variable variant */
    border-color: rgba(var(--yasb-accent-rgb), 0.5);
    color: var(--yasb-accent-light2);
}
```

Variables disponibles. Cada una tiene una variante `var(--nombre)` y otra `var(--nombre-rgb)`:
- `--yasb-accent`
- `--yasb-accent-dark1`
- `--yasb-accent-dark2`
- `--yasb-accent-dark3`
- `--yasb-accent-light1`
- `--yasb-accent-light2`
- `--yasb-accent-light3`
- `--yasb-background`
- `--yasb-foreground`

## Iconos
[Character Map UWP](https://github.com/character-map-uwp/Character-Map-UWP) permite elegir una fuente, seleccionar iconos y copiar su valor UTF-16. También puedes buscar iconos en la sección correspondiente del sitio de Nerd Fonts.

![Character Map UWP](assets/361286571-e6e1654b-34c7-484f-961c-ace25cb50286.png)
