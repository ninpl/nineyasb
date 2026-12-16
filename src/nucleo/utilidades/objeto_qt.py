"""Comprobación ligera de validez de QObject, sin dependencias pesadas."""

from typing import TypeGuard

import PyQt6.sip as sip
from PyQt6.QtCore import QObject


def es_qobject_valido[T](obj: T | None) -> TypeGuard[T]:
    """Comprueba que el objeto sea un QObject válido del tipo indicado."""
    return obj is not None and isinstance(obj, QObject) and not sip.isdeleted(obj)
