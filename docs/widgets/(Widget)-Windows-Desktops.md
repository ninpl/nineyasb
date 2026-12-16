# Widget: Escritorios de Windows
Administra los escritorios virtuales de Windows.

| Opción | Tipo | Predeterminado | Descripción |
|----------------------------|---------|--------------------------|-----------------------------------------------------------------------------|
| `label_workspace_btn`    | string  | `'{index}'`              | Plantilla de texto de los botones de los escritorios.                                    |
| `label_workspace_active_btn` | string | `'{index}'`              | Plantilla de texto del botón del escritorio activo.                          |
| `label_workspace_populated_btn` | string | `None`               | Plantilla de texto de los botones de los escritorios que tienen ventanas abiertas. |
| `enable_scroll_switching` | boolean | `false`                 | Cambia de escritorio al girar la rueda del ratón sobre el widget.                       |
| `reverse_scroll_direction` | boolean | `false`                | Invierte el sentido de giro para cambiar de escritorio.                   |
| `keybindings`            | list    | `[]`                     | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md).                         |
| `callbacks`             | dict    | [Ver más abajo](#available-callbacks) | Acciones asociadas a los eventos del ratón en los botones de escritorio. |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
windows_workspaces:
  type: "yasb.windows_desktops.WorkspaceWidget"
  options:
    label_workspace_btn: "\udb81\udc3d"
    label_workspace_active_btn: "\udb81\udc3e"
    callbacks:
      on_left: "activate_workspace"
      on_middle: "do_nothing"
      on_right: "toggle_context_menu"
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label_workspace_btn:** Plantilla de los botones de escritorio. Puede incluir un icono, `{index}` o `{name}`.
- **label_workspace_active_btn:** Plantilla del botón del escritorio activo. Puede incluir un icono, `{index}` o `{name}`.
- **label_workspace_populated_btn:** Formato del botón de los escritorios inactivos que contienen al menos una ventana. Admite un icono, `{index}` o `{name}`. Si no se define, se usa `label_workspace_btn`. Una ventana cuenta si aparece en Alt+Tab; se ignoran las ventanas ancladas a todos los escritorios.
- **enable_scroll_switching:** Desplázate hacia abajo sobre el widget para ir al escritorio siguiente y hacia arriba para volver al anterior. Al pasar del último escritorio, se vuelve al primero.
- **reverse_scroll_direction:** Invierte la dirección del desplazamiento para cambiar de escritorio.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md) y el [ejemplo siguiente](#keybindings-example).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones disponibles](#available-callbacks).

<a id="available-callbacks"></a>
### Acciones disponibles
La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "activate_workspace"
  on_middle: "do_nothing"
  on_right: "toggle_context_menu"
```

Acciones disponibles:

| Callback               | Descripción |
|------------------------|--------------------------------------------------------------------------|
| `activate_workspace`   | Switch to el desktop associated con el clicked button.                |
| `toggle_context_menu`  | Show el right-click context menu options.                               |
| `move_window_here`     | Move el currently focused window to el desktop of el clicked button.  |
| `delete_workspace`     | Delete el desktop associated con el clicked button.                   |
| `create_desktop`       | Create a new virtual desktop y stay en el current one.                |
| `rename_desktop`       | Open a dialog to rename el desktop of el clicked button.               |
| `switch_desktop N`     | Switch to desktop N, where 1 es el first desktop.                       |
| `move_window_to N`     | Move el currently focused window to desktop N.                          |
| `delete_desktop`       | Delete el current desktop. Its windows move to el first desktop, o to el second if you delete el first. Add a number, like `delete_desktop 3`, to delete that desktop instead. |
| `next_desktop`         | Switch to el next desktop, wrapping around to el first.                |
| `prev_desktop`         | Switch to el previous desktop, wrapping around to el last.             |
| `do_nothing`           | No action.                                                               |

`activate_workspace`, `toggle_context_menu`, `move_window_here`, `delete_workspace` y `rename_desktop` act en el clicked button, so use them para mouse callbacks only. Every other action also works as a keybinding.

<a id="keybindings-example"></a>
### Ejemplo de atajos de teclado

Windows has shortcuts para el next y previous desktop, but none to jump to a specific desktop o to send a window there, y `Win+Ctrl+D` always switches to el desktop it creates. Keybindings can add all of these:

```yaml
windows_workspaces:
  type: "yasb.windows_desktops.WorkspaceWidget"
  options:
    keybindings:
      - keys: "alt+1"
        action: "switch_desktop 1"
      - keys: "alt+2"
        action: "switch_desktop 2"
      - keys: "alt+shift+1"
        action: "move_window_to 1"
      - keys: "alt+shift+2"
        action: "move_window_to 2"
      - keys: "alt+shift+n"
        action: "create_desktop"
      - keys: "alt+shift+d"
        action: "delete_desktop"
```

Avoid combinations of `win` con a number key: Windows already uses them para taskbar apps, so those hotkeys fail to register.

## Estilos
```css
.windows-desktops {} /*Style for widget.*/
.windows-desktops .widget-container {} /*Style for widget container.*/
.windows-desktops .ws-btn {} /*Style for buttons.*/
.windows-desktops .ws-btn.active {} /*Style for the active workspace button.*/
.windows-desktops .ws-btn.populated {} /*Style for buttons of other desktops that have windows open.*/
.windows-workspaces .ws-btn.boton-1 {} /*Style for first button.*/
.windows-workspaces .ws-btn.boton-2 {} /*Style for second  button.*/
.windows-workspaces .ws-btn.active.boton-1 {} /*Style for the active first workspace button.*/
.windows-workspaces .ws-btn.active.boton-2 {} /*Style for the active second workspace button.*/

.windows-desktops .context-menu {} /*Style for context menu.*/
.windows-desktops .context-menu .menu-item {} /*Style for context menu items.*/
.windows-desktops .context-menu .menu-item:hover {} /*Style for selected context menu items.*/
.windows-desktops .context-menu .separator {} /*Style for context menu separator.*/

.windows-desktops-popup.rename {} /*Style for rename dialog.*/
.windows-desktops-popup.rename .windows-desktops-popup-container {} /*Style for rename dialog content area.*/
.windows-desktops-popup.rename .windows-desktops-popup-footer {} /*Style for rename dialog footer with the buttons.*/
.windows-desktops-popup .popup-title {} /*Style for rename dialog title.*/
.windows-desktops-popup .popup-description {} /*Style for rename dialog description.*/
.windows-desktops-popup .rename-input {} /*Style for rename dialog input.*/
.windows-desktops-popup .boton {} /*Style for rename dialog buttons.*/
.windows-desktops-popup .boton.save {} /*Style for rename dialog save button.*/
.windows-desktops-popup .boton.cancel {} /*Style for rename dialog cancel button.*/
```

### Ejemplo
```css
.windows-desktops {
    padding: 0 4px 0 14px;
}
.windows-desktops .widget-container {
    background-color: #11111b;
    margin: 4px 0 4px 0;
    border-radius: 12px;
}
.windows-desktops .ws-btn {
    color: #7f849c;
    border: none;
    font-size: 14px;
    margin: 0 3px;
    padding: 0
}
.windows-desktops .ws-btn.active {
    color: #89b4fa;
}
.windows-desktops .ws-btn.populated {
    color: #cdd6f4;
}

.windows-desktops .context-menu {
    background-color:rgba(17, 17, 27, 0.75);
    border: none;
    border-radius: 2px;
    padding: 8px 0;
}
.windows-desktops .context-menu .menu-item {
    padding: 6px 16px;
}
.windows-desktops .context-menu .menu-item:hover {
    background-color: rgba(255,255,255,0.05);
    color: #ffffff;
}
.windows-desktops .context-menu .separator {
    margin: 2px 0px 2px 0px;
    height: 1px;
    background-color: rgba(255,255,255,0.1);
}


.windows-desktops-popup.rename {
    min-width: 320px;
    background-color: rgb(43, 43, 43);
}
.windows-desktops-popup.rename .windows-desktops-popup-container {
    padding: 16px;
}
.windows-desktops-popup.rename .windows-desktops-popup-footer {
    padding: 16px;
    background-color:rgb(32, 32, 32)
}
.windows-desktops-popup .popup-title {
    font-size: 16px;
    font-family: "Segoe UI Variable", "Segoe UI";
    font-weight: 600;
    color: rgba(255, 255, 255, 0.9);
    margin-bottom: 4px;
}
.windows-desktops-popup .popup-description {
    font-size: 13px;
    font-family: "Segoe UI Variable", "Segoe UI";
    font-weight: 400;
    color: rgba(255, 255, 255, 0.9);
    margin-bottom: 12px;
}
.windows-desktops-popup .rename-input {
    font-size: 14px;
    font-family: "Segoe UI Variable", "Segoe UI";
    font-weight: 600;
    color: rgba(255, 255, 255, 0.9);
    background-color: rgba(255, 255, 255, 0.1);
    border: 1px solid transparent;
    border-radius: 4px;
    padding: 4px 8px;
    outline: none;
    min-width: 280px;
}
.windows-desktops-popup .rename-input:focus {
    border: 1px solid #4cc2ff;
}
.windows-desktops-popup .boton {
    border-radius: 4px;
    font-family: "Segoe UI Variable", "Segoe UI";
    font-size: 13px;
    min-height: 28px;
    min-width: 120px;
    margin: 4px 0;
    background-color: rgb(43, 43, 43);
}
.windows-desktops-popup .boton.save {
    margin-right: 8px;
    color: #000000;
    background-color: #4cc2ff;
}
.windows-desktops-popup .boton:hover {
    background-color: rgba(255, 255, 255, 0.15);
}
.windows-desktops-popup .boton.save:hover {
    background-color: #48b2e9;
}
```

> [!NOTE]
> Puedes usar `button-x` para aplicar estilos a cada botón por separado. `x` representa el índice del botón, que comienza en 1.
