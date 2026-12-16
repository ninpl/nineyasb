<p align="center">
    <picture>
      <source media="(prefers-color-scheme: light)" srcset="./docs/assets/readme/hero-light.png" />
      <img src="./docs/assets/readme/hero-dark.png" alt="NineYASB" />
    </picture>
</p>
<h1 align="center">NineYASB v2</h1>
<p align="center">Barra de estado configurable para Windows, escrita en Python, con widgets, temas y opciones de personalización.</p>

<p align="center">
  <a href="docs/Installation.md">Instalación</a> ·
  <a href="docs/Configuration.md">Configuración</a> ·
  <a href="docs/Styling.md">Temas y estilos</a> ·
  <a href="docs/FAQ.md">Preguntas frecuentes</a> ·
  <a href="https://github.com/amnweb/yasb-themes">Temas de la comunidad</a> ·
  <a href="https://discord.gg/qkeunvBFgX">Discord</a>
</p>

## Acerca del proyecto

NineYASB mantiene la rama v2 de YASB con una interfaz y documentación en español. Esta rama sigue basada en YASB v2; la rama `main` de este repositorio contiene la línea v3. Consulta [cómo instalar desde el código fuente](docs/Installation.md) y la [guía de configuración](docs/Configuration.md).

## Instalación rápida desde el código fuente

Requisitos: Windows 10 u 11 y Python 3.14 o posterior. Desde PowerShell, clona la rama `v2`, crea un entorno virtual e instala el proyecto:

```powershell
git clone --branch v2 https://github.com/ninpl/nineyasb.git
cd nineyasb
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
python .\src\principal.py
```

Si `py -3.15` no está disponible en tu equipo, sustituye ese comando por la ruta al ejecutable de Python 3.15. El asistente inicial crea `config.yaml` y `styles.css` en la carpeta de configuración de YASB. Consulta la [guía de instalación](docs/Installation.md) para más opciones.

## Widgets

Cada enlace abre la documentación incluida en este repositorio:

| Widget | Descripción |
| --- | --- |
| [Ventana activa](<docs/widgets/(Widget)-Active-Windows-Title.md>) | Muestra el título de la ventana activa. |
| [Aplicaciones](<docs/widgets/(Widget)-Applications.md>) | Abre aplicaciones configuradas. |
| [Visualizador de audio](<docs/widgets/(Widget)-Audio-Visualizer.md>) | Visualiza el audio de salida del sistema. |
| [Batería](<docs/widgets/(Widget)-Battery.md>) | Muestra el estado y la carga de la batería. |
| [Bluetooth](<docs/widgets/(Widget)-Bluetooth.md>) | Muestra el estado de Bluetooth y los dispositivos. |
| [Brillo](<docs/widgets/(Widget)-Brightness.md>) | Consulta y ajusta el brillo de las pantallas. |
| [Cava](<docs/widgets/(Widget)-Cava.md>) | Muestra un visualizador de audio Cava. |
| [Uso de Claude](<docs/widgets/(Widget)-Claude-Usage.md>) | Consulta el uso de Claude. |
| [Uso de Codex](<docs/widgets/(Widget)-Codex-Usage.md>) | Consulta los límites y el uso de Codex. |
| [Copilot](<docs/widgets/(Widget)-Copilot.md>) | Muestra estadísticas de GitHub Copilot. |
| [CPU](<docs/widgets/(Widget)-CPU.md>) | Muestra el uso y la información del procesador. |
| [Reloj](<docs/widgets/(Widget)-Clock.md>) | Muestra la hora, la fecha, alarmas y temporizadores. |
| [Centro de control](<docs/widgets/(Widget)-Control-Center.md>) | Agrupa accesos rápidos, controles y ajustes del sistema. |
| [Personalizado](<docs/widgets/(Widget)-Custom.md>) | Permite crear widgets personalizados. |
| [Disco](<docs/widgets/(Widget)-Disk.md>) | Muestra el espacio utilizado en los discos. |
| [No molestar](<docs/widgets/(Widget)-Dnd.md>) | Consulta y cambia el modo de concentración de Windows. |
| [GitHub](<docs/widgets/(Widget)-Github.md>) | Muestra notificaciones de GitHub. |
| [Modo de teclas GlazeWM](<docs/widgets/(Widget)-GlazeWM-Binding-Mode.md>) | Indica el modo de teclas de GlazeWM. |
| [Dirección de mosaico GlazeWM](<docs/widgets/(Widget)-GlazeWM-Tiling-Direction.md>) | Muestra la dirección de mosaico de GlazeWM. |
| [Espacios de trabajo GlazeWM](<docs/widgets/(Widget)-GlazeWM-Workspaces.md>) | Muestra los espacios de trabajo de GlazeWM. |
| [Monitor de glucosa](<docs/widgets/(Widget)-Glucose-Monitor.md>) | Consulta datos de glucosa de Nightscout. |
| [Agrupador](<docs/widgets/(Widget)-Grouper.md>) | Agrupa varios widgets en un contenedor. |
| [GPU](<docs/widgets/(Widget)-GPU.md>) | Muestra uso, temperatura y memoria de la GPU. |
| [Inicio](<docs/widgets/(Widget)-Home.md>) | Menú personalizable de accesos directos. |
| [Control de Komorebi](<docs/widgets/(Widget)-Komorebi-Control.md>) | Permite controlar Komorebi. |
| [Diseño de Komorebi](<docs/widgets/(Widget)-Komorebi-Layout.md>) | Muestra el diseño actual de Komorebi. |
| [Pila de Komorebi](<docs/widgets/(Widget)-Komorebi-Stack.md>) | Muestra las ventanas de la pila actual. |
| [Espacios de trabajo Komorebi](<docs/widgets/(Widget)-Komorebi-Workspaces.md>) | Muestra los espacios de trabajo de Komorebi. |
| [Idioma](<docs/widgets/(Widget)-Language.md>) | Muestra y permite cambiar el idioma de entrada. |
| [Launchpad](<docs/widgets/(Widget)-Launchpad.md>) | Organiza accesos rápidos a aplicaciones. |
| [Monitor de hardware Libre](<docs/widgets/(Widget)-Libre-HW-Monitor.md>) | Muestra sensores de Libre Hardware Monitor. |
| [Multimedia](<docs/widgets/(Widget)-Media.md>) | Muestra información y controles multimedia. |
| [Multimedia compacto](<docs/widgets/(Widget)-Media-Lite.md>) | Reproductor multimedia compacto. |
| [Memoria](<docs/widgets/(Widget)-Memory.md>) | Muestra el uso de memoria. |
| [Micrófono](<docs/widgets/(Widget)-Microphone.md>) | Muestra y controla el micrófono. |
| [Notas](<docs/widgets/(Widget)-Notes.md>) | Crea y administra notas. |
| [Notificaciones](<docs/widgets/(Widget)-Notifications.md>) | Muestra las notificaciones de Windows. |
| [OBS](<docs/widgets/(Widget)-Obs.md>) | Muestra información de OBS Studio. |
| [Open-Meteo](<docs/widgets/(Widget)-Open-Meteo.md>) | Consulta la previsión meteorológica de Open-Meteo. |
| [Pomodoro](<docs/widgets/(Widget)-Pomodoro.md>) | Temporizador Pomodoro. |
| [Menú de energía](<docs/widgets/(Widget)-Power-Menu.md>) | Ofrece opciones de energía y sesión. |
| [Plan de energía](<docs/widgets/(Widget)-Power-Plan.md>) | Muestra y cambia el plan de energía. |
| [Acceso rápido](<docs/widgets/(Widget)-Quick-Launch.md>) | Buscador configurable con proveedores y acciones. |
| [Papelera](<docs/widgets/(Widget)-Recycle-Bin.md>) | Muestra y administra la papelera de reciclaje. |
| [Monitor de servidores](<docs/widgets/(Widget)-Server-Monitor.md>) | Comprueba el estado de servidores. |
| [Bandeja del sistema](<docs/widgets/(Widget)-Systray.md>) | Muestra iconos del área de notificación. |
| [Barra de tareas](<docs/widgets/(Widget)-Taskbar.md>) | Muestra y administra aplicaciones abiertas. |
| [Tareas](<docs/widgets/(Widget)-Todo.md>) | Organiza tareas y listas pendientes. |
| [Tráfico de red](<docs/widgets/(Widget)-Traffic.md>) | Muestra el tráfico de red. |
| [Actualizaciones](<docs/widgets/(Widget)-Update-Check.md>) | Comprueba actualizaciones de Windows, Winget y Scoop. |
| [Visual Studio Code](<docs/widgets/(Widget)-VSCode.md>) | Muestra espacios de trabajo recientes de VS Code. |
| [Volumen](<docs/widgets/(Widget)-Volume.md>) | Consulta y controla el volumen del sistema. |
| [Fondos de pantalla](<docs/widgets/(Widget)-Wallpapers.md>) | Administra los fondos de pantalla. |
| [Tiempo](<docs/widgets/(Widget)-Weather.md>) | Muestra las condiciones meteorológicas. |
| [WHKD](<docs/widgets/(Widget)-Whkd.md>) | Muestra el modo de atajos de WHKD. |
| [Wi-Fi](<docs/widgets/(Widget)-WiFi.md>) | Muestra el estado y las redes Wi-Fi disponibles. |
| [Controles de ventana](<docs/widgets/(Widget)-Window-Controls.md>) | Minimiza, maximiza y cierra la ventana activa. |
| [Selector de ventanas](<docs/widgets/(Widget)-Window-Switcher.md>) | Cambia rápidamente entre aplicaciones abiertas. |
| [Escritorios virtuales](<docs/widgets/(Widget)-Windows-Desktops.md>) | Administra los escritorios virtuales de Windows. |

## Documentación

- [Instalación](docs/Installation.md)
- [Configuración](docs/Configuration.md)
- [Atajos de teclado](docs/Keybindings.md)
- [Estilos y temas](docs/Styling.md)
- [CLI](docs/CLI.md)
- [Preguntas frecuentes](docs/FAQ.md)
- [Cómo contribuir](docs/Contributing.md)
- [Cómo crear widgets](docs/Writing-Widget.md)

## Comunidad y contribuciones

Puedes informar de problemas o proponer cambios en la sección [Issues](https://github.com/ninpl/nineyasb/issues). Los temas de la comunidad se mantienen en el repositorio externo [yasb-themes](https://github.com/amnweb/yasb-themes).
