# Opciones del widget: Idioma

Muestra y permite cambiar el idioma de entrada.

| Opción | Tipo | Predeterminado | Descripción |
|------------------|----------|--------------------------------|-----------------------------------------------------------------------------|
| `label`          | string   | `"{lang[language_code]}-{lang[country_code]}"`              | Formato de texto de la etiqueta. |
| `label_alt`      | string   | `"{lang[full_name]}"`               | Plantilla alternativa de la etiqueta. Puedes usarla para mostrar el nombre completo del idioma. |
| `update_interval`| integer  | `5`                            | Intervalo en segundos para actualizar la información del idioma (de 1 a 3600). |
| `class_name`      | string   | `""`                           | Clase CSS adicional del widget.                                    |
| `callbacks`      | dict     | [Ver más abajo](#callbacks) | Diccionario de funciones asociadas a las distintas acciones del ratón. |
| `language_menu` | dict     | [Ver más abajo](#language-menu-configuration) | Opciones del menú de idioma. |
| `keybindings`   | list     | `[]`                           | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |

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

- `toggle_label`: A function to toggle el label between el main y alternative formats.
- `toggle_menu`: A function to toggle el visibility of el language selection menu.
- `do_nothing`: A placeholder function that does nothing when el mouse button es clicked.
- `update_label`: A function to refresh el label now.

<a id="language-menu-configuration"></a>
## Configuración del menú de idioma
The `language_menu` option allows you to configure el popup menu para language selection. It accepts el following keys:

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|----------|--------------|-----------------------------------------------------------------------------|
| `blur`              | boolean  | `true`       | Enables a blur effect in el menu popup.                                    |
| `round_corners`     | boolean  | `true`       | If `true`, el menu has rounded corners.                                    |
| `round_corners_type`| string   | `"normal"`   | Determines el corner style; allowed values son `normal` y `small`.       |
| `border_color`      | string   | `"system"`   | Sets el border color para el menu. Can be `"system"`, `None` o HEX color. |
| `alignment`         | string   | `"right"`    | Horizontal alignment of el menu relative to el widget (`left`, `right`, `center`). |
| `direction`         | string   | `"down"`     | Direction in which el menu opens (`down` o `up`).                         |
| `offset_top`        | integer  | `6`          | Vertical offset para fine positioning of el menu.                           |
| `offset_left`       | integer  | `0`          | Horizontal offset para fine positioning of el menu.                         |
| `layout_icon`       | string   | `"\uf11c"`   | Icon displayed next to layout names in el menu.                            |
| `show_layout_icon`  | boolean  | `true`       | Si se debe mostrar el layout icon next to each language entry.                |

<a id="example-configuration"></a>
## Ejemplo de configuración
```yaml
language:
  type: "yasb.language.LanguageWidget"
  options:
    label: "{lang[language_code]}-{lang[country_code]}"
    label_alt: "{lang[full_name]}"
    update_interval: 5
    callbacks:
      on_left: "toggle_menu"
      on_middle: "do_nothing"
      on_right: "toggle_label"
    language_menu:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
      alignment: "right"
      direction: "down"
      offset_top: 6
      offset_left: 0
      show_layout_icon: true
      layout_icon: "\uf11c"
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** Formato de texto de la etiqueta. Puedes usar los marcadores `{lang[language_code]}`, `{lang[country_code]}`, `{lang[full_name]}`, `{lang[native_country_name]}`, `{lang[native_lang_name]}`, `{lang[layout_name]}`, `{lang[full_layout_name]}`, `{lang[layout_country_name]}` y `{lang[iso_language_code]}`.
- **label_alt:** Plantilla alternativa de la etiqueta. Puedes usarla para mostrar el nombre completo del idioma.
- **update_interval:** Intervalo en segundos para actualizar la información del idioma (de 1 a 3600).
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **language_menu:** Diccionario con las opciones del menú para seleccionar el idioma, como `blur`, `round_corners`, `round_corners_type`, `border_color`, `alignment`, `direction`, `offset_top`, `offset_left`, `layout_icon` y `show_layout_icon`.

## Ejemplo de estilos
```css
.language-widget {}
.language-widget.your_class {} /* If you are using class_name option */
.language-widget .widget-container {}
.language-widget .widget-container.caps-lock-on {} /* If Caps Lock is on */
.language-widget .label {}
.language-widget .label.alt {}
.language-widget .icon {}
.language-widget .widget-container.caps-lock-on .label {} /* If Caps Lock is on */
.language-widget .widget-container.caps-lock-on .icon {} /* If Caps Lock is on */

/* Language Menu */
.language-menu {}
.language-menu .header {}
.language-menu .footer {}
.language-menu .language-item {}
.language-menu .language-item.active {}
.language-menu .language-item .code {}
.language-menu .language-item .icon {}
.language-menu .language-item .name {}
.language-menu .language-item .layout {}

```

<a id="ejemplo-de-estilos-for-menu"></a>
## Ejemplo de estilos para el menú
```css
.language-menu {
    background-color: rgba(17, 17, 27, 0.4);
    min-width: 300px;
}
.language-menu .header {
    font-family: 'Segoe UI';
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 2px;
    padding: 12px;
    background-color: rgba(17, 17, 27, 0.6);
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.language-menu .footer {
    font-family: 'Segoe UI';
    font-size: 12px;
    font-weight: 600;
    padding: 12px;
    margin-top: 2px;
    color: #9399b2;
    background-color: rgba(17, 17, 27, 0.6);
    border-top: 1px solid rgba(255, 255, 255, 0.1);
}
.language-menu .footer:hover {
    background-color: rgba(36, 36, 51, 0.6);
    color: #fff;
}
.language-menu .language-item {
    padding: 6px 12px;
    margin: 2px 4px;
}
.language-menu .language-item.active {
    background-color:rgba(255, 255, 255, 0.1);
    border-radius: 4px;
}
.language-menu .language-item:hover {
    background-color: rgba(255, 255, 255, 0.05);
}
.language-menu .language-item.active:hover {
    background-color:rgba(255, 255, 255, 0.1);
    border-radius: 4px;
}
.language-menu .language-item .code {
    font-weight: 900;
    font-size: 14px;
    min-width: 40px;
    text-transform: uppercase;
}
.language-menu .language-item .icon {
    font-size: 16px;
    margin-right: 8px;
    color: #fff;
}
.language-menu .language-item .name {
    font-weight: 600;
    font-family: 'Segoe UI';
    font-size: 14px;
}
.language-menu .language-item .layout {
    font-weight: 600;
    font-family: 'Segoe UI';
    font-size: 12px;
}
```

## Vista previa del widget
![Language YASB Widget](../assets/6b646834-fc98abfe-b297-ce61-4bce3683223c.png)
