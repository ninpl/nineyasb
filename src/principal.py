import logging
import sys
from sys import argv
from types import TracebackType

from nucleo.aplicacion.aplicacion import Aplicacion
from nucleo.aplicacion.controlador import iniciar_servidor_consola
from nucleo.aplicacion.registro import inicializar_registro
from nucleo.aplicacion.instancia_unica import bloqueo_instancia_unica
from entorno import load_env, set_defaults

if __name__ == "__main__":
    inicializar_registro()
    load_env()
    set_defaults()

    # PyQt drops the callback that raised and YASB keeps running, exiting here would skip the shutdown
    def exception_hook(_exctype: type, value: BaseException, _traceback: TracebackType | None):
        logging.error("Unhandled exception", exc_info=value)

    sys.excepthook = exception_hook

    try:
        # Acquire the single instance lock before doing any heavy initialization
        with bloqueo_instancia_unica():
            iniciar_servidor_consola()
            exit_code = Aplicacion(argv).run()
    except Exception:
        logging.exception("Exception during application startup")
        sys.exit(1)
    sys.exit(exit_code)
