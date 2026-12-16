import logging
import os
import re


class ProcesadorCSS:
    """
    Procesa archivos CSS, resuelve @import y variables, normaliza -qproperty- y elimina comentarios.
    """

    _localdata_initialized = False

    def __init__(self, ruta_css: str):
        self.ruta_css = ruta_css
        self.ruta_base = os.path.dirname(ruta_css)
        self.archivos_importados: set[str] = set()
        self.contenido_css = self._leer_archivo_css(ruta_css)

    def procesar(self) -> str:
        """
        Procesa el CSS: resuelve importaciones y variables, elimina comentarios y comprueba fuentes ausentes.
        """
        if not self.contenido_css:
            return ""
        self.archivos_importados = set()
        # Elimina los comentarios del CSS.
        css = self._quitar_comentarios(self.contenido_css)
        # Resuelve las instrucciones @import y las variables CSS.
        css = self._procesar_importaciones(css)
        # Elimina otra vez los comentarios tras resolver las importaciones.
        css = self._quitar_comentarios(css)
        # Extrae y sustituye las variables CSS.
        css = self._extraer_y_reemplazar_variables(css)
        # Quita el guion inicial de -qproperty-* para que los editores lo traten como un prefijo de proveedor
        # y no muestren avisos, manteniendo el nombre que espera Qt.
        css = self._normalizar_qproperty(css)
        # Resuelve las rutas relativas de url() como rutas absolutas.
        css = self._resolver_rutas_url(css)
        return css

    def _leer_archivo_css(self, ruta_archivo: str) -> str:
        try:
            with open(ruta_archivo, encoding="utf-8") as file:
                return file.read()
        except (FileNotFoundError, OSError) as e:
            logging.error("Error del procesador CSS '%s': %s", ruta_archivo, e)
        return ""

    def _quitar_comentarios(self, css: str) -> str:
        # Elimina los comentarios /* ... */ y // ...
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
        css = re.sub(r"//.*", "", css)
        return css

    def _procesar_importaciones(self, css: str) -> str:
        # Resuelve @import url("..."); y @import "...";
        patron_importacion = re.compile(r'@import\s+(?:url\((["\']?)([^)]+?)\1\)|(["\'])(.+?)\3)\s*;', re.IGNORECASE)

        def reemplazar_importacion(match: re.Match[str]) -> str:
            ruta = match.group(2) or match.group(4)
            ruta_importacion = ruta.strip("'\"")
            ruta_completa_importacion = os.path.normpath(os.path.join(self.ruta_base, ruta_importacion))
            if ruta_completa_importacion in self.archivos_importados:
                logging.warning("Se detectó una importación circular: %s", ruta_completa_importacion)
                return ""
            self.archivos_importados.add(ruta_completa_importacion)
            css_importado = self._leer_archivo_css(ruta_completa_importacion)
            if css_importado:
                return self._procesar_importaciones(css_importado)
            return ""

        return patron_importacion.sub(reemplazar_importacion, css)

    def _extraer_y_reemplazar_variables(self, css: str) -> str:
        # Extrae las variables de :root.
        variables_raiz: dict[str, str] = {}

        def reemplazar_raiz(match: re.Match[str]) -> str:
            contenido = match.group(1)
            for coincidencia_variable in re.finditer(r"--([\w-]+)\s*:\s*([^;]+);", contenido):
                nombre_variable = f"--{coincidencia_variable.group(1).strip()}"
                valor_variable = coincidencia_variable.group(2).strip()
                variables_raiz[nombre_variable] = valor_variable
            return ""  # Elimina el bloque :root.

        css = re.sub(r":root\s*{([^}]*)}", reemplazar_raiz, css, flags=re.DOTALL)

        # Resuelve las variables de forma recursiva.
        variables_resueltas = variables_raiz.copy()
        iteraciones_maximas = 10  # Evita quedar atrapado en un ciclo.
        for _ in range(iteraciones_maximas):
            cambio = False

            for nombre_variable, valor_variable in variables_resueltas.items():

                def reemplazar_variable(match: re.Match[str]) -> str:
                    nonlocal cambio
                    nombre_variable_anidada = match.group(1).strip()
                    if nombre_variable_anidada in variables_resueltas:
                        cambio = True
                        return variables_resueltas[nombre_variable_anidada]
                    return match.group(0)

                # Sustituye var(--nombre) por su valor hasta que deje de ser otra variable.
                nuevo_valor = re.sub(r"var\((--[\w-]+)\)", reemplazar_variable, valor_variable)
                if nuevo_valor != valor_variable:
                    variables_resueltas[nombre_variable] = nuevo_valor
                    cambio = True
            if not cambio:
                break  # No hay más cambios; terminó la resolución.

        def reemplazar_variable_final(match: re.Match[str]) -> str:
            nombre_variable = match.group(1).strip()
            return variables_resueltas.get(nombre_variable, match.group(0))

        # Sustituye cada var(--nombre) por su valor CSS resuelto.
        css = re.sub(r"var\((--[\w-]+)\)", reemplazar_variable_final, css)
        css = self._convertir_color_hex_alpha_a_qt(css)

        return css

    def _normalizar_qproperty(self, css: str) -> str:
        """
        Cambia -qproperty-<nombre> por qproperty-<nombre>. Qt solo reconoce la
        forma sin guion; el guion inicial ayuda a los editores a tratarlo como un
        prefijo de proveedor. Solo actúa si después aparece un nombre de propiedad
        válido seguido de dos puntos.
        """
        return re.sub(r"(?<=[{;\s])-qproperty-(?=[\w-]+\s*:)", "qproperty-", css)

    def _convertir_color_hex_alpha_a_qt(self, css: str) -> str:
        """
        Convierte colores CSS hexadecimales con alfa (#RRGGBBAA) al formato Qt (#AARRGGBB).
        """

        def reemplazar_hex_alpha(match: re.Match[str]) -> str:
            color_hex = match.group(1)
            if len(color_hex) == 8:
                rr = color_hex[0:2]
                gg = color_hex[2:4]
                bb = color_hex[4:6]
                aa = color_hex[6:8]
                return f"#{aa}{rr}{gg}{bb}"
            return match.group(0)

        # Busca colores hexadecimales con # seguido de ocho dígitos.
        return re.sub(r"#([0-9a-fA-F]{8})\b", reemplazar_hex_alpha, css)

    def _resolver_rutas_url(self, css: str) -> str:
        """
        Resuelve rutas relativas de url() a partir del directorio del archivo CSS.
        Qt resuelve esas rutas desde el directorio de trabajo de la aplicación, así
        que las convierte en rutas absolutas.
        """

        def reemplazar_url(match: re.Match[str]) -> str:
            comillas = match.group(1) or ""
            ruta = match.group(2)
            # Omite URI de datos, rutas absolutas y URL con esquema (http, https, qrc, etc.).
            if ruta.startswith(("data:", "file:", "http:", "https:", "qrc:")) or os.path.isabs(ruta):
                return match.group(0)
            ruta_absoluta = os.path.normpath(os.path.join(self.ruta_base, ruta))
            if not os.path.isfile(ruta_absoluta):
                logging.warning("El procesador CSS encontró una ruta inexistente en url(): %s", ruta_absoluta)
            # Usa barras diagonales para mantener la compatibilidad con Qt.
            ruta_absoluta = ruta_absoluta.replace("\\", "/")
            return f"url({comillas}{ruta_absoluta}{comillas})"

        return re.sub(r"url\(([\"']?)([^)]+?)\1\)", reemplazar_url, css)
