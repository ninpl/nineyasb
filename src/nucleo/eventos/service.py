import functools
import logging
from threading import RLock
from typing import Any

from PyQt6.QtCore import QObject, pyqtBoundSignal

from nucleo.eventos.base import Evento


@functools.lru_cache()
class ServicioEventos(QObject):
    def __init__(self) -> None:
        super().__init__()
        self._senales_evento_registradas: dict[Evento | str, list[pyqtBoundSignal]] = {}
        self._cerrojo = RLock()
        self._esta_cerrado: bool = False

    def registrar_evento(self, event_type: Evento | str, event_signal: pyqtBoundSignal):
        with self._cerrojo:
            if event_type not in self._senales_evento_registradas:
                self._senales_evento_registradas[event_type] = [event_signal]
            else:
                self._senales_evento_registradas[event_type].append(event_signal)

    def anular_registro_evento(self, event_type: Evento | str, event_signal: pyqtBoundSignal):
        """
        Remove a previously registered signal for an event type.
        Safe to call multiple times; ignores missing entries.
        """
        with self._cerrojo:
            signals = self._senales_evento_registradas.get(event_type)
            if not signals:
                return
            try:
                while event_signal in signals:
                    signals.remove(event_signal)
            except ValueError:
                pass
            # Clean up empty lists to avoid growing the dict
            if not signals:
                self._senales_evento_registradas.pop(event_type, None)

    def emitir_evento(self, event_type: Evento | str, *args: Any):
        if self._esta_cerrado:
            return
        with self._cerrojo:
            event_signals = self._senales_evento_registradas.get(event_type, [])
            # Iterate over a shallow copy so we can modify the original list safely
            for event_signal in list(event_signals):
                try:
                    event_signal.emit(*args)
                except Exception:
                    logging.debug("Failed to emit signal %s. Removing link to %s.", event_signal, event_type)
                    with self._cerrojo:
                        if event_signal in event_signals:
                            event_signals.remove(event_signal)

    def limpiar(self):
        with self._cerrojo:
            self._senales_evento_registradas.clear()

    def cerrar(self):
        """Suppress future emits and clear registry during application shutdown."""
        with self._cerrojo:
            self._esta_cerrado = True
            self._senales_evento_registradas.clear()
