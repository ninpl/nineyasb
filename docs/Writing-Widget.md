# Cómo crear un widget

## 1. Crea una clase que herede de la clase base de widgets

```py
class MyWidget(BaseWidget):
    validation_schema = MyWidgetConfig
    def __init__(self, config: MyWidgetConfig):
        super().__init__(class_name="my-widget")
        # Your initialization code here
```

## 2. Define las opciones, las acciones de retorno y la disposición

-   El constructor solo acepta un parámetro: `config`.
-   `config` es un `BaseModel` de Pydantic definido en `src/nucleo/validacion/widgets/`.
-   Gestiona las animaciones, el relleno del contenedor y las teclas especiales.

## 3. Prepara el contenedor y la disposición del widget

Usa el método `_init_container()` heredado de `BaseWidget` para crear el contenedor estándar:

```py
self._init_container()
```

Este método crea `self._widget_container_layout` (`QHBoxLayout`) y `self._widget_container` (`QFrame` con la clase `"widget-container"`), lo añade a `self.widget_layout` e inicializa `self._widgets` y `self._widgets_alt` como listas vacías.

## 4. Usa **self.build_widget_label(label, label_alt)** para crear etiquetas dinámicas

-   Este método (heredado de `BaseWidget`) permite crear etiquetas dinámicas con iconos y texto.

```py
self.build_widget_label(self.config.label, self.config.label_alt)
```
or without alt label:
```py
self.build_widget_label(self.config.label, None)
```

-   Firma completa:

```py
self.build_widget_label(
    content,
    content_alt=None,
    label_placeholder=None,
    hide_icons=False,
)
```

-   `content`: texto de la etiqueta principal. Puede contener elementos `<span>`, normalmente para iconos.
-   `content_alt`: texto alternativo opcional, oculto hasta que se active.
-   `label_placeholder`: texto que se muestra mientras no haya datos reales.
-   `hide_icons`: oculta las etiquetas de icono.

La cadena se convierte en etiquetas de esta manera:

1. Divide la cadena por los elementos `<span>...</span>`.
2. Cada `span` se convierte en un `QLabel` con su contenido. La clase CSS procede del atributo `class` y, si falta, es `icon`.
3. El resto del texto se convierte en un `QLabel` con la clase `label` (`label alt` para `content_alt`).
4. Las etiquetas se centran y se añaden a la disposición del contenedor. Los cursores y demás aspectos visuales se definen en CSS.
5. Las etiquetas de `content` se guardan en `self._widgets` y se muestran. Las de `content_alt` se guardan en `self._widgets_alt` y quedan ocultas.

## 5. Crea el esquema de validación de las opciones del widget

-   Los archivos de validación están en `src/nucleo/validacion/widgets/`.
-   `validation_schema` debe ser un modelo Pydantic derivado de `CustomBaseModel`, definido en `src/nucleo/validacion/widgets/base_model.py`.
-   Todos los campos del modelo deben tener tipos estrictos; de lo contrario, Pydantic rechazará la validación.
-   El nombre del modelo principal debe seguir el formato `<NombreWidget>Config`, por ejemplo `CpuConfig` o `BrightnessConfig`.
-   Los modelos secundarios (también derivados de `CustomBaseModel`) deben seguir el formato `<NombreWidget><NombreCampo>Config`, por ejemplo `BrightnessProgressBarConfig` o `NotesMenuConfig`.
-   Los nombres de las clases de modelo deben ser únicos en todo el proyecto. Las obsolescencias de `src/nucleo/validacion/deprecation.py` se asocian al nombre de clase; si dos widgets usan `MenuConfig`, podrían aplicarse silenciosamente campos obsoletos equivocados. Los nombres únicos también mantienen legible el `schema.json` generado.
-   `base_model.py` contiene modelos compartidos como `KeybindingConfig` y `CallbacksConfig`.
-   Si necesitas valores predeterminados propios para un modelo compartido, define un modelo secundario que herede de ese modelo.
-   Pydantic admite valores mutables predeterminados (por ejemplo, `keybindings: list[KeybindingConfig] = []`). No hace falta `default_factory` salvo que el caso lo requiera.

```py
from nucleo.validacion.widgets.yasb.my_widget import MyWidgetConfig

class MyWidget(BaseWidget):
    validation_schema = MyWidgetConfig
```

```py
# Secondary model inheriting from CustomBaseModel
class BrightnessProgressBarConfig(CustomBaseModel):
    enabled: bool = False
    size: int = Field(default=18, ge=8, le=64)
    thickness: int = Field(default=3, ge=1, le=10)
    color: str | list[str] = "#00C800"
    background_color: str = "#3C3C3C"
    position: str = "left"
    animation: bool = True

# Secondary model inheriting from shared CallbacksConfig
class BrightnessCallbacksConfig(CallbacksConfig):
    on_left: str = "toggle_label"

# Main model inheriting from CustomBaseModel
class BrightnessConfig(CustomBaseModel):
    label: str = "{icon}"
    label_alt: str = "Brightness {percent}%"
    progress_bar: BrightnessProgressBarConfig = BrightnessProgressBarConfig()
    callbacks: BrightnessCallbacksConfig = BrightnessCallbacksConfig()
    keybindings: list[KeybindingConfig] = [] # <-- Mutable defaults are accepted in Pydantic models
    # other fields...
```

Consulta la [documentación de Pydantic](https://docs.pydantic.dev/latest/usage/models/) para obtener más información sobre sus modelos.

## 6. Consulta ejemplos reales

-   [`CustomWidget`](https://github.com/ninpl/nineyasb/blob/v2/src/nucleo/widgets/yasb/custom.py)
-   [`ApplicationsWidget`](https://github.com/ninpl/nineyasb/blob/v2/src/nucleo/widgets/yasb/applications.py)
-   [`HomeWidget`](https://github.com/ninpl/nineyasb/blob/v2/src/nucleo/widgets/yasb/home.py)
-   [`CpuWidget`](https://github.com/ninpl/nineyasb/blob/v2/src/nucleo/widgets/yasb/cpu.py)

## 7. Registra las acciones de retorno y los métodos

```py
self.register_callback("toggle_label", self._toggle_label)
```

-   Implementa la lógica dentro de estas acciones de retorno.

## 8. Añade el widget nuevo a la configuración

```yaml
my_widget:
    type: "yasb.my_widget.MyWidget"
    options:
        label: "<span>\ue71a</span>"
```

## 9. Using `PopupWidget` for dropdown menus

`PopupWidget` is in `nucleo.utilidades.utilities`. It creates a frameless popup window with a fade animation. You attach it to a bar widget and it closes when the user clicks outside or switches to another window.

### Constructor options

```py
PopupWidget(
    parent,                         # the bar widget this popup belongs to
    blur=False,                     # enable blur background
    round_corners=False,            # round the window corners
    round_corners_type="normal",    # "normal" or "small"
    border_color="None",            # border colour string, "None", or "System"
    dark_mode=False,                # dark mode hint for the blur effect
    persistent=False,               # keep widget in memory on close instead of deleting it
    pinnable=False,                 # allow the popup to be pinned open and dragged
)
```

| Opción | Predeterminado | Notes |
|---|---|---|
| `blur` | `False` | Efecto de desenfoque |
| `round_corners` | `False` | Esquinas redondeadas de la ventana |
| `persistent` | `False` | Al cerrar la ventana emergente, el widget se oculta en lugar de destruirse. Útil si su creación es costosa. |
| `pinnable` | `False` | Usa el tipo de ventana `Tool` para evitar que Qt cierre automáticamente el menú. Activa `set_pinned(bool)`. |

### Ejemplo 1: ventana emergente básica

Crea la ventana emergente, añade el contenido, llama a `adjustSize()` y `setPosition()` y, por último, a `show()`.

```py
from PyQt6.QtWidgets import QLabel, QVBoxLayout
from nucleo.utilidades.utilities import PopupWidget

def show_menu(self):
    self._menu = PopupWidget(
        self,
        blur=self.config.menu.blur,
        round_corners=self.config.menu.round_corners,
        round_corners_type=self.config.menu.round_corners_type,
        border_color=self.config.menu.border_color,
    )
    self._menu.setProperty("class", "my-menu")

    layout = QVBoxLayout(self._menu)
    layout.addWidget(QLabel("Hello from popup"))

    self._menu.adjustSize()
    self._menu.setPosition(
        alignment=self.config.menu.alignment,   # "left", "right", or "center"
        direction=self.config.menu.direction,   # "down" or "up"
        offset_left=self.config.menu.offset_left,
        offset_top=self.config.menu.offset_top,
    )
    self._menu.show()
```

La ventana emergente se cierra cuando el usuario hace clic fuera de ella o cambia a otra ventana.

### Ejemplo 2: ventana emergente persistente

Usa `persistent=True` si crear la ventana emergente es lento (por ejemplo, por solicitudes de red o una disposición compleja) y quieres reutilizar el mismo widget en lugar de reconstruirlo cada vez.

```py
def show_menu(self):
    # crear una vez y reutilizar después
    if not hasattr(self, "_menu") or self._menu is None:
        self._menu = PopupWidget(
            self,
            blur=self.config.menu.blur,
            round_corners=self.config.menu.round_corners,
            round_corners_type=self.config.menu.round_corners_type,
            border_color=self.config.menu.border_color,
            persistent=True,
        )
        self._menu.setProperty("class", "my-menu")
        layout = QVBoxLayout(self._menu)
        self._label = QLabel("Loading...")
        layout.addWidget(self._label)

    # refresh content before showing
    self._label.setText("Updated content")
    self._menu.adjustSize()
    self._menu.setPosition(
        alignment=self.config.menu.alignment,
        direction=self.config.menu.direction,
        offset_left=self.config.menu.offset_left,
        offset_top=self.config.menu.offset_top,
    )
    self._menu.show()
```

### Ejemplo 3: ventana emergente fijable

Usa `pinnable=True` si quieres un botón para fijar la ventana emergente y mantenerla abierta. Al fijarla, ignora los clics externos y se puede arrastrar. Al soltarla, vuelve a cerrarse al hacer clic fuera o perder el foco; no parpadea ni se reconstruye.

```py
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout
from nucleo.utilidades.utilities import PopupWidget, refresh_widget_style
from nucleo.utilidades.tooltip import set_tooltip

def show_menu(self):
    self._menu = PopupWidget(
        self,
        blur=self.config.menu.blur,
        round_corners=self.config.menu.round_corners,
        round_corners_type=self.config.menu.round_corners_type,
        border_color=self.config.menu.border_color,
        pinnable=True,
    )
    self._menu.setProperty("class", "my-menu")

    main_layout = QVBoxLayout(self._menu)
    main_layout.setContentsMargins(0, 0, 0, 0)
    main_layout.setSpacing(0)

    # header with title on the left and pin button on the right
    header = QFrame()
    header.setProperty("class", "header")
    header_layout = QHBoxLayout(header)
    header_layout.setContentsMargins(0, 0, 0, 0)
    header_layout.setSpacing(0)

    title = QLabel("My Widget")
    title.setProperty("class", "text")
    header_layout.addWidget(title)
    header_layout.addStretch()

    pin_btn = QPushButton("\ueb8a")   # pin icon
    pin_btn.setCheckable(True)
    pin_btn.setProperty("class", "pin-btn")
    set_tooltip(pin_btn, "Pin this window")

    def on_pin_toggled(checked: bool):
        pin_btn.setText("\ueb8b" if checked else "\ueb8a")
        pin_btn.setProperty("class", "pin-btn pinned" if checked else "pin-btn")
        set_tooltip(
            pin_btn,
            "Unpin this window" if checked else "Pin this window",
        )
        refresh_widget_style(pin_btn)
        self._menu.set_pinned(checked)

    pin_btn.toggled.connect(on_pin_toggled)
    header_layout.addWidget(pin_btn)
    main_layout.addWidget(header)

    main_layout.addWidget(QLabel("Popup content here"))

    self._menu.adjustSize()
    self._menu.setPosition(
        alignment=self.config.menu.alignment,
        direction=self.config.menu.direction,
        offset_left=self.config.menu.offset_left,
        offset_top=self.config.menu.offset_top,
    )
    self._menu.show()
```

When `pinnable=True`:

| Estado | Clic fuera | Pierde el foco | Arrastrar |
|---|---|---|---|
| `set_pinned(False)` | closes | closes | no |
| `set_pinned(True)` | stays open | stays open | yes |

`set_pinned()` does nothing when `pinnable=False`, so it is safe to call it from a generic callback without checking first.

## 10. Showing app, window and file icons

Use `IconService` for every app, window, process or file icon. It loads icons on its own thread, keeps them in memory and picks the right picture for the size, so a widget never calls Windows icon functions itself.

Say where the icon comes from with one of these:

| Origen | Uso |
|---|---|
| `WindowIcon(hwnd)` | Una ventana abierta: el icono que muestra, como en la barra de tareas de Windows. |
| `ProcessIcon(pid)` | Cualquier proceso en ejecución: el icono del programa que ejecuta o de su aplicación de Microsoft Store. Para un proceso de otra cuenta, como un servicio del sistema, devuelve el icono de una de sus ventanas o, si no hay ninguna, el icono predeterminado. |
| `AppIcon(aumid)` | Una aplicación identificada por su App User Model ID, como aparece en `shell:AppsFolder`: aplicaciones de Microsoft Store y aplicaciones de escritorio como `MSEdge`. Si el identificador es desconocido, devuelve el icono predeterminado. |
| `FileIcon(path)` | Un archivo, una carpeta, un acceso directo o un elemento de shell como `shell:::{20D04FE0-3AEA-1069-A2D8-08002B30309D}` (Este equipo). |

Usa la fuente que corresponda a lo que muestra el widget:

-   Para un botón o fila de una ventana abierta, como en la barra de tareas, el selector de ventanas o los widgets de escritorios: `WindowIcon(hwnd)`. Una ventana puede tener su propio icono —por ejemplo, el Explorador muestra el de la carpeta abierta—, así que no uses el icono de su proceso.
-   Para algo que tiene un proceso pero no una ventana, como una aplicación del mezclador de volumen o un programa que escucha en un puerto: `ProcessIcon(pid)`.
-   Para una aplicación identificada por su ID, como una aplicación de Microsoft Store fijada o una aplicación de `shell:AppsFolder`: `AppIcon(aumid)`.
-   Para algo que el usuario abre desde una ruta, como un acceso directo del menú Inicio, una carpeta fijada o un ejecutable: `FileIcon(path)`. Pasa el propio acceso directo, no su destino; puede tener un icono distinto.

```py
from nucleo.utilidades.iconos.service import IconService, WindowIcon

class MyWidget(BaseWidget):
    def __init__(self, config: MyWidgetConfig):
        super().__init__(class_name="my-widget")
        ...
        self._icons = IconService.instance()
        self._icons.iconos_changed.connect(self._update_icon)

    def _update_icon(self):
        pixmap = self._icons.get_icon(WindowIcon(self._hwnd), 16, self.devicePixelRatioF())
        if pixmap is not None:
            self._icon_label.setPixmap(pixmap)
```

-   `get_icon(source, size, dpr, grayscale=False)` devuelve inmediatamente un `QPixmap`: el icono si está en memoria o, mientras se carga, un mapa transparente del mismo tamaño para que el widget conserve sus dimensiones. Cuando el icono está listo se emite `icons_changed` y el widget vuelve a solicitarlo. Usa el mismo método para mostrar el icono y gestionar `icons_changed`, como en el ejemplo anterior.
-   `get_icon` returns `None` only when there is no icon to show: a size of 0, or a source that names nothing, such as `ProcessIcon(0)` or `AppIcon("")`.
-   `size` se expresa en píxeles lógicos, igual que las opciones `icon_size`. `dpr` es la relación de píxeles del dispositivo de la pantalla: `self.devicePixelRatioF()` o `self.screen().devicePixelRatio()`.
-   No mantengas una caché de iconos propia. Volver a solicitarlos tiene un coste bajo y el servicio detecta si otra aplicación reutiliza un identificador de ventana o proceso.
-   `preload(sources, size, dpr)` carga por adelantado los iconos que el widget mostrará más tarde —por ejemplo, los elementos de un menú emergente—, después de cargar los iconos que muestra en ese momento.
-   `grayscale=True` devuelve una versión en escala de grises, por ejemplo, para una aplicación silenciada.
-   Llama a estos métodos desde el hilo de la interfaz.

Para guardar un icono en un archivo, por ejemplo, cuando el usuario añade una aplicación, usa `load_icon(source, size).image` de `nucleo.utilidades.iconos.sources`. Devuelve una imagen PIL y espera a Windows; no lo llames durante el pintado ni desde un temporizador.

## 11. Estilo del código Python

-  Aplica el formato y el análisis estático con Ruff. Consulta [Contribuir](Contributing.md) para ver los comandos.
-  Añade anotaciones de tipos. Pyright se ejecuta en modo estricto.
-  Mantén los métodos concretos y concisos.

## 12. Prueba tu widget

-   Comprueba que se comporta como esperas dentro de la aplicación.
-   Revisa si aparecen errores o problemas en la consola.
-   Comprueba el funcionamiento del widget con distintas configuraciones.
-   Comprueba que el widget responde correctamente y funciona en pantallas de distintos tamaños.
-   Asegúrate de que el widget no provoque fugas de memoria ni problemas de rendimiento.
-   Usa métodos seguros para hilos en las tareas en segundo plano y los procesos de larga duración.
-   Asegúrate de que el widget no bloquee el hilo principal y siga respondiendo a las interacciones.

## 13. Documenta tu widget

-   Escribe documentación clara que explique el propósito del widget, sus opciones y sus estilos.
-   Guarda el archivo de documentación en `docs/` y enlázalo desde la documentación principal y el README.

## 14. Envía una solicitud de cambios

-   Cuando el widget esté terminado y probado, envía una solicitud de cambios al repositorio principal.
-   Asegúrate de que el código cumple las normas y directrices del proyecto.
-   Describe los cambios e incluye la información que pueda ser útil para quienes revisen la propuesta.
-   Atiende los comentarios y cambios que solicite la revisión.
-   Usa mensajes de commit claros y descriptivos.
-   Documenta bien el código y comprueba que sigue las normas del proyecto.
-   Incluye pruebas para el widget cuando corresponda.
-   Si la solicitud de cambios contiene varios commits, combínalos en uno antes de integrar los cambios.
-   El mensaje del commit final debe resumir todos los cambios, no cada paso del desarrollo.
-   Responde a los comentarios y aplica los cambios solicitados cuanto antes.
