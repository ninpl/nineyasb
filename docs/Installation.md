# Instalación de NineYASB v2

NineYASB v2 es la rama `v2` de este repositorio. La rama `main` contiene YASB v3. Esta guía instala la versión v2 desde el código fuente para que no se confunda con los paquetes publicados por el proyecto original.

## Requisitos

- Windows 10 u 11.
- Python 3.14 o posterior. Se recomienda Python 3.15.
- Git.

La fuente Segoe Fluent Icons viene incluida en Windows 11. En Windows 10 puedes instalarla desde [Microsoft](https://aka.ms/SegoeFluentIcons). Para temas personalizados se recomienda una fuente Nerd Font, por ejemplo [JetBrainsMono Nerd Font](https://github.com/ryanoasis/nerd-fonts/releases/latest/download/JetBrainsMono.zip).

## Instalar desde el código fuente

Abre PowerShell y ejecuta:

```powershell
git clone --branch v2 https://github.com/ninpl/nineyasb.git
cd nineyasb
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
python .\src\principal.py
```

Si el lanzador `py` no encuentra Python 3.15, crea el entorno con la ruta completa a `python.exe` de esa versión. No uses `python` sin comprobarlo si en tu equipo apunta a otra versión.

Para instalar herramientas de desarrollo y ejecutar las pruebas:

```powershell
python -m pip install -e ".[dev]"
python -m pytest -q
```

## Primera ejecución

En el primer inicio aparece el asistente de configuración. Este crea `config.yaml` y `styles.css` en la carpeta de usuario de YASB y prepara una barra inicial. La configuración habitual se guarda en `%USERPROFILE%\.config\yasb`, salvo que definas la variable `YASB_CONFIG_HOME`.

Para volver a ejecutar el asistente, usa `yasbc reset` o elimina los archivos de configuración de YASB. Ten cuidado: al borrarlos se pierden tus ajustes personales.

## Compilar un instalador

Para crear un instalador MSI desde el código fuente:

```powershell
python -m pip install -e ".[packaging]"
Set-Location .\src
python .\build.py build
python .\build.py bdist_msi
```

Los instaladores de Winget, Scoop o Chocolatey del proyecto original no son paquetes de NineYASB; esta guía no los presenta como método de instalación de esta bifurcación.
