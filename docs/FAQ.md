# Preguntas frecuentes

## Instalación y arranque

### ¿Qué versión de Python necesito?

NineYASB v2 requiere Python 3.14 o posterior. Usa un entorno virtual con la versión elegida y ejecuta `python src/principal.py` desde la carpeta del repositorio.

### ¿Por qué no aparecen los iconos?

El tema predeterminado usa Segoe Fluent Icons. Windows 11 la incluye; en Windows 10 debes instalarla desde [Microsoft](https://aka.ms/SegoeFluentIcons). Algunos temas también necesitan una Nerd Font. Reinicia NineYASB tras instalar fuentes.

### ¿Por qué no funciona el efecto de desenfoque?

Comprueba que los efectos de transparencia estén activos en Windows, que `blur_effect` esté habilitado en `config.yaml` y que los controladores gráficos estén actualizados.

### ¿Dónde se guardan la configuración y los registros?

De forma predeterminada, en `%USERPROFILE%\.config\yasb`. Ahí se encuentran `config.yaml`, `styles.css` y `yasb.log`. Si defines `YASB_CONFIG_HOME`, se usa la carpeta indicada por esa variable.

### ¿Cómo cambio la carpeta de configuración?

Define la variable de entorno `YASB_CONFIG_HOME` con la ruta que quieras y reinicia NineYASB.

### ¿Cómo restablezco la configuración?

Ejecuta `yasbc reset`. El asistente inicial volverá a aparecer en el siguiente inicio. Antes de restablecer, guarda una copia de `config.yaml` y `styles.css` si quieres conservarlos.

## Barra y widgets

### ¿Cómo cambio la posición de la barra?

En la configuración de la barra, cambia `alignment.position` a `top` o `bottom`.

### ¿Por qué no funciona el widget del tiempo?

El widget Open-Meteo necesita que configures una ubicación. Si usas otro widget meteorológico, revisa los requisitos de su proveedor y los valores que aparecen en la [documentación de widgets](../README.md#widgets).

### ¿Por qué no aparecen algunas aplicaciones en la barra de tareas?

El widget muestra ventanas visibles y puede aplicar filtros definidos en `config.yaml`. Comprueba sus opciones de exclusión.

## Actualizaciones y rendimiento

### ¿Cómo compruebo si hay actualizaciones?

El comprobador de actualizaciones consulta el canal configurado en `config.yaml`. También puedes ejecutar `yasbc update` si el servicio de actualización está disponible para tu instalación.

### ¿Por qué NineYASB tarda en iniciar o usa mucha CPU?

Un intervalo de actualización demasiado corto y muchos widgets en tiempo real pueden aumentar el uso de recursos. Revisa `update_interval` en los widgets y desactiva los que no utilices.

## Registros y diagnóstico

### ¿Cómo reviso errores?

Activa `debug: true` en `config.yaml` para ampliar el registro. Ejecuta `yasbc log` para ver mensajes en tiempo real o revisa `yasb.log` en la carpeta de configuración.

## Apariencia

### ¿Cómo personalizo el aspecto?

Edita `styles.css`. Por ejemplo:

```css
.yasb-bar { /* Barra principal */ }
.widget { /* Todos los widgets */ }
.clock-widget { /* Widget del reloj */ }
```

### ¿Por qué no se aplican mis reglas CSS?

Comprueba la sintaxis y usa las propiedades compatibles con el motor de estilos de Qt. Guarda el archivo y recarga NineYASB desde el icono de la bandeja o con `yasbc reload`.

## Ayuda

- [Documentación del repositorio](Home.md)
- [Issues de NineYASB](https://github.com/ninpl/nineyasb/issues)
- [Discord de la comunidad](https://discord.gg/qkeunvBFgX)
