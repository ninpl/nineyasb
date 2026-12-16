# CLI de NineYASB

La CLI permite administrar la barra desde PowerShell o desde otra terminal. El ejecutable se llama `yasbc`.

## Uso

```powershell
yasbc [comando] [opciones]
```

## Comandos

| Comando | Función |
| --- | --- |
| `start` | Inicia la barra. |
| `stop` | Cierra YASB. |
| `enable-autostart` | Activa el inicio automático. |
| `disable-autostart` | Desactiva el inicio automático. |
| `enable-crash-dumps` | Pide a Windows que guarde volcados si YASB se bloquea. |
| `disable-crash-dumps` | Deja de guardar volcados. |
| `reload` | Recarga la configuración. |
| `monitor-information` | Muestra información de las pantallas conectadas. |
| `hide-bar` / `show-bar` | Oculta o muestra la barra. |
| `toggle-bar` | Alterna la visibilidad de la barra. |
| `update` | Busca e instala una actualización disponible. |
| `set-channel` | Cambia el canal (`stable` o `preview`). |
| `migrate-config` | Busca opciones obsoletas en la configuración y ofrece migrarlas. |
| `log` | Muestra los registros en tiempo real. |
| `reset` | Restaura los archivos de configuración y limpia la caché. |
| `config-dir` | Abre la carpeta de configuración en el Explorador. |
| `cloud` | Administra copias de seguridad de YASB Cloud. Consulta [YASB Cloud](Cloud.md). |
| `help` | Muestra la ayuda. |

## Opciones

- `-h`, `--help`: muestra la ayuda.
- `-v`, `--version`: muestra las versiones de YASB y de la CLI.
- `-c`, `--config`: imprime la ruta completa de la carpeta de configuración.
- `-s`, `--silent`: oculta los mensajes normales de `start`, `stop` y `reload`.
- `-f`, `--force`: fuerza el cierre; se usa con `stop`.
- `-s`, `--screen`: indica la pantalla para `show-bar`, `hide-bar` o `toggle-bar`.

## Inicio automático

```powershell
yasbc enable-autostart
yasbc disable-autostart
```

Para usar el Programador de tareas de Windows:

```powershell
yasbc enable-autostart --task
yasbc disable-autostart --task
```

Crear una tarea requiere privilegios de administrador.

## Volcados de errores

Si YASB se cierra de forma inesperada y no deja información útil en el registro, puedes pedir a Windows que guarde un volcado de memoria:

```powershell
yasbc enable-crash-dumps
yasbc disable-crash-dumps
```

Los archivos se guardan en la carpeta `dumps` de la configuración y se conservan los cinco más recientes. Al comunicar un bloqueo, adjunta el último `.dmp` y `yasb.log`. Activar o desactivar esta función requiere privilegios de administrador. Un volcado de memoria puede incluir claves y tokens presentes en la configuración.

## Mostrar u ocultar la barra

```powershell
yasbc hide-bar
yasbc hide-bar --screen <nombre_pantalla>
yasbc show-bar
yasbc show-bar --screen <nombre_pantalla>
yasbc toggle-bar
yasbc toggle-bar --screen <nombre_pantalla>
```

Para buscar actualizaciones:

```powershell
yasbc update
```

## Restablecer YASB

```powershell
yasbc reset
```

El restablecimiento elimina la configuración y limpia la caché. Guarda una copia de tus archivos si quieres conservarlos.

## Cambiar el canal de actualizaciones

```powershell
yasbc set-channel preview
```

## Abrir la carpeta de configuración

Imprime la ruta o abre la carpeta en el Explorador:

```powershell
yasbc --config
yasbc config-dir
```

## Ver registros en tiempo real

```powershell
yasbc log
```

Para obtener más detalles, establece `debug: true` en `config.yaml`. Pulsa `Ctrl+C` para salir del visor.

## Migrar una configuración antigua

```powershell
yasbc migrate-config
```

La herramienta informa qué opciones cambiará y pide confirmación antes de aplicarlo. Antes de editar, crea una copia `config.yaml.bak`.
