# NineYASB Cloud

NineYASB Cloud guarda una copia de tu configuración en línea para que puedas recuperarla más adelante, por ejemplo tras reinstalar Windows o para compartir el mismo diseño entre equipos.

La configuración se empaqueta y cifra en tu PC antes de subirla. NineYASB Cloud viene integrado en la aplicación; puedes usar la ventana o la CLI.

## Requisitos

Necesitas una cuenta y una suscripción activa. Puedes crearla en [cloud.yasb.dev](https://cloud.yasb.dev).

Si vence la suscripción, durante 14 días aún podrás iniciar sesión y restaurar copias existentes, pero no crear nuevas. Después, las copias guardadas se eliminan. Se envía un aviso por correo antes de la fecha límite. Si vuelves a suscribirte antes, se recuperan.

## Iniciar sesión

Abre NineYASB Cloud y pulsa **Iniciar sesión**. El navegador mostrará un código breve. Antes de aprobar, comprueba que coincida con el que aparece en la aplicación. Si no coincide, cierra la página.

Al aprobarlo, la aplicación inicia sesión y la conserva hasta que cierres sesión.

![Inicio de sesión](assets/b770ea1a-a670-4d6e-9acb-484d9762fa56.png)

## Lista de copias

Tras iniciar sesión aparecen las copias, de la más reciente a la más antigua. Cada fila muestra la nota, la fecha, el tamaño, el equipo de origen y la versión de YASB.

Un escudo indica que la copia es privada. El icono de compartir resaltado indica que tiene un enlace público. En la parte inferior se muestran la cuenta, el plan y el espacio usado.

![Lista de copias](assets/738bd466-81a9-4322-aaef-57ea3626df3a.png)

## Crear una copia

Pulsa **Crear copia ahora**. Puedes añadir una nota de hasta 100 caracteres para reconocerla. Si la dejas vacía, se usa el nombre del equipo.

La aplicación empaqueta y cifra la carpeta de configuración antes de subirla. Los registros, la caché y los archivos temporales se excluyen automáticamente.

## Copia automática

Activa **Copia automática** en los ajustes para crear una copia después de modificar la configuración. La aplicación espera a que termines de editar para no generar una copia por cada cambio.

### Cómo se comprueban los cambios

Al activar esta opción se crea una tarea programada de Windows llamada **NineYASB Cloud Automatic Backup**, que se ejecuta cada cinco minutos. Cada ejecución es un proceso breve: revisa la carpeta de configuración, decide si debe hacer algo y termina. Normalmente no accede a la red.

La comprobación registra el tamaño y la fecha de modificación de cada archivo que incluiría una copia; no lee su contenido. Solo se sube una copia cuando la lista de archivos permanece igual en dos comprobaciones consecutivas y ese estado aún no se ha guardado. Por eso la copia aparece entre cinco y diez minutos después del último cambio.

Las copias automáticas usan el nombre del equipo seguido de `(auto)`.

### Cuándo no se crea una copia

Después de crear una copia manual o restaurar una, el siguiente chequeo no vuelve a subir el mismo estado.

Si el equipo está apagado o suspendido, o si no has iniciado sesión, la tarea no se ejecuta. La siguiente oportunidad será cuando el equipo esté disponible. La tarea permanece activa mientras cierras sesión.

Si no hay conexión o falla la carga, no se marca el estado como guardado; una comprobación posterior lo intentará de nuevo.

La tarea permite ejecutarse con batería para que Windows no la omita en portátiles.

### Suscripción

La copia automática requiere una suscripción activa. Si vence, la siguiente comprobación desactiva la opción, elimina la tarea y muestra un aviso con un enlace a tu cuenta. Si no hay conexión o el servicio está en mantenimiento, la preferencia no cambia.

## Restaurar una copia

Elige una copia, abre **Acciones** y pulsa **Restaurar**.

La carpeta actual se reemplaza por la de la copia; los cambios posteriores a esa copia se eliminan. Antes de empezar, NineYASB guarda una copia local de la configuración actual. Si la restauración falla, recupera esa copia automáticamente. Conserva las cinco copias locales más recientes.

NineYASB se cierra durante la restauración y vuelve a iniciarse al terminar. Si no se abre automáticamente, ejecuta `yasbc start`.

## Guardar una copia sin restaurarla

Elige **Guardar una copia** y selecciona una carpeta. Los archivos se guardan en una subcarpeta con la fecha de la copia, sin sobrescribir los archivos que ya existan. Es la forma recomendada de recuperar un solo archivo antiguo.

## Compartir una copia

**Compartir públicamente** crea un enlace que permite descargar la copia. Recuerda que contiene la configuración completa. Si incluye claves API, tokens o contraseñas, quienes tengan el enlace también podrán verlos. Comparte una copia preparada para ese fin, no la que usas a diario.

Después de compartir, la fila ofrece **Copiar enlace** y **Dejar de compartir**. Al dejar de compartir, el enlace se invalida inmediatamente.

## Archivos excluidos

Los registros, la caché y los archivos temporales se omiten, al igual que carpetas como `.git`, `.venv` y `node_modules`.

En **Archivos excluidos** puedes añadir hasta 100 reglas, de hasta 200 caracteres cada una:

- Una regla sin barras coincide con el nombre del archivo en cualquier carpeta. `*.env` excluye todos los archivos `.env`.
- Una regla con barra coincide con la ruta. `secretos/*` excluye el contenido de la carpeta `secretos`.
- Las reglas no distinguen mayúsculas de minúsculas.

`config.yaml` y `styles.css` siempre se incluyen. Pulsa **Vista previa** para comprobar qué archivos excluirían tus reglas.

![Archivos excluidos](assets/b08a5c71-84bc-4bea-a07e-0fc52791d113.png)

## Otros ajustes

**Registro detallado** añade más información al registro. Déjalo desactivado salvo que estés investigando un problema o te pidan los registros.

**Archivo de registro** muestra la ruta del registro y abre su carpeta.

## Línea de comandos

Las mismas funciones están disponibles en `yasbc cloud`:

```powershell
yasbc cloud --help
```

### Comandos

- `auth`: inicia sesión en el navegador.
- `logout`: cierra sesión en este equipo.
- `status`: muestra cuenta, plan y uso.
- `list`: lista las copias.
- `backup`: crea una copia ahora.
- `restore`: reemplaza la configuración por una copia.
- `save`: guarda la copia en una carpeta sin restaurarla.
- `delete`: elimina una copia de NineYASB Cloud.
- `share`: publica una copia e imprime el enlace.
- `unshare`: deja de compartirla.

### Identificar una copia

Los comandos que actúan sobre una copia aceptan `latest` o el identificador que muestra `yasbc cloud list`. Puedes usar el identificador corto:

```powershell
yasbc cloud list
yasbc cloud restore latest
```

### Ejemplos

Inicia sesión y comprueba la cuenta:

```powershell
yasbc cloud auth
yasbc cloud status
```

Crea una copia con una nota:

```powershell
yasbc cloud backup --note "antes de cambiar al tema oscuro"
```

Guarda una copia en una carpeta sin restaurarla:

```powershell
yasbc cloud save latest --output D:\CopiasYASB
```

Comparte y deja de compartir una copia:

```powershell
yasbc cloud share latest
yasbc cloud unshare latest
```

Elimina una copia de forma permanente:

```powershell
yasbc cloud delete latest
```

## Ubicación de los archivos

Las copias descargadas se guardan en la carpeta temporal del sistema y luego se extraen a la ubicación de configuración de YASB. Las copias de recuperación locales están en una subcarpeta de NineYASB Cloud dentro de esa configuración.

## Preguntas comunes

**¿Puedo abrir NineYASB Cloud sin iniciar sesión?** Sí. Puedes consultar la ventana y los ajustes; inicia sesión para administrar las copias en línea.

**¿Qué pasa si restauro y me arrepiento?** La configuración sustituida se guarda localmente antes de restaurar. Esa copia está disponible en la carpeta de recuperación.

**¿Las copias se cifran?** Sí. Se cifran en el equipo antes de subirlas.

**¿Puedo compartir una copia?** Sí, pero el enlace da acceso a todos los archivos que incluya. Revisa antes si contienen secretos.
