"""Servicio de iconos de YASB

    iconos = ServicioIconos.obtener_instancia()
    iconos.iconos_changed.connect(self._refresh_icons)
    pixmap = iconos.obtener_icono(WindowIcon(hwnd), size, dpr)

Funcionamiento: docs/Writing-Widget.md, sección 10.
"""

import itertools
import logging
import queue
import threading
from collections import OrderedDict
from collections.abc import Iterable
from ctypes import byref
from ctypes.wintypes import DWORD
from dataclasses import dataclass, field
from enum import IntEnum
from typing import ClassVar, NamedTuple

from PIL import Image
from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtGui import QImage, QPixmap
from PyQt6.QtWidgets import QApplication

from nucleo.utilidades.iconos.sources import AppIcon, FileIcon, IconSource, ProcessIcon, WindowIcon, load_icon
from nucleo.utilidades.win32.bindings.ole32 import CoInitialize
from nucleo.utilidades.win32.bindings.user32 import GetClassName, GetWindowThreadProcessId, InternalGetWindowText, IsWindow
from nucleo.utilidades.win32.utils import get_process_path

logger = logging.getLogger("icon_service")

LIMITE_CACHE_BYTES = 16 * 1024 * 1024

CLASE_VENTANA_EXPLORER = "CabinetWClass"


class _PrioridadCarga(IntEnum):
    # un widget está mostrando un icono vacío
    VISIBLE = 0
    # precargas y ventanas que no respondieron a tiempo
    EN_ESPERA = 1


class _ClaveIcono(NamedTuple):
    source: IconSource
    # tamaño * escala de pantalla
    physical: int
    grayscale: bool


@dataclass
class _IconoCargado:
    # Ninguno si no hay icono
    image: QImage | None
    # PID de ventana o ejecutable al cargar, para detectar identificadores reutilizados
    owner: object
    # Las ventanas del Explorador muestran el icono de su carpeta
    title: str | None
    # Falso si la ventana no respondió a tiempo
    complete: bool
    # por escala de pantalla
    pixmaps: dict[float, QPixmap] = field(default_factory=dict[float, QPixmap])


class ServicioIconos(QObject):
    # Señales en español e inglés para mantener compatibilidad con widgets externos.
    iconos_changed = pyqtSignal()
    icons_changed = pyqtSignal()
    # emitida en el hilo de iconos
    _icono_cargado = pyqtSignal()

    _instancia: ClassVar[ServicioIconos | None] = None
    _bloqueo_instancia: ClassVar[threading.Lock] = threading.Lock()

    def __init__(self) -> None:
        super().__init__()
        self._bloqueo = threading.Lock()
        # orden LRU
        self._cache_iconos: OrderedDict[_ClaveIcono, _IconoCargado] = OrderedDict()
        self._bytes_cache = 0
        # clave -> prioridad asignada en la cola
        self._pendientes: dict[_ClaveIcono, _PrioridadCarga] = {}
        # (prioridad, número de solicitud, clave); una clave None detiene el hilo
        self._cola_carga: queue.PriorityQueue[tuple[int, int, _ClaveIcono | None]] = queue.PriorityQueue()
        # conserva el orden de las solicitudes dentro de cada prioridad
        self._numeros_solicitud = itertools.count()
        # claves solicitadas por widgets (no solo precargadas), nunca se expulsan
        self._solicitados_visibles: set[_ClaveIcono] = set()
        # ya hay una señal iconos_changed pendiente; no enviar otra
        self._cambio_pendiente = False
        # marcadores transparentes por (tamaño, escala de pantalla)
        self._pixmaps_vacios: dict[tuple[int, float], QPixmap] = {}
        self._icono_cargado.connect(self._al_cargarse_icono)

        threading.Thread(target=self._ejecutar_hilo_iconos, daemon=True, name="ServicioIconos").start()

        app = QApplication.instance()
        if app is not None:
            app.aboutToQuit.connect(self._detener)

    @classmethod
    def obtener_instancia(cls) -> ServicioIconos:
        if cls._instancia is None:
            with cls._bloqueo_instancia:
                if cls._instancia is None:
                    cls._instancia = cls()
        return cls._instancia

    def obtener_icono(self, source: IconSource, size: int, dpr: float, *, grayscale: bool = False) -> QPixmap | None:
        """Icon of source at size px. Blank while it loads, None if there is none."""
        physical = int(size * dpr)
        if physical <= 0 or _esta_vacio(source):
            return None
        key = _ClaveIcono(source, physical, grayscale)
        owner, title = _obtener_propietario_y_titulo(source)
        with self._bloqueo:
            self._solicitados_visibles.add(key)
            icon = self._cache_iconos.get(key)
            if icon is not None and icon.owner != owner:
                icon = None
            if icon is not None:
                self._cache_iconos.move_to_end(key)
            if icon is None or icon.title != title:
                self._encolar(key, _PrioridadCarga.VISIBLE)
            elif not icon.complete:
                self._encolar(key, _PrioridadCarga.EN_ESPERA)
            if icon is None and grayscale:
                colored = self._cache_iconos.get(_ClaveIcono(source, physical, False))
                icon = colored if colored is not None and colored.owner == owner else None

        if icon is None:
            return self._pixmap_vacio(physical, dpr)
        if icon.image is None:
            return None
        pixmap = icon.pixmaps.get(dpr)
        if pixmap is None:
            pixmap = QPixmap.fromImage(icon.image)
            pixmap.setDevicePixelRatio(dpr)
            icon.pixmaps[dpr] = pixmap
        return pixmap

    def _pixmap_vacio(self, physical: int, dpr: float) -> QPixmap:
        pixmap = self._pixmaps_vacios.get((physical, dpr))
        if pixmap is None:
            image = QImage(physical, physical, QImage.Formato.Format_ARGB32_Premultiplied)
            image.fill(0)
            pixmap = QPixmap.fromImage(image)
            pixmap.setDevicePixelRatio(dpr)
            self._pixmaps_vacios[(physical, dpr)] = pixmap
        return pixmap

    def precargar(self, sources: Iterable[IconSource], size: int, dpr: float) -> None:
        physical = int(size * dpr)
        if physical <= 0:
            return
        with self._bloqueo:
            for source in sources:
                key = _ClaveIcono(source, physical, False)
                if not _esta_vacio(source) and key not in self._cache_iconos:
                    self._encolar(key, _PrioridadCarga.EN_ESPERA)

    def _encolar(self, key: _ClaveIcono, priority: _PrioridadCarga) -> None:
        waiting = self._pendientes.get(key)
        if waiting is None or priority < waiting:
            self._pendientes[key] = priority
            self._cola_carga.put((priority, next(self._numeros_solicitud), key))

    def _al_cargarse_icono(self) -> None:
        with self._bloqueo:
            self._cambio_pendiente = False
        self.iconos_changed.emit()
        self.icons_changed.emit()

    def _ejecutar_hilo_iconos(self) -> None:
        CoInitialize()
        while (key := self._cola_carga.get()[2]) is not None:
            with self._bloqueo:
                if key not in self._pendientes:
                    continue  # already loaded at a higher priority
            try:
                icon = _cargar_icono(key)
            except Exception:
                logger.debug("Failed to load the icon of %s", key.source, exc_info=True)
                icon = None

            with self._bloqueo:
                self._pendientes.pop(key, None)
                previous = self._cache_iconos.get(key)
                changed = icon is not None and (previous is None or not _imagenes_iguales(previous.image, icon.image))
                if icon is None:
                    self._solicitados_visibles.discard(key)
                else:
                    if previous is not None:
                        self._bytes_cache -= _bytes_imagen(previous)
                        if not changed:
                            icon.pixmaps = previous.pixmaps
                    self._cache_iconos[key] = icon
                    self._cache_iconos.move_to_end(key)
                    self._bytes_cache += _bytes_imagen(icon)
                full = self._bytes_cache > LIMITE_CACHE_BYTES
                notify = changed and key in self._solicitados_visibles and not self._cambio_pendiente
                if notify:
                    self._cambio_pendiente = True

            if full:
                self._aplicar_limite_cache()
            if notify:
                self._icono_cargado.emit()

    def _aplicar_limite_cache(self) -> None:
        # Owners are checked without the lock, only this thread adds or removes entries.
        with self._bloqueo:
            owners = [
                (k, icon.owner) for k, icon in self._cache_iconos.items() if isinstance(k.source, WindowIcon | ProcessIcon)
            ]
        closed = [key for key, owner in owners if _obtener_propietario_y_titulo(key.source)[0] != owner]
        with self._bloqueo:
            for key in closed:
                self._expulsar(key)
            preloads = [k for k in self._cache_iconos if k not in self._solicitados_visibles]
            while self._bytes_cache > LIMITE_CACHE_BYTES and preloads:
                self._expulsar(preloads.pop(0))

    def _expulsar(self, key: _ClaveIcono) -> None:
        # caller holds the lock
        self._bytes_cache -= _bytes_imagen(self._cache_iconos.pop(key))
        self._solicitados_visibles.discard(key)

    def _detener(self) -> None:
        self._cola_carga.put((-1, next(self._numeros_solicitud), None))

    # Alias de compatibilidad para la API documentada de widgets.
    @classmethod
    def instance(cls) -> ServicioIconos:
        return cls.obtener_instancia()

    def get_icon(self, source: IconSource, size: int, dpr: float, *, grayscale: bool = False) -> QPixmap | None:
        return self.obtener_icono(source, size, dpr, grayscale=grayscale)

    def preload(self, sources: Iterable[IconSource], size: int, dpr: float) -> None:
        self.precargar(sources, size, dpr)


# Alias de compatibilidad para extensiones que importan el nombre original.
IconService = ServicioIconos


def _cargar_icono(key: _ClaveIcono) -> _IconoCargado | None:
    if isinstance(key.source, WindowIcon) and not IsWindow(key.source.hwnd):
        return None
    owner, title = _obtener_propietario_y_titulo(key.source)
    loaded = load_icon(key.source, key.physical)
    return _IconoCargado(_convertir_a_qimage(loaded.image, key.physical, key.grayscale), owner, title, loaded.complete)


def _obtener_propietario_y_titulo(source: IconSource) -> tuple[object, str | None]:
    match source:
        case WindowIcon(hwnd):
            pid = DWORD(0)
            GetWindowThreadProcessId(hwnd, byref(pid))
            title = InternalGetWindowText(hwnd) if GetClassName(hwnd) == CLASE_VENTANA_EXPLORER else None
            return pid.value, title
        case ProcessIcon(pid):
            return get_process_path(pid), None
        case _:
            return None, None


def _esta_vacio(source: IconSource) -> bool:
    match source:
        case WindowIcon(0) | ProcessIcon(0) | AppIcon("") | FileIcon(""):
            return True
        case _:
            return False


def _convertir_a_qimage(image: Image.Image | None, physical: int, grayscale: bool) -> QImage | None:
    if image is None:
        return None
    image = image.convert("RGBA").resize((physical, physical), Image.Resampling.LANCZOS)
    if grayscale:
        image.paste(image.convert("L"), (0, 0), image)
    data = image.tobytes("raw", "RGBA")  # pyright: ignore[reportUnknownMemberType]
    return QImage(data, physical, physical, QImage.Formato.Format_RGBA8888).copy()


def _bytes_imagen(icon: _IconoCargado) -> int:
    return icon.image.sizeInBytes() if icon.image is not None else 0


def _imagenes_iguales(a: QImage | None, b: QImage | None) -> bool:
    if a is None or b is None:
        return a is b
    return a == b
