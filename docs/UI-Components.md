<a id="inputdialog"></a>
<a id="textbox"></a>
<a id="link"></a>
<a id="dropdown"></a>
<a id="contentdialog"></a>
<a id="button"></a>
<a id="dropdownbutton"></a>
<a id="slider"></a>
<a id="card"></a>
<a id="infobar"></a>
<a id="toggleswitch"></a>
<a id="textblock"></a>
<a id="stepindicator"></a>
# Componentes de interfaz

YASB incluye un sistema de componentes de interfaz basado en los [tokens de diseño de WinUI 3](https://github.com/microsoft/microsoft-ui-xaml). Los componentes gestionan automáticamente los temas, las animaciones y la accesibilidad. Úsalos en widgets que necesiten diálogos, botones, interruptores u otros elementos interactivos.

Los componentes están en `src/nucleo/interfaz/componentes/` y comparten el sistema de temas basado en tokens de `src/nucleo/interfaz/tokens.py`.

## Componentes

| Componente | Importar | Descripción |
|-----------|--------|-------------|
| [Botón](#button) | `nucleo.interfaz.componentes.boton` | Botones con variantes `default`, `accent` y `subtle`. |
| [Botón desplegable](#dropdownbutton) | `nucleo.interfaz.componentes.boton_desplegable` | Abre un menú de acciones. |
| [Enlace](#link) | `nucleo.interfaz.componentes.enlace` | Botón con apariencia de hipervínculo. |
| [Bloque de texto](#textblock) | `nucleo.interfaz.componentes.bloque_texto` | Etiqueta con variantes tipográficas predefinidas. |
| [Cuadro de texto](#textbox) | `nucleo.interfaz.componentes.cuadro_texto` | Campo de texto de una línea con icono opcional. |
| [Interruptor](#toggleswitch) | `nucleo.interfaz.componentes.interruptor` | Interruptor de encendido y apagado, con etiqueta o sin ella. |
| [Deslizador](#slider) | `nucleo.interfaz.componentes.deslizador` | Deslizador horizontal con etiqueta de valor. |
| [Lista desplegable](#dropdown) | `nucleo.interfaz.componentes.lista_desplegable` | Selector con una lista emergente. |
| [Tarjeta](#card) | `nucleo.interfaz.componentes.tarjeta` | Contenedor con estados de selección y al pasar el puntero. |
| [Barra de información](#infobar) | `nucleo.interfaz.componentes.barra_informacion` | Aviso en línea con un icono según su gravedad. |
| [Diálogo de contenido](#contentdialog) | `nucleo.interfaz.componentes.dialogo_contenido` | Diálogo modal con hasta tres botones. |
| [Diálogo de entrada](#inputdialog) | `nucleo.interfaz.componentes.dialogo_entrada` | Diálogo modal con un campo de texto. |
| [Indicador de pasos](#stepindicator) | `nucleo.interfaz.componentes.indicador` | Indicador de pasos con forma de guiones. |
| [Cargador](#loader) | `nucleo.interfaz.componentes.cargador` | Indicadores de carga `CargadorCircular` y `LineaCarga`. |

Todos los constructores aceptan un argumento opcional `parent`. Las firmas siguientes muestran los argumentos en orden y sus valores predeterminados.

### Boton

```python
Boton(
    text="",
    variant="default",
    padding=None,
    font_family=None,
    font_size=None,
    font_weight=None,
    parent=None,
)
```

- `variant`: `"default"`, `"accent"` or `"subtle"`.
- `padding`: `"l,t,r,b"`, `"h,v"` or `"all"`. Default `"11,5,11,6"`.
- `font_family`: comma-separated family names.
- `font_size`: pixel size. Default `14`.
- `font_weight`: `"thin"`, `"light"`, `"normal"`, `"medium"`, `"demibold"` or `"bold"`.
- Methods: `set_variant(variant)`, plus the usual `setIcon()` and `setIconSize()`.

```python
save_btn = Boton("Save", variant="accent", parent=self)
save_btn.clicked.connect(self._on_save)
```

### BotonDesplegable

Un `Boton` que abre un menú de acciones.

```python
BotonDesplegable(
    text="",
    icon_svg=None,
    items=None,
    variant="default",
    chevron=True,
    parent=None,
)
```

- `icon_svg`: SVG markup drawn in the button's text color.
- `items`: a list of `(key, label)` or `(key, label, icon_svg)` tuples. Use `None` for a separator.
- `chevron`: draw the down arrow that marks the button as a menu.
- Signal: `triggered(str)` with the `key` of the chosen item.

```python
menu = BotonDesplegable(
    "Actions",
    items=[("copy", "Copy"), ("paste", "Paste"), None, ("clear", "Clear")],
    parent=self,
)
menu.triggered.connect(lambda key: print(key))
```

### Enlace

```python
Enlace(
    text="",
    padding=None,
    font_family=None,
    font_size=None,
    font_weight=None,
    parent=None,
)
```

- `padding`: same format as `Boton`. Default `"8,4,8,4"`.
- `font_size` defaults to `14` and `font_weight` to `"normal"`.
- It is a `QPushButton`, so connect to `clicked`.

### BloqueTexto

```python
BloqueTexto(text="", variant="body", parent=None)
```

| Variante | Tamaño | Peso |
|---------|------|--------|
| `"title-large"` | 40px | DemiBold |
| `"title"` | 28px | DemiBold |
| `"subtitle"` | 20px | DemiBold |
| `"body"` | 14px | Normal |
| `"body-strong"` | 14px | DemiBold |
| `"body-secondary"` | 14px | Normal, secondary color |
| `"caption"` | 12px | DemiBold, secondary color |
| `"caption-strong"` | 12px | DemiBold |

Methods: `set_color_override(color)` and `reset_color()`.

### CuadroTexto

```python
CuadroTexto(
    text="",
    placeholder="",
    icon_svg=None,
    icon_position="left",
    height=32,
    parent=None,
)
```

- `icon_position`: `"left"` or `"right"`.
- It is a `QLineEdit`, so `text()`, `textChanged` and the other `QLineEdit` API work as usual.

### Interruptor

```python
Interruptor(checked=False, label=None, parent=None)
InterruptorConEtiqueta(
    text="",
    checked=False,
    on_text=None,
    off_text=None,
    parent=None,
)
```

- `Interruptor` is a `QAbstractButton`: use `isChecked()` and the `toggled(bool)` signal.
- `InterruptorConEtiqueta` shows a text next to the switch. `on_text` and `off_text` replace `text` depending on the state. It has `isChecked()`, `setChecked(value)` and the `toggled` signal.

```python
toggle = InterruptorConEtiqueta(
    text="Dark Mode",
    on_text="Enabled",
    off_text="Disabled",
    checked=True,
    parent=self,
)
toggle.toggled.connect(lambda on: print(on))
```

### Deslizador

```python
Deslizador(minimum=0, maximum=100, value=50, suffix="%", step=1, parent=None)
```

- Signals: `valueChanged(int)`, and `labelClicked()` when the value label is clicked.
- Methods: `value()` and `set_value(v)`.

### ListaDesplegable

```python
ListaDesplegable(items=None, parent=None, *, align_selected=True)
```

- `items`: lista de tuplas `(key, label)`.
- `align_selected`: alinea el menú emergente para que el elemento seleccionado quede sobre el botón.
- Señal: `currentChanged(str)`, que devuelve la `key` de la nueva selección.
- Métodos: `set_current(key)` y `current()`.

```python
dd = ListaDesplegable(items=[("en", "English"), ("de", "German")], parent=self)
dd.set_current("en")
dd.currentChanged.connect(lambda key: print(key))
```

### Tarjeta

```python
Tarjeta(parent=None, hover=True)
```

- `hover`: light up under the cursor. Leave it on for a card the user can click, turn it off for a plain container.
- Methods: `set_selected(selected)` and `is_selected()`.

### BarraInformacion

```python
BarraInformacion(
    title="",
    message="",
    severity=GravedadBarraInformacion.INFORMATIONAL,
    parent=None,
)
```

- `severity`: `GravedadBarraInformacion.INFORMATIONAL`, `SUCCESS`, `WARNING` or `ERROR`. Import `GravedadBarraInformacion` from `nucleo.interfaz.componentes.barra_informacion`.
- Methods: `set_severity(severity)`, `set_title(title)` and `set_message(message)`.

### DialogoContenido

Modal dialog that centers on its parent behind a smoke layer.

```python
DialogoContenido(
    parent,
    title="",
    content="",
    primary_button_text="",
    secondary_button_text="",
    close_button_text="",
    default_button=BotonDialogoContenido.NONE,
)
```

- A button with empty text is hidden.
- `default_button`: `BotonDialogoContenido.NONE`, `PRIMARY`, `SECONDARY` or `CLOSE`.
- Señales: `primary_button_click`, `secondary_button_click`, `close_button_click`, `opened` y `closed(ContentDialogResult)`. El resultado es `ContentDialogResult.NONE`, `PRIMARY` o `SECONDARY`.
- Métodos: `show_dialog()`, `hide_dialog()`, `set_title(text)`, `set_content(text)`, `set_content_widget(widget)`, `result()` y `primary_button()`, `secondary_button()`, `close_button()` para acceder a los botones.

```python
dlg = DialogoContenido(
    parent=self,
    title="Delete Item?",
    content="This action cannot be undone.",
    primary_button_text="Delete",
    close_button_text="Cancel",
    default_button=BotonDialogoContenido.PRIMARY,
)
dlg.primary_button_click.connect(self._delete_item)
dlg.show_dialog()
```

### DialogoEntrada

Modal dialog with a text field. It centers on its parent window behind a smoke layer and uses the same open and close animation as `DialogoContenido`. A parent is required.

```python
DialogoEntrada(
    title="",
    content="",
    text="",
    placeholder="",
    primary_button_text="OK",
    close_button_text="Cancel",
    parent=None,
)
```

- Signals: `accepted(str)` with the entered text, and `rejected()`.
- Methods: `show_dialog()`, `hide_dialog()`, `text()` and `input_widget()`.

```python
dlg = DialogoEntrada(
    parent=self,
    title="Rename",
    content="Enter a new name.",
    text="Desktop 1",
    primary_button_text="Rename",
)
dlg.accepted.connect(lambda name: print(name))
dlg.show_dialog()
```

### IndicadorPaso

```python
IndicadorPaso(count=1, parent=None)
```

Method: `set_current(index)`.

### Loader

```python
CargadorCircular(size=24, color="#FFFFFF", pen_width=None, parent=None)
LineaCarga(parent=None, color=None)
```

- `CargadorCircular` is a circular indeterminate spinner. Method: `set_color(color)`.
- `LineaCarga` is a sliding line at the bottom edge of a widget:
  - `attach_to_widget(widget)` and `detach_from_widget()`.
  - `start()` and `stop()`.
  - `set_color(color)`.
  - `configure(class_name=None, duration_ms=None, easing=None, segment_ratio=None, height=None, color=None)`.

```python
loader = LineaCarga(parent=self)
loader.attach_to_widget(target_widget)
loader.start()
# ...
loader.stop()
```

## Tokens de diseño

El sistema ofrece 89 tokens de color para cada tema (`dark` y `light`). Sus valores proceden de `Common_themeresources_any.xaml` de WinUI 3.

```python
from nucleo.interfaz.tema import obtener_tokens, clave_tema, es_modo_oscuro, FAMILIAS_FUENTE

tokens = obtener_tokens()          # Returns dict for current OS theme
tokens["text_primary"]         # "#ffffff" (dark) or "#e3000000" (light)
tokens["accent_fill_default"]  # "#4cc2ff" (dark) or "#0078d4" (light)
```

| Categoría | Common Tokens | Uso |
|----------|---------------|-------|
| **Text Fill** | `text_primary`, `text_secondary`, `text_tertiary`, `text_disabled` | Label and body text |
| **Accent Fill** | `accent_fill_default`, `accent_fill_secondary`, `accent_fill_tertiary` | Primary actions, highlights |
| **Control Fill** | `control_fill_default`, `control_fill_secondary`, `control_fill_input_active` | Input backgrounds, buttons |
| **Control Stroke** | `control_stroke_default`, `control_stroke_secondary`, `divider_stroke_default` | Borders, dividers |
| **Tarjeta** | `card_bg_default`, `card_stroke_default` | Tarjeta backgrounds and borders |
| **Subtle Fill** | `subtle_fill_secondary`, `subtle_fill_tertiary` | Hover/pressed for subtle buttons |
| **Solid Background** | `solid_bg_base`, `solid_bg_secondary`, `solid_bg_tertiary` | Window and panel backgrounds |
| **System** | `system_success`, `system_caution`, `system_critical` | Status indicators |
| **Layer** | `layer_default`, `layer_alt` | Section backgrounds |

## Adaptación al tema

Todos los componentes responden automáticamente a los cambios del tema del sistema. Para adaptar tu widget:

```python
from nucleo.interfaz.tema import obtener_tokens, clave_tema

class MyWidget(QWidget):
    def __init__(self):
        super().__init__()
        self._clave_tema = clave_tema()
        self._apply_styles()
        QApplication.instance().paletteChanged.connect(self._on_theme_changed)

    def _on_theme_changed(self):
        key = clave_tema()
        if key == self._clave_tema:
            return
        self._clave_tema = key
        self._apply_styles()

    def _apply_styles(self):
        tokens = obtener_tokens()
        self.setStyleSheet(f"color: {tokens['text_primary']};")
```

## Recomendaciones para contribuir

- **Usa siempre los tokens:** evita fijar los colores en el código y consulta los valores del tema actual con `obtener_tokens()`.
- **Responde a los cambios de tema:** conecta `QApplication.instance().paletteChanged` y vuelve a aplicar los estilos cuando cambie el tema del sistema.
- **Usa `FAMILIAS_FUENTE`:** impórtalo desde `nucleo.interfaz.tema` en vez de fijar `"Segoe UI"`.
- **Reutiliza los componentes:** comprueba si ya existe uno antes de crear otro; el sistema está diseñado para reutilizarlos.
