# Opciones del widget: Aplicaciones

Abre aplicaciones configuradas.

| Opción | Tipo | Predeterminado | Descripción |
|------------|--------|---------|-----------------------------------------------------------------------------|
| `label`   | string | Obligatorio | Etiqueta del widget de aplicaciones.                                      |
| `class_name` | string | `""` | Nombre de clase CSS opcional para aplicar estilos al widget.                        |
|  `image_icon_size` | int | `14` | Tamaño en píxeles del icono cuando se usa una imagen.                      |
| `app_list`  | list   | Obligatorio | Lista de aplicaciones y sus comandos de inicio. |
| `tooltip`  | bool   | `True`| Activa o desactiva las ayudas emergentes de los nombres de aplicaciones. |

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
apps:
  type: "yasb.applications.ApplicationsWidget"
  options:
    label: "{data}"
    app_list:
      - {icon: "\uf0a2", launch: "notification_center", name: "Notification Center"} # launch notification center
      - {icon: "\ueb51", launch: "quick_settings"} # launch quick settings
      - {icon: "\uf422", launch: "search"} # launch search
      - {icon: "\uf489", launch: "wt", name: "Windows Terminal"} # launch terminal
      - {icon: "C:\\Users\\marko\\icons\\vscode.png", launch: "C:\\Users\\Username\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"} # open vscode
      - {icon: "\udb81\udc4d",launch: "\"C:\\Program Files\\Mozilla Firefox\\firefox.exe\" -new-tab www.reddit.com"} # open reddit in new tab in firefox
      - {icon: "\udb81\udc4d",launch: "\"C:\\Program Files\\Mozilla Firefox\\firefox.exe\" -new-window www.reddit.com"} # open reddit in new window in firefox
      - {icon: "\udb81\udc4d",launch: "\"C:\\Program Files\\Mozilla Firefox\\firefox.exe\" -private-window www.reddit.com"} # open reddit in private window in firefox
```

<a id="description-of-options"></a>
## Descripción de las opciones
- **label:** Etiqueta del widget de aplicaciones.
- **class_name:** Nombre de clase CSS opcional para aplicar estilos al widget.
- **image_icon_size:** Tamaño en píxeles del icono cuando se usa una imagen.
- **app_list:** Lista de aplicaciones que se mostrarán en el widget. Cada aplicación es un diccionario con las siguientes claves:
  - **icon:** (Obligatorio) Icono de la aplicación. Puede ser un carácter Unicode (por ejemplo, `\uf0a2`), la ruta de una imagen (por ejemplo, `C:\\path\\to\\icon.png`) o el nombre de un icono que el sistema pueda resolver.
  - **launch:** (Obligatorio) Comando para iniciar la aplicación. Puede incluir argumentos; añade comillas correctamente cuando sea necesario.
  - **name:** (Opcional; valor predeterminado: `None`) Nombre de la aplicación que se muestra como ayuda emergente al pasar el cursor sobre el icono.
- **tooltip:** Valor booleano que activa o desactiva las ayudas emergentes con los nombres de las aplicaciones.

> [!NOTE]
> Si usas una imagen como icono, indica su ruta completa. Se recomienda usar imágenes pequeñas.

## Ejemplo de estilos
```css
.apps-widget {}
.apps-widget .widget-container {}
.apps-widget .widget-container .label { /*icons*/ }
```
