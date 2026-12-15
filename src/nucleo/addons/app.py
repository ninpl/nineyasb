"""The Addons window's entry point."""

import logging
import os
import sys
from functools import partial

from PyQt6 import sip
from PyQt6.QtCore import Q_ARG, QMetaObject, Qt, QTimer, QUrl
from PyQt6.QtGui import QGuiApplication, QIcon, QWindow
from PyQt6.QtNetwork import QLocalServer, QLocalSocket
from PyQt6.QtQml import QQmlComponent, QQmlEngine, qmlRegisterSingletonType, qmlRegisterUncreatableType

from nucleo.addons.window import Addons
from nucleo.aplicacion.registro import inicializar_registro
from nucleo.aplicacion.instancia_unica import bloqueo_instancia_unica
from nucleo.utils.markdown import Markdown
from nucleo.utils.system import app_data_path
from nucleo.utils.win32.bindings.user32 import AllowSetForegroundWindow
from nucleo.utils.win32.constants import ASFW_ANY
from nucleo.utils.win32.dwm import enable_mica
from nucleo.utils.win32.window_frame import extend_into_title_bar
from nucleo.utils.win32.window_place import show_in_place
from entorno import set_defaults
from ajustes import APP_ICON, QML_IMPORT_PATH

PIPE_NAME = "yasb_addons"
LINK = "yasb-addons://"


def _linked_addon() -> str:
    link = next((arg for arg in sys.argv[1:] if arg.casefold().startswith(LINK)), "")
    return link[len(LINK) :].strip("/").casefold()


def _send_to_open_window() -> bool:
    try:
        with open(rf"\\.\pipe\{PIPE_NAME}", "wb") as pipe:
            AllowSetForegroundWindow(ASFW_ANY)
            pipe.write(_linked_addon().encode() + b"\n")
    except OSError:
        return False
    return True


class _LinkServer(QLocalServer):
    def __init__(self, window: QWindow) -> None:
        super().__init__(window)
        self._window = window
        self.newConnection.connect(self._accept)
        if not self.listen(PIPE_NAME):
            logging.warning("Could not listen for addon links: %s", self.errorString())

    def _accept(self) -> None:
        if socket := self.nextPendingConnection():
            socket.readyRead.connect(partial(self._read, socket))
            socket.disconnected.connect(socket.deleteLater)

    def _read(self, socket: QLocalSocket) -> None:
        addon_id = bytes(socket.readAll()).decode(errors="replace").strip()
        self._window.setWindowStates(self._window.windowStates() & ~Qt.WindowState.WindowMinimized)
        self._window.raise_()
        self._window.requestActivate()
        QMetaObject.invokeMethod(self._window, "openAddon", Q_ARG(str, addon_id))


def main() -> int:
    inicializar_registro(path=str(app_data_path("addons/addons.log")), app="YASB Addons")
    set_defaults()
    app = QGuiApplication([*sys.argv, "-style", "FluentWinUI3"])
    app.setApplicationName("YASB Addons")
    app.setWindowIcon(QIcon(APP_ICON))

    qmlRegisterUncreatableType(Addons, "Yasb", 1, 0, "Addons is created by the Addons window", "Addons")
    qmlRegisterSingletonType(Markdown, "Yasb", 1, 0, lambda _engine, _script_engine: Markdown(), "Markdown")

    addons = Addons()
    engine = QQmlEngine()
    engine.addImportPath(QML_IMPORT_PATH)
    component = QQmlComponent(
        engine, QUrl.fromLocalFile(os.path.join(QML_IMPORT_PATH, "Yasb", "Addons", "AddonsWindow.qml"))
    )
    section = "installed" if "--installed" in sys.argv else "all"
    window = component.createWithInitialProperties(
        {
            "addons": addons,
            "startSection": section,
            "startAddon": _linked_addon(),
            "iconSource": QUrl.fromLocalFile(APP_ICON),
        }
    )
    if not isinstance(window, QWindow):
        logging.error("Could not open the Addons window: %s", [error.toString() for error in component.errors()])
        return 1
    addons.setParent(window)
    window.setProperty("mica", enable_mica(int(window.winId())))
    extend_into_title_bar(window)
    show_in_place(window, "Addons")
    _LinkServer(window)
    QTimer.singleShot(0, addons.refresh)
    result = app.exec()
    addons.wait()
    # Deleted before Python shuts down
    sip.delete(window)
    sip.delete(engine)
    return result


if __name__ == "__main__":
    if _send_to_open_window():
        sys.exit(0)
    with bloqueo_instancia_unica("yasb_addons"):
        sys.exit(main())
