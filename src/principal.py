import asyncio
import logging
import signal
import sys
from sys import argv
from types import FrameType, TracebackType

import qasync  # pyright: ignore[reportMissingTypeStubs]

from nucleo.aplicacion import Aplicacion
from nucleo.administrador_barras import AdministradorBarras
from nucleo.configuracion import cargar_configuracion_y_estilos, es_primera_ejecucion
from nucleo.eventos.service import ServicioEventos
from nucleo.registro import activar_registro_depurar, inicializar_registro
from nucleo.bandeja import Bandeja
from nucleo.interfaz.vistas.bienvenida import ejecutar_asistente_inicial
from nucleo.utilidades.controlador import iniciar_servidor_consola
from nucleo.utilidades.instancia_unica import bloqueo_instancia_unica
from nucleo.utilidades.colores_sistema import ServicioColoresSistema
from nucleo.utilidades.servicio_actualizacion import obtener_servicio_actualizaciones, iniciar_comprobador_actualizaciones
from nucleo.vigilante import crear_observador
from entorno import load_env, set_font_engine


def iniciar_aplicacion():
    """Punto de entrada principal de la aplicación."""
    aplicacion = Aplicacion(argv)

    if es_primera_ejecucion() and not ejecutar_asistente_inicial():
        return

    bucle = qasync.QEventLoop(aplicacion)
    try:
        bucle.run_until_complete(iniciar_aplicacion_async(aplicacion))  # pyright: ignore[reportUnknownMemberType]
    finally:
        bucle.close()


async def iniciar_aplicacion_async(aplicacion: Aplicacion):
    """
    Punto de entrada asíncrono.
    Necesario para que qasync funcione correctamente.
    """
    # Evento que indica que la aplicación debe cerrarse.
    evento_cierre_aplicacion = asyncio.Event()

    # Asocia el bucle y el evento de cierre a la aplicación.
    # Así, el controlador puede cerrar la aplicación desde otro hilo.
    aplicacion.loop = asyncio.get_running_loop()
    aplicacion.close_event = evento_cierre_aplicacion

    # Evita cerrar la aplicación al cerrar sus diálogos.
    aplicacion.setQuitOnLastWindowClosed(False)

    # Conecta la señal aboutToQuit de Qt con el evento de cierre.
    aplicacion.aboutToQuit.connect(evento_cierre_aplicacion.set)

    def al_recibir_sigint(_signum: int, _frame: FrameType | None) -> None:
        logging.info("Se recibió Ctrl+C; se inicia el cierre ordenado.")
        evento_cierre_aplicacion.set()

    try:
        signal.signal(signal.SIGINT, al_recibir_sigint)
    except ValueError:
        pass

    # Carga la configuración tras comprobar que no haya otra instancia.
    config, hoja_estilos = cargar_configuracion_y_estilos()

    if config.debug:
        activar_registro_depurar()
        logging.info("Modo de depuración activado.")

    # Inicializa las barras y los oyentes de eventos en segundo plano.
    administrador = AdministradorBarras(config, hoja_estilos)

    try:
        administrador.inicializar_barras(init=True)
        # Inicia el vigilante de archivos si está habilitado.
        observador = crear_observador(administrador) if config.watch_config or config.watch_stylesheet else None
        if observador:
            observador.start()

        def detener_observador():
            if observador:
                observador.stop()
                observador.join()

        aplicacion.aboutToQuit.connect(detener_observador)

        # Inicia el servicio de colores del sistema.
        if config.system_colors:
            ServicioColoresSistema.iniciar_servicio()

        # Crea el icono del área de notificación.
        if config.show_systray:
            administrador_bandeja = Bandeja(administrador)
            administrador_bandeja.show()

        # Inicia el servicio de actualizaciones automáticas.
        if config.update_check:
            try:
                servicio_actualizaciones = obtener_servicio_actualizaciones()
                if servicio_actualizaciones.actualizaciones_compatibles():
                    iniciar_comprobador_actualizaciones()
            except Exception as e:
                logging.error("No se pudo iniciar el servicio de actualizaciones automáticas: %s", e)

        await evento_cierre_aplicacion.wait()
    finally:
        # Cancela las tareas asíncronas antes de detener el bucle.
        tarea_actual = asyncio.current_task()
        tareas = [t for t in asyncio.all_tasks() if t is not tarea_actual and not t.done()]
        for t in tareas:
            t.cancel()
        if tareas:
            await asyncio.gather(*tareas, return_exceptions=True)
        aplicacion.quit()


main = iniciar_aplicacion
main_async = iniciar_aplicacion_async


if __name__ == "__main__":
    inicializar_registro()
    load_env()
    set_font_engine()

    def manejador_excepciones(_exctype: type, value: BaseException, _traceback: TracebackType | None):
        ServicioEventos().limpiar()
        logging.error("Excepción no controlada", exc_info=value)
        sys.exit(1)

    sys.excepthook = manejador_excepciones

    try:
        # Adquiere el bloqueo de instancia antes de iniciar tareas costosas.
        with bloqueo_instancia_unica():
            iniciar_servidor_consola()
            iniciar_aplicacion()
    except Exception:
        logging.exception("Se produjo un error al iniciar la aplicación.")
        sys.exit(1)
