# Opciones del widget: GitHub

Muestra notificaciones de GitHub.

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `label`             | string  | `'{icon}'` | Plantilla de texto de la etiqueta. Puedes usar marcadores como `{icon}` para insertar el icono correspondiente. |
| `label_alt`         | string  | `'{data} Notifications'` | Plantilla alternativa de la etiqueta, útil para mostrar más información de las notificaciones.             |
| `tooltip`           | boolean | `true` | Indica si se muestra la ayuda emergente al pasar el cursor.                                                                           |
| `update_interval`   | integer | `600` | Intervalo en segundos para actualizar las notificaciones (de 60 a 3600).                               |
| `token`             | string  | `""` | Token de acceso personal de GitHub. Déjalo vacío para usar OAuth o indica `"env"` para leer `YASB_GITHUB_TOKEN`.   |
| `max_notification`  | integer | `30` | Cantidad máxima de notificaciones que se muestran en el menú.                                                     |
| `notification_dot`  | dict    | [Ver más abajo](#notification-dot-options) | Opciones del indicador de notificaciones del widget. |
| `hide_empty`        | boolean | `false` | Indica si se oculta el widget cuando no hay notificaciones sin leer.                                              |
| `only_unread`       | boolean | `false` | Indica si se muestran solo las notificaciones sin leer.                                                                      |
| `show_comment_count`| boolean | `false` | Indica si se solicitan y muestran los recuentos de comentarios de las notificaciones compatibles.                           |
| `reason_filters`    | list    | `[]` | Lista opcional de motivos de notificación que se incluyen (por ejemplo, `['mention', 'assign']`). Si está vacía, se incluyen todos los motivos. |
| `max_field_size`    | integer | `100` | Longitud máxima del título antes de recortarlo.                                                |
| `menu`              | dict    | [Ver más abajo](#menu-options) | Ajustes del menú del widget.                                                                                   |
| `keybindings`       | list    | `[]` | Atajos de teclado opcionales. Consulta [Combinaciones de teclas](../Keybindings.md). |
| `icons`             | dict    | [Ver más abajo](#icons-options) | Iconos para los distintos tipos de notificación del menú.                                                         |

```yaml
github:
  type: "yasb.github.GithubWidget"
  options:
    label: "<span>\ueba1</span>"
    label_alt: "Notifications {data}" # {data} return number of unread notification
    token: ghp_xxxxxxxxxxx # GitHub Personal access tokens (classic) https://github.com/settings/tokens
    max_notification: 30 # Max number of notification displaying in menu max: 50
    notification_dot:
      enabled: True
      corner: "bottom_left" # Can be "top_left", "top_right", "bottom_left", "bottom_right"
      color: "red" # Can be hex color or string
      margin: [ 1, 1 ] # x and y margin for the dot
    only_unread: false # Show only unread or all notifications;
    show_comment_count: false # Summarize comment totals for issues, PRs, and discussions
    reason_filters: [] # e.g. ['mention', 'assign'] to limit notifications by reason
    max_field_size: 54 # Max characters in title before truncation.
    update_interval: 300 # Check for new notification in seconds
    menu:
      blur: True # Enable blur effect for the menu
      round_corners: True # Enable round corners for the menu (this option is not supported on Windows 10)
      round_corners_type: "normal" # Set the type of round corners for the menu (normal, small) (this option is not supported on Windows 10)
      border_color: "System" # Set the border color for the menu (this option is not supported on Windows 10)
      alignment: "right"
      direction: "down"
      show_categories: false
      categories_order: ["PullRequest", "Issue", "CheckSuite", "Release", "Discussion"]
```
<a id="notification-dot-options"></a>
## Opciones del indicador de notificaciones

La opción `notification_dot` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
notification_dot:
  enabled: true
  corner: "bottom_left"
  color: "red"
  margin:
    - 1
    - 1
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
  show_categories: false
  categories_order:
    - "PullRequest"
    - "Issue"
    - "CheckSuite"
    - "Release"
    - "Discussion"
```

<a id="icons-options"></a>
## Opciones de iconos

La opción `icons` admite estas claves. Todas son opcionales; los valores mostrados son los predeterminados.

```yaml
icons:
  issue: "\uf41b"
  issue_closed: "\uf41d"
  pull_request: "\uea64"
  pull_request_closed: "\uebda"
  pull_request_merged: "\uf17f"
  pull_request_draft: "\uebdb"
  release: "\uea84"
  discussion: "\uf442"
  discussion_answered: "\uf4c0"
  checksuite: "\uf418"
  default: "\uea84"
  github_logo: "\uea84"
  comment: "\uf41f"
```

<a id="description-of-options"></a>
## Descripción de las opciones

- **label:** Plantilla de texto de la etiqueta. Puedes usar marcadores como `{icon}` para insertar el icono correspondiente.
- **label_alt:** Plantilla alternativa de la etiqueta, útil para mostrar más información de las notificaciones.
- **icons:** Diccionario con iconos para los distintos tipos de notificaciones del menú. Todos tienen valores predeterminados en el esquema de validación. Claves disponibles:
  - **issue:** Icono de las notificaciones de incidencias abiertas.
  - **issue_closed:** Icono de las incidencias cerradas.
  - **pull_request:** Icono de las solicitudes de incorporación de cambios abiertas.
  - **pull_request_closed:** Icono de las solicitudes de incorporación de cambios cerradas (sin fusionar).
  - **pull_request_merged:** Icono de las solicitudes de incorporación de cambios fusionadas.
  - **pull_request_draft:** Icono de los borradores de solicitudes de incorporación de cambios.
  - **release:** Icono de las notificaciones de versiones.
  - **discussion:** Icono de las discusiones abiertas.
  - **discussion_answered:** Icono de las discusiones con una respuesta aceptada.
  - **checksuite:** Icono de las notificaciones de conjuntos de comprobaciones.
  - **default:** Icono predeterminado para los tipos de notificación no especificados.
  - **github_logo:** Icono de GitHub que se muestra cuando la lista está vacía.
  - **comment:** Icono que precede al contador de comentarios cuando `show_comment_count` está activado.
- **keybindings:** Lista de atajos de teclado globales para este widget. Consulta [Combinaciones de teclas](../Keybindings.md).
- **tooltip:** Indica si se muestra la ayuda emergente al pasar el cursor.
- **update_interval:** Intervalo en segundos para actualizar las notificaciones (de 60 a 3600).
- **token:** Token de acceso personal de GitHub. Puedes usar `token: env` para leer la variable de entorno `YASB_GITHUB_TOKEN`, pegar directamente un [token clásico de acceso personal](https://github.com/settings/tokens) o dejarlo vacío para iniciar sesión mediante OAuth al hacer clic en el widget.
- **max_notification:** Número máximo de notificaciones que se muestran en el menú (máximo: 50).
- **notification_dot:** Opciones del indicador de notificaciones del widget. Muestra un punto sobre el icono (dentro de la etiqueta `<span>`).
  - **enabled:** Activa el indicador de notificaciones.
  - **corner:** Esquina en la que aparece el indicador.
  - **color:** Color del indicador (hexadecimal o nombre de color).
  - **margin:** Márgenes horizontal y vertical del indicador.
- **hide_empty:** Indica si se oculta el widget cuando no hay notificaciones sin leer.
- **only_unread:** Indica si se muestran solo las notificaciones sin leer.
- **show_comment_count:** Al activarse, el widget realiza una única solicitud GraphQL agrupada para obtener el número de comentarios de incidencias, solicitudes de incorporación de cambios y discusiones. El recuento de las solicitudes incluye los hilos de revisión y aparece junto a cada notificación.
- **reason_filters:** Lista opcional de motivos de notificación que se incluirán. Déjala vacía para mostrar todos. Valores admitidos: `assign`, `author`, `comment`, `ci_activity`, `invitation`, `manual`, `mention`, `review_requested`, `security_alert`, `state_change`, `subscribed` y `team_mention`.
- **max_field_size:** Longitud máxima del título antes de recortarlo.
- **menu:** Diccionario con los ajustes del menú emergente. Incluye:
  - **blur:** Activa el efecto de desenfoque del menú.
  - **round_corners:** Activa las esquinas redondeadas del menú. (No se admite en Windows 10.)
  - **round_corners_type:** Tipo de esquinas del menú: `normal` o `small`. (No se admite en Windows 10.)
  - **border_color:** Color del borde del menú.
  - **alignment:** Alineación del menú: `left` o `right`.
  - **direction:** Dirección de apertura del menú: `up` o `down`.
  - **offset_top:** Desplazamiento desde la parte superior de la pantalla.
  - **offset_left:** Desplazamiento desde el lado izquierdo de la pantalla.
  - **show_categories:** Agrupa las notificaciones por tipo de GitHub. Si está activado, cada grupo se muestra en un contenedor `.section` con una etiqueta `.section-header`.
  - **categories_order:** Lista opcional que define el orden de las categorías cuando `show_categories` está activado. El valor predeterminado es `["PullRequest", "Issue", "CheckSuite", "Release", "Discussion"]`. No distingue mayúsculas de minúsculas y los valores deben coincidir con los tipos de notificación de GitHub. Las categorías que no se indiquen aparecen después. Categorías disponibles: `PullRequest`, `Issue`, `CheckSuite`, `Release` y `Discussion`.

  Cuando `show_categories` está activado, la primera y la última tarjeta de notificación de cada sección reciben las clases `.first` y `.last`. Si las categorías están ocultas, estas clases se aplican al primer y al último elemento de la lista completa. Úsalas para ajustar los márgenes o los bordes.

## Autenticación

El widget de GitHub admite tres formas de autenticación:

1. **Inicio de sesión mediante OAuth (recomendado)**: deja vacía la opción `token`. Al hacer clic en el widget, se abre un diálogo de inicio de sesión para autorizar el acceso a GitHub desde el navegador. El token se guarda automáticamente y se conserva al reiniciar YASB.

2. **Token de acceso personal**: genera un [token clásico de acceso personal](https://github.com/settings/tokens) con el ámbito `notifications` y pégalo en la opción `token`.

3. **Variable de entorno**: establece `token: env` y define `YASB_GITHUB_TOKEN` con tu token.

### Almacenamiento del token

Los tokens OAuth se guardan en `%LOCALAPPDATA%\YASB\github_token`. Para cerrar sesión, elimina este archivo y reinicia YASB.

## Estilos del widget
```css
.github-widget {}
.github-widget .widget-container {}
.github-widget .widget-container .label {}
 /* Popup menu*/
.github-menu {}
.github-menu .header {}
.github-menu .footer {}
.github-menu .footer .label {}
.github-menu .contents {} /* Scrollable area containing all notification sections */
.github-menu .contents .section {} /* Container for notification items, wraps all items when categories disabled, or each category group when enabled */
.github-menu .contents .section-header {} /* Category title (e.g., "Issues", "Pull Requests"). Only visible when show_categories is enabled */
.github-menu .contents .item {} /* Individual notification card */
.github-menu .contents .item.first {} /* First item in section or list */
.github-menu .contents .item.last {} /* Last item in section or list */
.github-menu .contents .item.new {} /* Style for unread notification card */
.github-menu .contents .item .title {} /* Title text of notification card */
.github-menu .contents .item .description {} /* Description text of notification card */
.github-menu .contents .item .icon {} /* Default style for icon */
.github-menu .contents .item .icon.issue {} /* Issue icon */
.github-menu .contents .item .icon.issue.closed {}
.github-menu .contents .item .icon.issue.open {}
.github-menu .contents .item .icon.pullrequest {} /* Pull request icon */
.github-menu .contents .item .icon.pullrequest.open {}
.github-menu .contents .item .icon.pullrequest.closed {}
.github-menu .contents .item .icon.pullrequest.merged {}
.github-menu .contents .item .icon.pullrequest.draft {}
.github-menu .contents .item .icon.release {} /* Release icon */
.github-menu .contents .item .icon.discussion {} /* Discussion icon */
.github-menu .contents .item .icon.discussion.answered {}
.github-menu .contents .item .icon.checksuite {} /* Check suite icon */
.github-menu .contents .item .comment-count {} /* Comment label text */
.github-menu .contents .item .comment-icon {} /* Comment icon */
```

<a id="ejemplo-de-estilos-for-the-popup-menu"></a>
## Ejemplo de estilos para el menú emergente
```css
.github-menu    {
    background-color:  rgba(17, 17, 27, 0.2);
    max-height: 500px;
    min-height: 500px;
    min-width: 420px;
}
.github-menu .header {
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    font-size: 15px;
    font-weight: 400;
    font-family: 'Segoe UI';
    padding: 8px;
    color: white;
    background-color: rgba(17, 17, 27, 0.75);
}
.github-menu .footer {
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    padding: 4px 8px 6px 8px;
    background-color: rgba(17, 17, 27, 0.75);
}
.github-menu .footer .label{
    font-size: 12px;
    font-family: 'Segoe UI';
    color: #9399b2;
}
.github-menu .contents {
    background-color:  rgba(17, 17, 27, 0.2);
}
.github-menu .contents .item {
    min-height: 40px;
    padding: 6px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.075);
}
.github-menu .contents .item:hover {
    background-color: rgba(255, 255, 255, 0.05);
    border-bottom: 1px solid rgba(255, 255, 255, 0);
}
.github-menu .contents .item .title,
.github-menu .contents .item .description {
    color: #9399b2;
    font-family: Segoe UI;
}
.github-menu .contents .item .title {
    font-size: 14px;
    font-weight: 600;
}
.github-menu .contents .item .description {
    font-size: 12px;
    font-weight: 500
}
.github-menu .contents .item.new .title,
.github-menu .contents .item.new .description {
    color: #ffffff
}
.github-menu .contents .item .icon {
    font-size: 16px;
    padding-right: 0;
    padding-left: 8px;
    padding-right: 4px;
    color: #9399b2;
}
.github-menu .contents .item.new .icon {
    color: #3fb950;
}
```

## Vista previa del widget
![GitHub YASB Widget](../assets/576054922-dc651bd1-dedc-5786-c62a7ebdca70.png)
