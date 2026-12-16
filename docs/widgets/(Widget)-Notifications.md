# Configuración del widget: Notificaciones

Muestra las notificaciones de Windows.

| Opción            | Tipo    | Predeterminado                                                                 | Descripción |
|-------------------|---------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `label`           | string  | `"{count} notificaciones nuevas"`                        | Plantilla de texto del widget de notificaciones.     |
| `label_alt`       | string  | `"{count} notificaciones nuevas"`        | Plantilla alternativa del widget de notificaciones. |
| `class_name`      | string  | `""`                                                                                  | Clase CSS adicional del widget.                                    |
| `tooltip`  | boolean  | `true`        | Indica si se muestran ayudas emergentes. |
| `icons`           | dict    | [Ver más abajo](#icons-options) | Iconos para los distintos estados de las notificaciones. |
| `hide_empty`       | boolean  | `false`  | Indica si se oculta el widget cuando no hay notificaciones. |
| `menu`            | dict    | [Ver más abajo](#menu-options) | Ajustes del menú de notificaciones. |
| `keybindings`     | list    | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `callbacks`       | dict    | [Ver más abajo](#available-callbacks) | Acciones del ratón para el widget de notificaciones. |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
  notifications:
    type: "yasb.notifications.NotificationsWidget"
    options:
      label: "<span>\uf476</span> {count}"
      label_alt: "{count} notifications"
      hide_empty: true
      tooltip: false
      menu:
        blur: true
        round_corners: true
        round_corners_type: "normal"
        border_color: "System"
        alignment: "right"
        direction: "down"
        offset_top: 6
        offset_left: 0
        app_icon_size: 16
      callbacks:
        on_left: "toggle_menu"
        on_right: "toggle_notification"
        on_middle: "toggle_label"
```

<a id="menu-options"></a>
## Opciones del menú

La opción `menu` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
menu:
  blur: true
  round_corners: true
  round_corners_type: "normal"
  border_color: "System"
  alignment: "right"
  direction: "down"
  offset_top: 6
  offset_left: 0
  app_icon_size: 16
```

<a id="icons-options"></a>
## Opciones de iconos

La opción `icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
icons:
  new: "\udb80\udc9e"
  default: "\udb80\udc9a"
  dnd_on: "\udb80\udc9b"
  dnd_off: "\udb80\udc9a"
  dismiss: "\uf00d"
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Plantilla de texto del widget de notificaciones. Admite `{count}`, que se sustituye por el número de notificaciones (con `9+` para más de nueve), y `{icon}`, que se sustituye por el icono del estado.
- **label_alt:** Plantilla alternativa del widget de notificaciones. Admite `{count}`, que se sustituye por el número de notificaciones (con `9+` para más de nueve), y `{icon}`, que se sustituye por el icono del estado.
- **class_name:** Clase CSS adicional para aplicar estilos personalizados al widget.
- **tooltip:** Indica si se muestran ayudas emergentes.
- **icons:** Diccionario con los iconos del widget:
  - `new`: Se muestra cuando hay al menos una notificación.
  - `default`: Se muestra cuando no hay notificaciones y en el menú vacío.
  - `dnd_on` / `dnd_off`: Botones de No molestar del encabezado del menú, para activar o desactivar el modo.
  - `dismiss`: Botón que elimina una notificación.
- **hide_empty:** Indica si se oculta el widget cuando no hay notificaciones.
- **menu:** Opciones del menú de notificaciones. Su tamaño se define en CSS; consulta [Estilo del menú](#menu-style).
  - **blur:** Indica si se aplica un efecto de desenfoque al menú.
  - **round_corners:** Indica si el menú tiene esquinas redondeadas.
  - **round_corners_type:** Tipo de esquinas: `normal` o `small`.
  - **border_color:** Color del borde: `None`, `System` o un color hexadecimal.
  - **alignment:** Alineación del menú: `left`, `center` o `right`.
  - **direction:** Dirección de apertura: `down` o `up`.
  - **offset_top:** Desplazamiento vertical del menú, en píxeles.
  - **offset_left:** Desplazamiento horizontal del menú, en píxeles.
  - **app_icon_size:** Tamaño, en píxeles, del icono de cada aplicación junto a su nombre en el menú.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **callbacks:** Acciones asociadas a los eventos del ratón. Consulta [Acciones de retorno](#callbacks).

Al hacer clic en una notificación, se abre su contenido en la aplicación correspondiente. Los enlaces se abren directamente y las aplicaciones que registran sus notificaciones (como Chrome y la mayoría de las aplicaciones de escritorio) muestran el elemento relacionado. Si la aplicación no registró un controlador, se trae al frente o se inicia. En ambos casos, la notificación se elimina, igual que en el Centro de notificaciones.

> [!WARNING]
> Algunas aplicaciones solo responden a los clics que entrega Windows. Por ejemplo, Firefox ignora los clics del menú en una notificación que mostró mientras sigue abierto: no se abre nada y la notificación se elimina. El Centro de notificaciones puede acceder a estas aplicaciones mediante una función de Windows que otros programas no pueden usar; abre allí esas notificaciones. Si Firefox se cerró después de recibir la notificación, el clic en este menú sí funciona.

> [!NOTE]
> El menú requiere que esté activada la opción **Permitir que las aplicaciones accedan a las notificaciones** en Configuración > Privacidad y seguridad > Notificaciones. Si está desactivada, el menú lo indica y ofrece un enlace a esa página; el contador de la barra sigue funcionando.

<a id="available-callbacks"></a>
## Acciones disponibles
La opción `callbacks` asigna acciones a los botones del ratón (`on_left`, `on_middle`, `on_right`). Todas las claves son opcionales y los valores mostrados son los predeterminados.

```yaml
callbacks:
  on_left: "toggle_menu"
  on_middle: "do_nothing"
  on_right: "do_nothing"
```

Acciones disponibles:

- **toggle_menu:** Toggles el notification menu.
- **toggle_notification:** Toggles el Windows Notification Center.
- **toggle_label:** Toggles el label between el default y alternative format.
- **do_nothing:** A placeholder callback that does nothing.
- **clear_notifications:** Clears all notifications.

## Ejemplo de estilos
```css
.notification-widget {
    padding: 0 0px 0 4px;
}
.notification-widget.your_class {} /* If you are using class_name option */
.notification-widget .widget-container {
	background-color:rgba(17, 17, 27, 0.75);
	margin: 3px 0 3px 0;
	border-radius: 12px;
    border: 1px solid #45475a;
}
.notification-widget .icon {
    font-size: 12px;
}
.notification-widget .icon.new-notification {
    color: #89b4fa;
}
.notification-widget .label.new-notification {
    color: #89b4fa;
}
```

<a id="menu-style"></a>
## Estilos del menú
```css
.notification-menu {} /* The menu, set its size here */
.notification-menu .header {}
.notification-menu .header .title {}
.notification-menu .header .dnd {} /* Do Not Disturb button, .dnd.active while it is on */
.notification-menu .header .clear-all {}
.notification-menu .contents {}
.notification-menu .contents .section {} /* All notifications of one app */
.notification-menu .contents .section-header {}
.notification-menu .contents .section-header .icon {}
.notification-menu .contents .section-header .name {}
.notification-menu .contents .section-header .clear-app {} /* Clears this app's notifications, shown while the header is hovered */
.notification-menu .contents .item {}
.notification-menu .contents .item .hero {} /* Large picture above the text, in the 364:180 shape Windows uses */
.notification-menu .contents .item .avatar {} /* Contact photo or logo, 48x48 */
.notification-menu .contents .item .title {}
.notification-menu .contents .item .time {}
.notification-menu .contents .item .dismiss {} /* Replaces the time while hovered */
.notification-menu .contents .item .body {} /* A max-height cuts long text after whole lines */
.notification-menu .contents .item .attribution {} /* Who sent it, for example "via www.youtube.com" */
.notification-menu .contents .item .image {} /* Picture below the text */
.notification-menu .contents .more {} /* "N more" and "Show less" */
.notification-menu .contents .empty {}
.notification-menu .contents .empty .icon {}
.notification-menu .contents .empty .text {}
.notification-menu .contents .empty .enlace {}
.notification-menu .footer {}
.notification-menu .footer .label {}
```

## Ejemplo de estilos del menú
```css
.notification-menu {
    background-color: rgb(44, 44, 44);
    min-width: 400px;
    max-width: 400px;
    min-height: 640px;
    max-height: 640px;
}
.notification-menu .header {
    padding: 12px 12px 8px 16px;
}
.notification-menu .header .title {
    font-family: "Segoe UI";
    font-size: 14px;
    font-weight: 600;
    color: #ffffff;
}
.notification-menu .header .dnd,
.notification-menu .header .clear-all {
    color: #ffffff;
    padding: 4px 10px;
    margin-left: 4px;
    border-radius: 6px;
    background-color: rgba(255, 255, 255, 0.05);
}
.notification-menu .header .dnd {
    font-family: "JetBrainsMono NFP";
    font-size: 14px;
    padding: 6px 8px;
}
.notification-menu .header .clear-all {
    font-family: "Segoe UI";
    font-size: 12px;
}
.notification-menu .header .dnd.active {
    color: #4cc2ff;
}
.notification-menu .header .dnd:hover,
.notification-menu .header .clear-all:hover {
    background-color: rgba(255, 255, 255, 0.06);
}
.notification-menu .contents .section {
    margin: 0 12px 12px 12px;
}
.notification-menu .contents .section-header {
    padding: 4px 4px 8px 4px;
}
.notification-menu .contents .section-header .icon {
    margin-right: 8px;
}
.notification-menu .contents .section-header .name {
    font-family: "Segoe UI";
    font-size: 12px;
    color: rgba(255, 255, 255, 0.79);
}
.notification-menu .contents .section-header .clear-app,
.notification-menu .contents .item .dismiss {
    font-family: "JetBrainsMono NFP";
    font-size: 10px;
    color: rgba(255, 255, 255, 0.79);
    padding: 4px;
    border-radius: 4px;
}
.notification-menu .contents .section-header .clear-app:hover,
.notification-menu .contents .item .dismiss:hover {
    background-color: rgba(255, 255, 255, 0.08);
}
.notification-menu .contents .item {
    background-color: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(0, 0, 0, 0.1);
    border-radius: 8px;
    padding: 12px;
    margin-bottom: 4px;
}
.notification-menu .contents .item:hover {
    background-color: rgba(255, 255, 255, 0.08);
}
.notification-menu .contents .item .hero {
    margin-bottom: 12px;
}
.notification-menu .contents .item .avatar {
    margin-right: 12px;
}
.notification-menu .contents .item .title {
    font-family: "Segoe UI";
    font-size: 14px;
    font-weight: 600;
    color: #ffffff;
}
.notification-menu .contents .item .time {
    font-family: "Segoe UI";
    font-size: 12px;
    color: rgba(255, 255, 255, 0.54);
    margin-left: 8px;
}
.notification-menu .contents .item .dismiss {
    margin-left: 8px;
}
.notification-menu .contents .item .body {
    font-family: "Segoe UI";
    font-size: 14px;
    color: rgba(255, 255, 255, 0.79);
    margin-top: 2px;
    max-height: 57px;
}
.notification-menu .contents .item .attribution {
    font-family: "Segoe UI";
    font-size: 12px;
    color: rgba(255, 255, 255, 0.54);
    margin-top: 2px;
}
.notification-menu .contents .item .image {
    margin-top: 12px;
}
.notification-menu .contents .more {
    font-family: "Segoe UI";
    font-size: 12px;
    color: #4cc2ff;
    padding: 4px 4px 0 4px;
}
.notification-menu .contents .more:hover {
    color: #40ace2;
}
.notification-menu .contents .empty {
    padding: 48px 0;
}
.notification-menu .contents .empty .icon {
    font-family: "JetBrainsMono NFP";
    font-size: 40px;
    color: rgba(255, 255, 255, 0.54);
}
.notification-menu .contents .empty .text {
    font-family: "Segoe UI";
    font-size: 14px;
    color: rgba(255, 255, 255, 0.79);
    margin-top: 12px;
}
.notification-menu .contents .empty .enlace {
    font-family: "Segoe UI";
    font-size: 12px;
    color: #4cc2ff;
    margin-top: 8px;
}
.notification-menu .footer {
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    padding: 10px 16px;
}
.notification-menu .footer .label {
    font-family: "Segoe UI";
    font-size: 12px;
    color: #4cc2ff;
}
.notification-menu .footer .label:hover {
    color: #40ace2;
}
```

## Vista previa del widget
![Notifications YASB Widget](../assets/d4e1f893-a2b6-43fc-9c71-3b5a82ef4d0b.png)
