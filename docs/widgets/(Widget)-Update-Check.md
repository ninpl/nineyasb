# Widget: Comprobación de actualizaciones
Comprueba actualizaciones de Windows, Winget y Scoop.

> [!IMPORTANT]
> - Para comprobar actualizaciones con Winget, debes instalarlo y configurarlo. Consulta la [documentación de Winget](https://learn.microsoft.com/en-us/windows/package-manager/winget/).
> - Para comprobar actualizaciones con Scoop, debes instalarlo y configurarlo. Consulta [Scoop](https://scoop.sh/).
> - Puedes activar o desactivar cada fuente por separado.

## Opciones

<a id="windows-update-options"></a>
### Opciones de Windows Update

| Opción | Tipo | Predeterminado | Descripción |
|-----------------|---------|------------|--------------------------------------------------------------|
| `enabled`       | boolean | `false`    | Activa la comprobación de Windows Update.                              |
| `label`         | string  | `'{count}'`| Plantilla de texto de la etiqueta. `{count}` se sustituye por la cantidad de actualizaciones. |
| `tooltip`       | boolean | `true`     | Si se debe mostrar el tooltip al pasar el cursor.                        |
| `interval`      | integer | `1440`     | Intervalo de comprobación en minutos (de 30 a 10 080).                     |
| `exclude`       | list    | `[]`       | Lista de actualizaciones que se excluyen, según su nombre.           |

<a id="winget-update-options"></a>
### Opciones de Winget

| Opción | Tipo | Predeterminado | Descripción |
|-----------------|---------|------------|--------------------------------------------------------------|
| `enabled`       | boolean | `false`    | Activa la comprobación de actualizaciones de paquetes de Winget.                       |
| `label`         | string  | `'{count}'`| Plantilla de texto de la etiqueta. `{count}` se sustituye por la cantidad de actualizaciones. |
| `tooltip`       | boolean | `true`     | Si se debe mostrar el tooltip al pasar el cursor.                        |
| `interval`      | integer | `240`      | Intervalo de comprobación en minutos (de 10 a 10 080).                     |
| `exclude`       | list    | `[]`       | Lista de paquetes que se excluirán (se compara con el nombre y el identificador).   |

<a id="scoop-update-options"></a>
### Opciones de Scoop

| Opción | Tipo | Predeterminado | Descripción |
|-----------------|---------|------------|--------------------------------------------------------------|
| `enabled`       | boolean | `false`    | Activa la comprobación de actualizaciones de paquetes de Scoop.                        |
| `label`         | string  | `'{count}'`| Plantilla de texto de la etiqueta. `{count}` se sustituye por la cantidad de actualizaciones. |
| `tooltip`       | boolean | `true`     | Si se debe mostrar el tooltip al pasar el cursor.                        |
| `interval`      | integer | `240`      | Intervalo de comprobación en minutos (de 10 a 10 080).                     |
| `exclude`       | list    | `[]`       | List of packages to exclude (matched against name).          |

## Acciones al hacer clic
- **Clic izquierdo** en el contenedor de Winget: abre una terminal para actualizar todos los paquetes detectados de Winget.
- **Clic izquierdo** en el contenedor de Scoop: abre una terminal para actualizar todos los paquetes detectados de Scoop.
- **Clic izquierdo** en el contenedor de Windows Update: abre la configuración de Windows Update.
- **Clic derecho** en cualquier contenedor: vuelve a comprobar esa fuente inmediatamente.

<a id="example-configuration"></a>
## Ejemplo de configuración

```yaml
update_check:
  type: "yasb.update_check.UpdateCheckWidget"
  options:
    windows_update:
      enabled: true
      label: "<span>\uf0ab</span> {count}"
      interval: 1440
      exclude: []
    winget_update:
      enabled: true
      label: "<span>\uf0ab</span> {count}"
      interval: 240
      exclude: ["Microsoft.Edge"]
    scoop_update:
      enabled: true
      label: "<span>\uf0ab</span> {count}"
      interval: 240
      exclude: []
```

## Estilos disponibles
```css
.update-check-widget {}
.update-check-widget .widget-container {}
.update-check-widget .widget-container.winget {}
.update-check-widget .widget-container.scoop {}
.update-check-widget .widget-container.windows {}
.update-check-widget .widget-container.paired-left {}
.update-check-widget .widget-container.paired-right {}
.update-check-widget .label {}
.update-check-widget .icon {}
```

<a id="state-classes"></a>
### Clases de estado

Cuando hay dos o más contenedores de fuentes visibles, cada uno recibe clases de posición según sus contenedores vecinos:

- `paired-left`: tiene un contenedor visible a su izquierda.
- `paired-right`: tiene un contenedor visible a su derecha.

Así puedes añadir margen únicamente en los lados que están junto a otro contenedor y mantener intactos los bordes exteriores.

| Visible Sources | winget | scoop | windows |
|---|---|---|---|
| all 3 | `paired-right` | `paired-left paired-right` | `paired-left` |
| winget + windows | `paired-right` | - | `paired-left` |
| winget + scoop | `paired-right` | `paired-left` | - |
| scoop + windows | - | `paired-right` | `paired-left` |
| 1 only | (none) | (none) | (none) |

Ejemplo:

```css
.update-check-widget .widget-container.paired-left {
    margin-left: 4px;
}
.update-check-widget .widget-container.paired-right {
    margin-right: 4px;
}
```

## Ejemplo
```css
.update-check-widget {
    padding: 0 4px;
}
.update-check-widget .icon {
    font-size: 14px;
}
.update-check-widget .widget-container.winget,
.update-check-widget .widget-container.scoop,
.update-check-widget .widget-container.windows {
    background: #6549e6;
    margin: 6px 2px;
    border-radius: 4px;
    border: 1px solid #8267ff;
}

.update-check-widget .widget-container.paired-left {
    margin-left: 2px;
}
.update-check-widget .widget-container.paired-right {
    margin-right: 2px;
}
.update-check-widget .widget-container.windows {
    background: #3353e4;
    border: 1px solid #5574fc;
}
.update-check-widget .widget-container.scoop {
    background: #2b9e78;
    border: 1px solid #4ac59c;
}
.update-check-widget .widget-container.winget .icon,
.update-check-widget .widget-container.scoop .icon,
.update-check-widget .widget-container.windows .icon {
    color: #ffffff;
    margin: 0 1px 0 6px;
}
.update-check-widget .widget-container.winget .label,
.update-check-widget .widget-container.scoop .label,
.update-check-widget .widget-container.windows .label {
    margin: 0 6px 0 1px;
    color: #ffffff;
    font-weight: 600;
    font-size: 14px;
}
```
