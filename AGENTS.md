# Instrucciones del repositorio NineYASB v2

## Alcance del checkout

- Este checkout contiene la rama `v2`, basada en YASB v2.
- La rama `main` contiene NineYASB/YASB v3 y se trabaja desde otro checkout. No modificarla desde aquí.
- No modificar la configuración de YASB del usuario ni publicar datos locales.
- No crear commits ni publicar cambios sin una instrucción expresa.

## Convenciones de idioma

- Desarrollar el código de NineYASB en español técnico natural.
- Usar PascalCase para clases, snake_case para funciones y variables, y MAYUSCULAS_CON_GUIONES_BAJOS para constantes.
- Evitar tildes en identificadores; escribirlas correctamente en comentarios, mensajes y documentación.
- Mantener la terminología uniforme entre núcleo, servicios, interfaz, widgets y documentación.

## Contratos que se conservan

No traducir ni alterar sin una migración explícita:

- APIs de Qt/PyQt, métodos sobrescritos, señales y nombres de propiedades usados por animaciones.
- APIs de Windows, WinRT, watchdog y otras dependencias.
- Identificadores requeridos por Python, rutas de recursos y protocolos entre procesos.
- Claves públicas de configuración, valores esperados por widgets y nombres de dependencias.
- APIs documentadas para extensiones; si cambia su nombre, mantener adaptadores compatibles.

## Forma de trabajo

- Inspeccionar las referencias y el comportamiento antes de renombrar símbolos.
- Actualizar todos los consumidores y revisar llamadas dinámicas, imports, QML, CSS, recursos y pruebas.
- Evitar sustituciones globales sin contexto; verificar los cambios con búsquedas específicas.
- Trabajar por fases: núcleo, servicios, configuración, interfaz/QML, infraestructura común de widgets, widgets individuales y documentación.
- Usar Python 3.15 del entorno local: `.venv\Scripts\python.exe`.
- Tras cada bloque, ejecutar `python -m compileall -q src tests` y las pruebas pertinentes; ejecutar la suite completa al cerrar una fase.
- No desactivar pruebas para ocultar regresiones.