from collections.abc import Callable
from functools import cache

from PyQt6.QtCore import QObject
from PyQt6.QtQml import QJSEngine, QQmlEngine, qmlRegisterSingletonType, qmlRegisterType, qmlRegisterUncreatableType

from nucleo.aplicacion.actualizacion.instalador import Updater
from nucleo.aplicacion.ventanas.acerca_de import About
from nucleo.bar.backdrop import Backdrop
from nucleo.bar.graphics_memory import GraphicsMemory
from nucleo.bar.window import BarContext
from nucleo.services.active_window.tracker import ActiveWindowTracker
from nucleo.services.audio_visualizer.levels import AudioLevels
from nucleo.services.battery.monitor import BatteryMonitor
from nucleo.services.bluetooth.monitor import BluetoothMonitor, DeviceList
from nucleo.services.brightness.control import DisplayBrightness, DisplayList
from nucleo.services.clock.time_zones import TimeZones
from nucleo.services.cpu.monitor import CpuMonitor
from nucleo.services.dnd.status import DoNotDisturb
from nucleo.services.github.notifications import GitHubNotifications
from nucleo.services.glazewm.binding_mode import GlazewmBindingModes
from nucleo.services.glazewm.tiling_direction import GlazewmTiling
from nucleo.services.glazewm.workspaces import GlazewmWorkspaceList
from nucleo.services.gpu.monitor import GpuMonitor
from nucleo.services.komorebi.workspaces import KomorebiWorkspacesModel
from nucleo.services.language.keyboard import KeyboardLanguage
from nucleo.services.launchpad.apps import LaunchpadApps, LaunchpadLayout
from nucleo.services.media.now_playing import NowPlaying
from nucleo.services.memory.monitor import MemoryMonitor
from nucleo.services.microphone.input import AudioInput
from nucleo.services.network.connections import NetworkConnections
from nucleo.services.network.wifi import WifiNetworkList, WifiNetworks
from nucleo.services.network_traffic.monitor import NetworkTrafficMonitor
from nucleo.services.notifications.center import NotificationCenter
from nucleo.services.obs.studio import ObsStudio
from nucleo.services.power_menu.session import PowerSession
from nucleo.services.power_mode.power_mode_api import PowerModes
from nucleo.services.power_plan.power_plan_api import PowerPlans
from nucleo.services.process.process import Process
from nucleo.services.quick_launch.search import QuickLaunchSearch, ResultModel
from nucleo.services.recycle_bin.recycle_bin_monitor import RecycleBin
from nucleo.services.server_monitor.service import ServerChecks
from nucleo.services.systray.model import IconList, SystrayModel
from nucleo.services.taskbar.apps import TaskbarApps
from nucleo.services.taskbar.thumbnail import WindowThumbnail
from nucleo.services.theme.mode import WindowsTheme
from nucleo.services.updates.monitor import AvailableUpdates
from nucleo.services.user.account import User
from nucleo.services.volume.output import AudioOutput
from nucleo.services.wallpapers.library import WallpaperLibrary
from nucleo.services.wallpapers.thumbnails import WallpaperThumbnail
from nucleo.services.weather.forecast import WeatherForecast
from nucleo.services.window_switcher.windows import WindowList
from nucleo.services.windows_desktops.desktops import VirtualDesktops
from nucleo.utils.environment import Environment
from nucleo.utils.file_store import FileStore
from nucleo.utils.hotkey import Hotkey
from nucleo.utils.markdown import Markdown
from nucleo.utils.notifier import Notifier

QML_URI = "Yasb"
# Qt registers types under a version
QML_VERSION = (1, 0)

QML_TYPES: tuple[type[QObject], ...] = (
    Backdrop,
    GraphicsMemory,
    TimeZones,
    Hotkey,
    ActiveWindowTracker,
    CpuMonitor,
    GpuMonitor,
    MemoryMonitor,
    NetworkTrafficMonitor,
    ServerChecks,
    GitHubNotifications,
    KomorebiWorkspacesModel,
    GlazewmWorkspaceList,
    GlazewmTiling,
    GlazewmBindingModes,
    QuickLaunchSearch,
    LaunchpadApps,
    NowPlaying,
    AudioOutput,
    AudioInput,
    KeyboardLanguage,
    NotificationCenter,
    DoNotDisturb,
    WindowsTheme,
    SystrayModel,
    BatteryMonitor,
    BluetoothMonitor,
    DisplayBrightness,
    NetworkConnections,
    WifiNetworks,
    WeatherForecast,
    AvailableUpdates,
    TaskbarApps,
    RecycleBin,
    ObsStudio,
    WindowThumbnail,
    WindowList,
    Process,
    AudioLevels,
    PowerSession,
    User,
    VirtualDesktops,
    WallpaperLibrary,
    WallpaperThumbnail,
)

QML_SINGLETONS: tuple[type[QObject], ...] = (Environment, FileStore, Notifier, PowerPlans, PowerModes, Markdown)

QML_UNCREATABLE_TYPES: tuple[type[QObject], ...] = (
    About,
    Updater,
    BarContext,
    DeviceList,
    DisplayList,
    IconList,
    WifiNetworkList,
    ResultModel,
    LaunchpadLayout,
)


@cache
def registrar_tipos_qml() -> None:
    major, minor = QML_VERSION
    for typ in QML_TYPES:
        qmlRegisterType(typ, QML_URI, major, minor, typ.__name__)
    for typ in QML_UNCREATABLE_TYPES:
        qmlRegisterUncreatableType(typ, QML_URI, major, minor, f"{typ.__name__} is created by YASB", typ.__name__)
    for typ in QML_SINGLETONS:
        qmlRegisterSingletonType(typ, QML_URI, major, minor, _singleton(typ), typ.__name__)


def _singleton(typ: type[QObject]) -> Callable[[QQmlEngine, QJSEngine], QObject]:
    # Each engine makes its own and owns it
    return lambda _engine, _script_engine: typ()
