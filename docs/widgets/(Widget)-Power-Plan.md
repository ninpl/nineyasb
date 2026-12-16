# Widget: Plan de energía
Muestra y cambia el plan de energía.

## Opciones

| Opción | Tipo | Predeterminado | Descripción |
|---------------------|--------|--------------------------------------------------------------|----------------------------------------------------------------------------------------|
| `label`             | string | `"\uf0e7 {active_plan}"`                       | Plantilla principal. Usa `{active_plan}` para insertar el nombre del plan activo.               |
| `label_alt`         | string | `"\uf0e7 Plan de energía"`                              | Etiqueta alternativa que se muestra al ejecutar `toggle_label`.                 |
| `class_name`       | string | `""`                                                         | Clase CSS adicional del widget.                                              |
| `class_map`         | dict   | `{}`                                                         | Diccionario opcional que asigna nombres localizados o GUID de planes a clases CSS ASCII. |
| `menu`              | dict   | [Ver más abajo](#menu-options) | Opciones del menú emergente.                                                                    |
| `keybindings`       | list   | `[]`                                                         | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                                    |
| `callbacks`         | dict   | [Ver más abajo](#available-callbacks) | Acciones para los botones del ratón: `on_left`, `on_middle` y `on_right`.                                    |

<a id="menu-options"></a>
## Opciones del menú

| Opción | Tipo | Predeterminado | Descripción |
|----------------------|---------|------------|--------------------------------------------------------------|
| `blur`               | bool    | `true`     | Desenfoca el fondo detrás del menú emergente.                            |
| `round_corners`      | bool    | `true`     | Redondea las esquinas del menú emergente.                         |
| `round_corners_type` | string  | `"normal"` | Tipo de redondeado: `"small"` o `"normal"`.         |
| `border_color`       | string  | `"system"` | Color del borde: `None`, `system` o un color hexadecimal como `"#ff0000"`.       |
| `alignment`          | string  | `"right"`  | Alineación horizontal respecto al widget: izquierda, derecha o centro.                 |
| `direction`          | string  | `"down"`   | Dirección de apertura: `"up"` o `"down"`.              |
| `offset_top`         | int     | `6`        | Desplazamiento vertical en píxeles.                                   |
| `offset_left`        | int     | `0`        | Desplazamiento horizontal en píxeles.                                 |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
power_plan:
  type: "yasb.power_plan.PowerPlanWidget"
  options:
    label: "<span>\uf0e7</span> {active_plan}"
    label_alt: "<span>\uf0e7</span> Plan de energía {active_plan}"
    menu:
      blur: true
      round_corners: true
      round_corners_type: "normal"
      border_color: "system"
      alignment: "center"
      direction: "down"
      offset_top: 6
      offset_left: 0
    callbacks:
      on_left: "toggle_menu"
      on_middle: "do_nothing"
      on_right: "toggle_label"
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label**: plantilla principal; `{active_plan}` inserta el nombre del plan activo.
- **label_alt**: etiqueta alternativa que se muestra al ejecutar `toggle_label`.
- **class_name**: clase CSS adicional para personalizar el widget.
- **class_map**: diccionario opcional que asigna nombres de planes o GUID a clases CSS ASCII. Resulta útil en Windows localizado y con planes personalizados.
- **menu**: opciones del menú emergente.
- **keybindings**: lista de atajos de teclado globales. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks**: acciones asociadas a los botones del ratón. Consulta [Acciones disponibles](#available-callbacks).


<a id="available-callbacks"></a>
## Acciones disponibles
La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_menu"
  on_middle: "toggle_label"
  on_right: "do_nothing"
```

Acciones disponibles:

- `toggle_label`: alterna la visibilidad de la etiqueta.
- `toggle_menu`: abre o cierra el menú emergente de planes de energía.

## Estilos disponibles
```css
.power-plan-widget {}
.power-plan-widget.your_class {} /* Si usas la opción class_name */
.power-plan-widget .widget-container {}
.power-plan-widget .label {}
.power-plan-widget .icon {}
.power-plan-menu {}
.power-plan-menu .menu-content {}
.power-plan-menu .menu-content .boton {}
```

> [!NOTE]
> Para aplicar colores distintos a la etiqueta y al icono de cada plan, el widget obtiene la clase CSS a partir del nombre del plan, sustituyendo los espacios por guiones y pasando el texto a minúsculas.
>
> En instalaciones estándar de Windows en inglés, los planes predeterminados corresponden a estas clases:
> - `.balanced` (for Balanced)
> - `.high-performance` (for High Performance)
> - `.power-saver` (for Power Saver)
> - `.ultimate-performance` (for Ultimate Performance, a premium/hidden plan)
>
> Si usas Windows en otro idioma o quieres personalizar las clases CSS, puedes usar `class_map` para asociar los nombres de tus planes con estas clases predeterminadas.
>
> **Ejemplo de configuración para Windows en otro idioma:**
> ```yaml
> power_plan:
>   type: "yasb.power_plan.PowerPlanWidget"
>   options:
>     class_map:
>       "Zrównoważony": "pl-balanced"
>       "Wysoka wydajność": "pl-performance"
>       "Oszczędzanie energii": "pl-saver"
>       "Najwyższa wydajność": "pl-ultimate"
> ```


## Ejemplo de estilos

```css
.power-plan-widget {
    padding: 0 6px 0 6px;
}
.power-plan-widget .label {
    font-size: 12px;
}
.power-plan-widget .icon {
    font-size: 12px;
}

.power-plan-menu {
    background-color: rgba(24, 25, 27, 0.6);
}
.power-plan-widget .icon {
    padding-right: 4px;
}
.power-plan-widget .icon.balanced,
.power-plan-widget .label.balanced {
    color: #f9e2af;
}
.power-plan-widget .icon.high-performance,
.power-plan-widget .label.high-performance {
    color: #f38ba8;
}
.power-plan-widget .icon.power-saver,
.power-plan-widget .label.power-saver {
    color: #89b4fa;
}

/* Menu Style */
.power-plan-menu .menu-content {
    margin: 10px;
}
.power-plan-menu .menu-content .boton {
    background-color: transparent;
    font-weight: 600;
    font-size: 13px;
    font-family: 'Segoe UI';
    padding: 6px 12px;
    margin: 1px 0;
    border: none;
    border-radius: 4px;
    text-align: left;
}
.power-plan-menu .menu-content  .boton:hover {
    background-color: rgba(255, 255, 255, 0.05);
}
.power-plan-menu .menu-content .boton.active {
    background-color: rgba(0, 120, 212, 0.1);
    border: 1px solid rgba(0, 120, 212, 0.4);
}
```

## Vista previa del widget
![Power Plan YASB Widget](../assets/da938a64-cbbb7f87-81d0-5e53-942dcd03cd53.png)
