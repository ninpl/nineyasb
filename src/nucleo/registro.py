import faulthandler
import logging
import sys
import warnings
from collections.abc import Callable
from dataclasses import dataclass
from logging.handlers import RotatingFileHandler
from os.path import join

from PyQt6.QtCore import QMessageLogContext, QtMsgType, qFormatLogMessage, qInstallMessageHandler

from nucleo.configuracion import obtener_directorio_configuracion
from ajustes import APP_NAME, BUILD_VERSION, DEFAULT_LOG_FILENAME

# Reduce el ruido de depuración de qasync.
registro_qasync = logging.getLogger("qasync")
registro_qasync.setLevel(logging.WARNING)

LOG_PATH = join(obtener_directorio_configuracion(), DEFAULT_LOG_FILENAME)

LOG_FORMAT = "%(asctime)s,%(msecs)03d [%(levelname)s] [%(threadName)s] [%(name)s/%(filename)s:%(lineno)d]: %(message)s"
LOG_DATETIME = "%Y-%m-%d %H:%M:%S"
CONSOLE_FORMAT = "%(asctime)s,%(msecs)03d %(levelname)s: %(message)s"
CONSOLE_DATETIME = "%H:%M:%S"
CLI_LOG_FORMAT = "%(asctime)s,%(msecs)03d %(levelname)s: %(message)s"
CLI_LOG_DATETIME = "%H:%M:%S"


@dataclass
class Formato:
    restablecer = "\033[0m"
    verde = "\033[92m"
    amarillo = "\033[93m"
    rojo = "\033[91m"
    fondo_rojo = "\033[41m"
    subrayado = "\033[4m"
    gris = "\033[90m"
    azul = "\033[94m"


# Códigos ANSI para colorear la consola.
LOG_COLORS = {
    "DEBUG": Formato.azul,
    "INFO": Formato.verde,
    "WARNING": Formato.amarillo,
    "ERROR": Formato.rojo,
    "CRITICAL": Formato.fondo_rojo,
    "RESET": Formato.restablecer,
}


class FormateadorColoreado(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        log_color = LOG_COLORS.get(record.levelname, LOG_COLORS["RESET"])
        record.levelname = f"{log_color}{record.levelname:>8}{LOG_COLORS['RESET']}"
        return super().format(record)


def _silenciar_avisos_dependencias():
    """Reduce los avisos y registros ruidosos de dependencias."""
    logging.getLogger("asyncio").setLevel(logging.WARNING)
    logging.getLogger("comtypes").setLevel(logging.ERROR)
    warnings.filterwarnings("ignore", category=UserWarning, module="pycaw")


# Omite mensajes internos de Qt, como avisos de desconexión de QWebSocket.
_PREFIJOS_QT_OMITIDOS = ("QObject::disconnect", "Could not create pixmap from")
_manejador_qt_original: Callable[[QtMsgType, QMessageLogContext, str | None], None] | None = None


def _manejador_mensajes_qt(msg_type: QtMsgType, context: QMessageLogContext, message: str | None) -> None:
    if message and message.startswith(_PREFIJOS_QT_OMITIDOS):
        return
    if _manejador_qt_original:
        _manejador_qt_original(msg_type, context, message)
    else:
        # Al sustituir el manejador C++, qInstallMessageHandler devuelve None.
        formatted = qFormatLogMessage(msg_type, context, message)
        if sys.stderr is not None:
            sys.stderr.write(formatted + "\n")


def _instalar_filtro_mensajes_qt():
    global _manejador_qt_original
    _manejador_qt_original = qInstallMessageHandler(_manejador_mensajes_qt)


def inicializar_registro():
    _silenciar_avisos_dependencias()
    _instalar_filtro_mensajes_qt()
    # El archivo de registro no debe incluir colores.
    file_handler = RotatingFileHandler(
        join(obtener_directorio_configuracion(), DEFAULT_LOG_FILENAME), maxBytes=1024 * 1024, backupCount=5, encoding="utf-8"
    )
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(logging.Formatter(LOG_FORMAT, datefmt=LOG_DATETIME))
    # Configura el registro de consola con colores.
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(FormateadorColoreado(CONSOLE_FORMAT, datefmt=CONSOLE_DATETIME))
    handlers: list[logging.Handler] = [file_handler, console_handler]
    logging.basicConfig(level=logging.DEBUG, handlers=handlers)
    # c_stack no está disponible en Windows.
    if file_handler.stream is not None:
        faulthandler.enable(file=file_handler.stream, all_threads=True, c_stack=False)
    logging.info("%s v%s", APP_NAME, BUILD_VERSION)


def activar_registro_depurar():
    """Cambia a DEBUG el nivel de todos los manejadores raíz."""
    for handler in logging.root.handlers:
        handler.setLevel(logging.DEBUG)
