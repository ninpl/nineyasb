# Cómo contribuir

Gracias por querer colaborar con NineYASB v2. Esta guía resume cómo preparar el entorno, revisar los cambios y proponer mejoras.

## Requisitos

- Windows 10 u 11 (YASB solo funciona en Windows).
- Python 3.14 o posterior.
- Git.

## Preparar el entorno de desarrollo

1. Crea una bifurcación de este repositorio y clona la rama `v2`:

   ```bash
   git clone --branch v2 https://github.com/ninpl/nineyasb.git
   cd nineyasb
   ```

2. Instala las dependencias de desarrollo:

   ```bash
   python -m pip install -e ".[dev]"
   ```

3. Instala los hooks de pre-commit:

   ```bash
   pre-commit install
   ```

La carpeta [.vscode/](https://github.com/ninpl/nineyasb/tree/v2/.vscode) incluye ajustes y extensiones recomendadas para Ruff, Python, Pylance y depuración. VS Code puede sugerir su instalación al abrir el proyecto.

## Flujo de trabajo

El proyecto usa Ruff para formato y análisis, Pyright para los tipos, pre-commit para comprobaciones automáticas y GitHub Actions para la integración continua.

Antes de enviar cambios, ejecuta:

```bash
ruff format .
ruff check .
pyright
python -m pytest
```

Para aplicar correcciones automáticas de Ruff:

```bash
ruff check --fix .
```

Pyright usa la configuración estricta de `pyproject.toml`. Las pruebas también se ejecutan en cada solicitud de cambios. Las pruebas que comparan declaraciones `ctypes` con el SDK de Windows requieren Visual Studio o Build Tools con la carga **Desarrollo para el escritorio con C++**; sin ella se omiten localmente. Ejecuta `python -m pytest` para correr la suite completa; los resultados de CI también aparecen en cada solicitud de cambios.

## Qué cambios puedes proponer

- Correcciones de errores.
- Widgets o funciones nuevas.
- Mejoras de documentación.
- Mejoras de rendimiento.

Documenta los widgets nuevos en `docs/widgets/` y no edites `README.md` ni `schema.json`: el esquema se genera desde los modelos Pydantic y CI lo actualiza al publicar una versión. Si añades un widget, sigue la guía [Cómo crear un widget](Writing-Widget.md).

## Código generado con IA

Puedes usar herramientas de IA como apoyo, pero eres responsable de revisar y comprender cada línea, probar el resultado y respetar las convenciones del proyecto. Indica su uso en la descripción de la solicitud si generó una parte sustancial del cambio. Asegúrate también de que el resultado sea original y compatible con las licencias aplicables. Los cambios generados que no se hayan revisado ni probado pueden rechazarse.

## Enviar cambios

Abre una solicitud de cambios contra la rama `v2`, describe el problema y la solución, e incluye pruebas cuando corresponda. Usa mensajes de commit claros, atiende las observaciones de revisión y evita agrupar cambios que no guarden relación.
