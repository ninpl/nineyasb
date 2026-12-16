import os
from datetime import UTC, datetime


def obtener_tiempo_relativo(iso_timestamp: str, short: bool = False) -> str:
    """Convierte una marca ISO 8601 en una expresión de tiempo relativo.

    Args:
        iso_timestamp: Marca temporal ISO 8601.
        short: Si es True, devuelve una forma compacta como «3m», «5h» o «1d».

    Devuelve «hace 3 días», «hace 2 semanas» o «ahora mismo».
    Si la marca temporal no es válida o está vacía, devuelve una cadena vacía.
    """
    if not iso_timestamp:
        return ""

    try:
        # Analiza la marca temporal ISO 8601.
        marca_actualizada = datetime.fromisoformat(iso_timestamp.replace("Z", "+00:00"))
        ahora = datetime.now(UTC)
        diferencia = ahora - marca_actualizada

        segundos = diferencia.total_seconds()
        minutos = segundos / 60
        horas = minutos / 60
        dias = horas / 24
        semanas = dias / 7
        meses = dias / 30
        anios = dias / 365

        if segundos < 60:
            return "ahora" if short else "ahora mismo"
        elif minutos < 60:
            m = int(minutos)
            return f"{m}m" if short else f"hace {m} minuto{'s' if m != 1 else ''}"
        elif horas < 24:
            h = int(horas)
            return f"{h}h" if short else f"hace {h} hora{'s' if h != 1 else ''}"
        elif dias < 7:
            d = int(dias)
            return f"{d}d" if short else f"hace {d} día{'s' if d != 1 else ''}"
        elif short:
            if dias < 365:
                return marca_actualizada.strftime("%-d %b") if os.name != "nt" else marca_actualizada.strftime("%#d %b")
            return marca_actualizada.strftime("%b %Y")
        elif semanas < 4:
            w = int(semanas)
            return f"hace {w} semana{'s' if w != 1 else ''}"
        elif meses < 12:
            mo = int(meses)
            return f"hace {mo} mes{'es' if mo != 1 else ''}"
        else:
            y = int(anios)
            return f"hace {y} año{'s' if y != 1 else ''}"
    except Exception:
        return ""
