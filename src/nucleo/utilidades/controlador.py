import logging
import os
import sys
import threading

from PyQt6.QtCore import QMetaObject, QProcess, Qt
from PyQt6.QtWidgets import QApplication

from nucleo.aplicacion import Aplicacion
from nucleo.consola.servidor import ManejadorTuberiaConsola
from nucleo.eventos.service import ServicioEventos

_reload_lock = threading.Lock()
_cli_pipe_handler: ManejadorTuberiaConsola | None = None


def reiniciar_aplicacion(msg: str = "Reloading Application..."):
    if not _reload_lock.acquire(blocking=False):
        logging.warning("Reload already in progress, ignoring additional reload request.")
        return
    try:
        logging.info(msg)
        if _cli_pipe_handler is not None:
            _cli_pipe_handler.detener_servidor_tuberia_consola()

        app = QApplication.instance()
        if isinstance(app, Aplicacion):
            if app.loop and app.close_event:
                app.loop.call_soon_threadsafe(app.close_event.set)
            else:  # Should never happen while we use qasync
                QMetaObject.invokeMethod(app, "quit", Qt.ConnectionType.QueuedConnection)

        args = list(sys.argv)
        if "--restart-wait" not in args:
            args.append("--restart-wait")

        QProcess.startDetached(sys.executable, args)
    except Exception as e:
        logging.error("Error during reload: %s", e)
        os._exit(0)


def salir_aplicacion(msg: str = "Exiting Application..."):
    logging.info(msg)
    try:
        if _cli_pipe_handler is not None:
            _cli_pipe_handler.detener_servidor_tuberia_consola()

        app = QApplication.instance()
        if isinstance(app, Aplicacion):
            if app.loop and app.close_event:
                app.loop.call_soon_threadsafe(app.close_event.set)
            else:  # Should never happen while we use qasync
                QMetaObject.invokeMethod(app, "quit", Qt.ConnectionType.QueuedConnection)
    except:
        os._exit(0)


def procesar_comando_consola(command: str):
    """
    Process CLI commands received from the Named Pipe server.
    Args:
        command (str): The command received from the CLI.
    """
    # Parse the command and options

    parts = command.strip().split()
    base_command = parts[0] if parts else ""

    # Extract screen parameter if present
    screen_name = None
    if "--screen" in command:
        screen_name = command.split("--screen", 1)[1].strip()
    elif "-s" in command:
        screen_name = command.split("-s", 1)[1].strip()

    if base_command == "reload":
        reiniciar_aplicacion("Reloading Application from CLI...")

    elif base_command == "stop":
        salir_aplicacion("Exiting Application from CLI...")

    elif base_command in ["show-bar", "hide-bar", "toggle-bar"]:
        action = base_command.split("-")[0]
        ServicioEventos().emitir_evento("handle_bar_cli", action, screen_name)


def iniciar_servidor_consola():
    handler = ManejadorTuberiaConsola(procesar_comando_consola)
    handler.iniciar_servidor_tuberia_consola()
    global _cli_pipe_handler
    _cli_pipe_handler = handler
