"""
Utilidades para abrir archivos, URL y accesos directos mediante el shell de Windows.
"""

import threading

from nucleo.utilidades.win32.bindings.shell32 import shell_execute
from nucleo.utilidades.win32.constants import SW_SHOWNORMAL


def abrir_shell(
    file: str,
    verb: str = "open",
    parameters: str | None = None,
    directory: str | None = None,
    show_cmd: int = SW_SHOWNORMAL,
) -> None:
    """Abre un archivo, una URL o un acceso directo sin bloquear la interfaz.

    This is a thin wrapper around :func:`shell_execute` that dispatches the
    en un hilo en segundo plano. ShellExecuteW es síncrona y puede bloquear la interfaz
    si el proceso tarda en iniciarse.

    Argumentos:
        file: Ruta del archivo, URL o acceso directo que se abrirá.
        verb: Acción del shell, por ejemplo ``"open"``, ``"runas"``, ``"edit"``, ``"print"``, etc.
        parameters: Argumentos opcionales de línea de comandos.
        directory: Directorio de trabajo opcional.
        show_cmd: Estado de visualización de la ventana (``SW_SHOWNORMAL=1``, ``SW_HIDE=0``, etc).
    """
    threading.Thread(
        target=shell_execute,
        args=(file, verb, parameters, directory, show_cmd),
        daemon=True,
    ).start()
