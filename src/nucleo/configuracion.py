import logging
import os
import re
import sys
from os import makedirs, path
from typing import Any, cast
from xml.dom import SyntaxErr

from pydantic import ValidationError
from yaml import safe_load
from yaml.parser import ParserError

from nucleo.utilidades.dialogo_alerta import mostrar_alerta_informativa
from nucleo.utilidades.procesador_css import ProcesadorCSS
from nucleo.utilidades.errores_validacion import formatear_errores_pydantic_yaml
from nucleo.validacion.config import YasbConfig
from ajustes import DEFAULT_CONFIG_DIRECTORY, DEFAULT_CONFIG_FILENAME, DEFAULT_STYLES_FILENAME, GITHUB_URL

DIRECTORIO_CONFIGURACION_USUARIO = DEFAULT_CONFIG_DIRECTORY
RUTA_ESTILOS_USUARIO = path.normpath(path.join(DIRECTORIO_CONFIGURACION_USUARIO, DEFAULT_STYLES_FILENAME))
RUTA_CONFIGURACION_USUARIO = path.normpath(path.join(DIRECTORIO_CONFIGURACION_USUARIO, DEFAULT_CONFIG_FILENAME))
URL_ISSUES_GITHUB = f"{GITHUB_URL}/issues"


class ErrorValidacionConfiguracion(TypeError):
    def __init__(self, message: str, errors: str, filetype: str, filepath: str):
        super().__init__(message)
        self.errors = errors
        self.filetype = filetype
        self.filepath = filepath


def es_primera_ejecucion() -> bool:
    """Devuelve True si no existen el archivo de configuración ni la hoja de estilos."""
    return not path.isfile(RUTA_CONFIGURACION_USUARIO) and not path.isfile(RUTA_ESTILOS_USUARIO)


def obtener_directorio_configuracion() -> str:
    if path.isdir(DIRECTORIO_CONFIGURACION_USUARIO):
        return DIRECTORIO_CONFIGURACION_USUARIO
    try:
        makedirs(DIRECTORIO_CONFIGURACION_USUARIO)
        return DIRECTORIO_CONFIGURACION_USUARIO
    except OSError:
        logging.error("No se pudo crear el directorio de configuración en %s.", DIRECTORIO_CONFIGURACION_USUARIO)
        return DIRECTORIO_CONFIGURACION_USUARIO


def obtener_ruta_configuracion() -> str:
    return RUTA_CONFIGURACION_USUARIO


def obtener_ruta_estilos() -> str:
    return RUTA_ESTILOS_USUARIO


def analizar_variables_entorno(obj: Any) -> Any:
    """
    Expande recursivamente patrones $env:NOMBRE_VARIABLE en cadenas, diccionarios y listas.
    """
    if isinstance(obj, dict):
        return {k: analizar_variables_entorno(v) for k, v in cast(dict[Any, Any], obj).items()}
    elif isinstance(obj, list):
        return [analizar_variables_entorno(item) for item in cast(list[Any], obj)]
    elif isinstance(obj, str):
        pattern = r"\$env:([\w_]+)"

        def repl(match: re.Match[str]) -> str:
            var = match.group(1)
            return os.environ.get(var, "")

        obj = re.sub(pattern, repl, obj, flags=re.IGNORECASE)
    return obj


def obtener_configuracion(mostrar_dialogo_error: bool = False) -> YasbConfig | None:
    ruta_configuracion = obtener_ruta_configuracion()

    try:
        with open(ruta_configuracion, encoding="utf-8") as flujo_yaml:
            config = safe_load(flujo_yaml)

        if config is None:
            config = {}

        try:
            # Expande variables de entorno en la configuración original.
            config = analizar_variables_entorno(config)

            # Valida y normaliza con Pydantic.
            config_validada = YasbConfig(**cast(dict[str, Any], config if isinstance(config, dict) else {}))

            # Devuelve el modelo validado para mantener compatibilidad con el resto de la aplicación.
            return config_validada

        except ValidationError as e:
            errores_validacion = formatear_errores_pydantic_yaml(e)
            logging.error(
                "El archivo de configuración '%s' contiene errores de validación. Corrígelos:\n%s",
                ruta_configuracion,
                errores_validacion,
            )
            if mostrar_dialogo_error:
                mostrar_alerta_informativa(
                    title="No se pudo cargar el archivo de configuración actualizado.",
                    msg=f"No se cargó el archivo '{ruta_configuracion}' porque contiene errores de validación.",
                    informative_msg="Pulsa «Mostrar detalles» para obtener más información.",
                    additional_details=errores_validacion,
                )
            return None
    except ParserError as e:
        logging.error("El archivo '%s' contiene errores de análisis YAML. Corrígelos:\n%s", ruta_configuracion, e)
    except FileNotFoundError:
        logging.error("No se encontró el archivo '%s'. Comprueba que exista.", ruta_configuracion)
    except OSError:
        logging.error("No se pudo leer el archivo '%s'. Comprueba los permisos.", ruta_configuracion)


def obtener_estilos(mostrar_dialogo_error: bool = False) -> str | None:
    ruta_estilos = obtener_ruta_estilos()
    try:
        procesador_css = ProcesadorCSS(ruta_estilos)
        contenido_css = procesador_css.procesar()
        return contenido_css

    except SyntaxErr as e:
        logging.error("El archivo '%s' contiene errores de sintaxis CSS. Corrígelos:\n%s", ruta_estilos, e)
        if mostrar_dialogo_error:
            mostrar_alerta_informativa(
                title="No se pudo cargar la hoja de estilos actualizada.",
                msg=f"No se cargó el archivo '{ruta_estilos}' porque contiene errores de sintaxis.",
                informative_msg="Pulsa «Mostrar detalles» para obtener más información.",
                additional_details=str(e),
            )
    except FileNotFoundError:
        logging.error("No se encontró el archivo '%s'. Comprueba que exista.", ruta_estilos)
    except OSError:
        logging.error("No se pudo leer el archivo '%s'. Comprueba los permisos.", ruta_estilos)
    return None


def cargar_configuracion_y_estilos() -> tuple[YasbConfig, str]:
    config = obtener_configuracion()
    hoja_estilos = obtener_estilos()
    mensaje_error: str | None = None

    if not config:
        mensaje_error = "No se pudo cargar la configuración del usuario. Se cerrará la aplicación."
    elif not hoja_estilos:
        mensaje_error = "No se pudo cargar la hoja de estilos del usuario. Se cerrará la aplicación."
    elif not config.bars:
        mensaje_error = "No hay barras configuradas. Edita el archivo de configuración para añadir una barra de estado."
    else:
        return config, hoja_estilos

    if mensaje_error:
        logging.error(mensaje_error)
        sys.exit(1)
