# Atajos de teclado

YASB admite atajos globales para ejecutar acciones de widgets. Se configuran en `options` de cada widget y usan la API nativa de Windows `RegisterHotKey`; no necesitan dependencias adicionales.

## Resumen

- Los atajos pertenecen a cada nombre de widget (por ejemplo, `clock` y `clock_2`).
- Un widget puede tener varios atajos.
- Por defecto, el atajo actúa en la pantalla de la ventana enfocada.
- Si no hay atajos configurados, no se inicia el listener.
- Mantener una tecla pulsada no repite la acción (`MOD_NOREPEAT`).

## Configuración

Cada elemento de `keybindings` requiere `keys` y `action`. `screen` es opcional: acepta `active`, `cursor` o `primary` y, de forma predeterminada, usa `active`.

```yaml
clock:
  type: "yasb.clock.ClockWidget"
  options:
    label: "{%H:%M}"
    keybindings:
      - keys: "win+c"
        action: "toggle_calendar"
      - keys: "ctrl+shift+t"
        action: "toggle_label"
```

Un widget también puede elegir una pantalla explícita:

```yaml
clock:
  type: "yasb.clock.ClockWidget"
  options:
    keybindings:
      - keys: "win+c"
        action: "toggle_calendar"
        screen: "cursor"

volume:
  type: "yasb.volume.VolumeWidget"
  options:
    keybindings:
      - keys: "win+v"
        action: "toggle_menu"
```

## Teclas admitidas

### Modificadores

| Nombre | Tecla |
| --- | --- |
| `win`, `windows`, `super`, `meta` | Windows |
| `alt` | Alt |
| `ctrl`, `control` | Control |
| `shift` | Mayús |

`RegisterHotKey` no distingue entre los modificadores izquierdo y derecho.

### Teclas de función, letras y números

- `f1` a `f24`: teclas de función.
- `a` a `z`: letras, sin distinguir mayúsculas.
- `0` a `9`: números.

### Teclas especiales

`space`, `tab`, `enter`/`return`, `esc`/`escape`, `backspace`, `delete`/`del`, `insert`/`ins`, `home`, `end`, `pageup`/`pgup`, `pagedown`/`pgdn`, `pause`, `capslock`/`caps`, `numlock`, `scrolllock`, `printscreen`/`prtsc`.

### Flechas y teclado numérico

- Flechas: `left`, `up`, `right`, `down`.
- Teclado numérico: `numpad0` a `numpad9`, `multiply`, `add`, `subtract`, `decimal`, `divide`.

### Puntuación y símbolos

`semicolon`, `equal`/`equals`, `comma`, `minus`, `period`, `slash`, `backquote`/`grave`, `bracketleft`, `bracketright`, `backslash`, `quote`.

## Limitaciones

Solo se admiten combinaciones de modificadores más una tecla normal. Por ejemplo, `alt+a` y `ctrl+shift+f1` son válidas; `a+b` y `f13+h` no lo son.

Windows reserva algunos atajos `Win+tecla`, como `Win+S`, `Win+W` y `Win+Shift+S`. `RegisterHotKey` no puede reemplazarlos y el registro puede fallar. Para mayor fiabilidad, usa `Alt`, `Ctrl` o `Ctrl+Shift`.

No se admite un modificador sin tecla principal: `ctrl` o `alt+shift` no son válidos; `win+a` sí.

`RegisterHotKey` permite que una combinación registrada con modificadores adicionales también se active. Por ejemplo, un registro para `alt+x` puede activarse al pulsar `ctrl+alt+x`.

## Acciones disponibles

Las acciones dependen de cada widget. Algunas comunes son:

| Acción | Función |
| --- | --- |
| `toggle_label` | Alterna entre la etiqueta principal y la alternativa. |
| `toggle_menu` | Muestra u oculta el menú. |
| `update_label` | Actualiza la etiqueta. |
| `do_nothing` | No hace nada; sirve para desactivar una acción. |

El widget Reloj también ofrece `toggle_calendar`, `next_timezone` y `context_menu`. Consulta la documentación de cada widget para ver sus acciones.

## Selección de pantalla

| Valor | Comportamiento |
| --- | --- |
| `active` | Usa la pantalla que contiene la ventana enfocada; si no hay ninguna, usa la principal. |
| `cursor` | Usa la pantalla donde está el puntero. |
| `primary` | Usa siempre la pantalla principal. |

## Conflictos

Si varios widgets tienen asignado el mismo atajo, YASB registra un aviso y aplica la última definición; el widget configurado después reemplaza al anterior. Si otra aplicación ya registró esa combinación en Windows, el atajo no estará disponible. Elige combinaciones únicas.

## Diagnóstico

Si un atajo no funciona:

1. Activa `debug: true` y comprueba el registro.
2. Verifica que los nombres de tecla estén en las listas anteriores.
3. Comprueba si otra aplicación ocupa esa combinación.
4. Recuerda que Windows reserva atajos como `Win+L` y `Ctrl+Alt+Delete`.

Si el registro indica que se activó, pero el widget no reacciona, confirma que el widget admita el nombre de acción y que `keybindings` lo tenga escrito correctamente.
