import hashlib
import logging
import os
from os.path import basename
from typing import override

from watchdog.events import DirModifiedEvent, FileModifiedEvent, PatternMatchingEventHandler
from watchdog.observers import Observer
from watchdog.observers.api import BaseObserver

from nucleo.administrador_barras import AdministradorBarras
from nucleo.configuracion import obtener_directorio_configuracion, obtener_ruta_configuracion, obtener_ruta_estilos
from nucleo.utilidades.procesador_css import ProcesadorCSS
from ajustes import DEFAULT_CONFIG_FILENAME, DEFAULT_STYLES_FILENAME


class ManejadorArchivoModificado(PatternMatchingEventHandler):
    styles_file = DEFAULT_STYLES_FILENAME
    config_file = DEFAULT_CONFIG_FILENAME

    def __init__(self, bar_manager: AdministradorBarras):
        super().__init__()
        self.bar_manager = bar_manager
        self._patterns = [self.styles_file, self.config_file]
        self._ignore_patterns: list[str] = []
        self._ignore_directories = True
        self._case_sensitive = False
        self._last_styles_hash: str | None = None
        self._last_config_hash = self._resumir_archivo(obtener_ruta_configuracion())
        self._stylesheet_path = self._normalizar_ruta(obtener_ruta_estilos())
        self._imported_stylesheets: set[str] = set()
        self._imported_hashes: dict[str, str] = {}
        self._observer: BaseObserver | None = None
        self._watched_dirs: set[str] = set()
        self._actualizar_hojas_estilo_importadas()

    def _normalizar_ruta(self, path: str) -> str:
        return os.path.normcase(os.path.normpath(path))

    def _actualizar_hojas_estilo_importadas(self) -> None:
        try:
            processor = ProcesadorCSS(self._stylesheet_path)
            processor.procesar()
            self._imported_stylesheets = {self._normalizar_ruta(path) for path in processor.archivos_importados}
            if self._stylesheet_path:
                self._imported_stylesheets.add(self._stylesheet_path)
            self._patterns = [self.styles_file, self.config_file, *self._imported_stylesheets]
            self._asegurar_rutas_vigilancia()
        except Exception:
            logging.exception("No se pudo actualizar la lista de hojas de estilo importadas")

    def establecer_observador(self, observer: BaseObserver) -> None:
        self._observer = observer
        self._asegurar_rutas_vigilancia()

    def _asegurar_rutas_vigilancia(self) -> None:
        if not self._observer:
            return
        paths = {obtener_directorio_configuracion()}
        for css_path in self._imported_stylesheets:
            if css_path:
                paths.add(os.path.dirname(css_path))
        for path in {self._normalizar_ruta(path) for path in paths}:
            if path and path not in self._watched_dirs and os.path.isdir(path):
                self._observer.schedule(self, path=path, recursive=False)
                self._watched_dirs.add(path)
                logging.info("Vigilando el directorio: %s", path)

    def _resumir_archivo(self, path: str) -> str | None:
        try:
            with open(path, "rb") as f:
                return hashlib.md5(f.read()).hexdigest()
        except Exception:
            return None

    @override
    def on_modified(self, event: DirModifiedEvent | FileModifiedEvent) -> None:
        src_path = os.fsdecode(event.src_path)
        modified_file = basename(src_path)
        normalized_path = self._normalizar_ruta(src_path)

        if modified_file == self.styles_file and self.bar_manager.config.watch_stylesheet:
            new_hash = self._resumir_archivo(src_path)
            if new_hash and new_hash != self._last_styles_hash:
                self._last_styles_hash = new_hash
                self._actualizar_hojas_estilo_importadas()
                self.bar_manager.styles_modified.emit()
                logging.debug("Hoja de estilo modificada: %s", event.src_path)
        elif modified_file == self.config_file and self.bar_manager.config.watch_config:
            new_hash = self._resumir_archivo(src_path)
            if new_hash and new_hash != self._last_config_hash:
                self._last_config_hash = new_hash
                self.bar_manager.config_modified.emit()
                logging.debug("Archivo de configuración modificado: %s", event.src_path)
        elif normalized_path in self._imported_stylesheets and self.bar_manager.config.watch_stylesheet:
            new_hash = self._resumir_archivo(src_path)
            if new_hash and self._imported_hashes.get(normalized_path) != new_hash:
                self._imported_hashes[normalized_path] = new_hash
                self._actualizar_hojas_estilo_importadas()
                self.bar_manager.styles_modified.emit()
                logging.debug("Hoja de estilo importada modificada: %s", event.src_path)


def crear_observador(bar_manager: AdministradorBarras) -> BaseObserver:
    event_handler = ManejadorArchivoModificado(bar_manager)
    observer = Observer()
    event_handler.establecer_observador(observer)
    logging.info("Se creó el vigilante de archivos")
    return observer
