"""
Centralized update service for checking, downloading, and managing YASB updates.

This module provides a unified interface for handling application updates across
both the automatic background update checker and the GUI update dialog. It supports
architecture-specific updates (x64 and ARM64) and ensures version consistency.
"""

import json
import logging
import platform
import re
import ssl
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, cast

import certifi

from nucleo.utilidades.sistema import ruta_datos_aplicacion, obtener_arquitectura
from nucleo.utilidades.herramientas import NotificadorToast, obtener_identificador_aplicacion
from ajustes import APP_ID, BUILD_VERSION, IS_FROZEN, RELEASE_CHANNEL, SCRIPT_PATH

# GitHub API configuration
GITHUB_API_URL = "https://api.github.com/repos/ninpl/nineyasb/releases/latest"
GITHUB_API_PREVIEW_URL = "https://api.github.com/repos/ninpl/nineyasb/releases/tags/preview"
GITHUB_FALLBACK_URL = "https://api.yasb.dev/github-meta.json"
USER_AGENT_HEADER = {"User-Agent": "YASB Updater"}
CHECK_INTERVAL = 60 * 60  # 60 minutes
LAST_CHECK_FILE = ruta_datos_aplicacion("last_update_check")
ARCHITECTURE = obtener_arquitectura()

# Module-level singletons
_instancia_servicio_actualizaciones: ServicioActualizaciones | None = None
_comprobador_actualizaciones_iniciado = False
_callbacks_actualizacion: list[Callable[[InformacionLanzamiento], object]] = []


def registrar_callback_actualizacion(fn: Callable[[InformacionLanzamiento], object]) -> None:
    """Register a callable to be invoked when an update is found."""
    _callbacks_actualizacion.append(fn)


def _obtener_sufijo_arq_msi() -> str:
    """Get the architecture suffix used in MSI filenames.

    Returns:
        Architecture suffix for MSI filename (x64 -> x64, ARM64 -> aarch64)
    """
    return "aarch64" if ARCHITECTURE == "ARM64" else ARCHITECTURE if ARCHITECTURE else ""


@dataclass(slots=True)
class InformacionLanzamiento:
    """Information about a GitHub release."""

    version: str
    changelog: str
    download_url: str
    asset_name: str
    asset_size: int | None
    architecture: str


class ServicioActualizaciones:
    """Centralized service for handling application updates.

    This singleton service provides:
    - Version comparison
    - Update checking against GitHub releases
    - Architecture-specific MSI asset selection
    """

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        """Initialize the update service."""
        if self._initialized:
            return
        self._initialized = True
        self._current_version = BUILD_VERSION
        self._current_channel = self._obtener_canal_actual()

    @property
    def version_actual(self) -> str:
        """Get the current application version."""
        return self._current_version

    @property
    def canal_actual(self) -> str:
        return self._current_channel

    def _obtener_canal_actual(self) -> str:
        """Detect the current release channel from RELEASE_CHANNEL.

        Returns:
            'preview' if running preview build, 'pr' if running PR build, 'stable' otherwise
        """
        if RELEASE_CHANNEL.startswith("preview-"):
            return "preview"
        if RELEASE_CHANNEL.startswith("pr-"):
            return "pr"
        return "stable"

    def _obtener_hash_commit_actual(self) -> str:
        """Extract commit hash from preview RELEASE_CHANNEL.

        Returns:
            Commit hash if preview channel, empty string otherwise
        """
        if self._current_channel == "preview" and "-" in RELEASE_CHANNEL:
            return RELEASE_CHANNEL.split("-", 1)[1]
        return ""

    @staticmethod
    def _extraer_commit_nombre_lanzamiento(release_name: str) -> str:
        """Extract commit hash from preview release name.

        Args:
            release_name: Release name like "YASB Pre-release (abc1234)"

        Returns:
            Commit hash from parentheses, or empty string if not found
        """
        match = re.search(r"\(([a-f0-9]+)\)", release_name)
        return match.group(1) if match else ""

    @staticmethod
    def _normalizar_segmentos_version(version: str) -> list[int]:
        """Extract numeric segments from version string.

        Args:
            version: Version string (e.g., "1.8.3" or "v1.8.3")

        Returns:
            List of integer segments
        """
        segments = [int(part) for part in re.findall(r"\d+", version)]
        return segments if segments else [0]

    def es_version_mas_reciente(self, latest: str, current: str | None = None) -> bool:
        """Compare version strings to determine if an update is available.

        Args:
            latest: Latest version string
            current: Current version string (defaults to BUILD_VERSION)

        Returns:
            True if latest is newer than current
        """
        if current is None:
            current = self._current_version

        latest_segments = self._normalizar_segmentos_version(latest)
        current_segments = self._normalizar_segmentos_version(current)

        # Pad to same length
        max_length = max(len(latest_segments), len(current_segments))
        latest_segments.extend([0] * (max_length - len(latest_segments)))
        current_segments.extend([0] * (max_length - len(current_segments)))

        return latest_segments > current_segments

    def _seleccionar_recurso_arquitectura(
        self, assets: list[dict[str, Any]], channel: str = "stable"
    ) -> dict[str, Any] | None:
        """Select the appropriate MSI asset for the current architecture.

        Args:
            assets: List of release assets from GitHub API
            channel: Release channel ('stable' or 'preview')

        Returns:
            The matching asset dict, or None if not found
        """
        if not ARCHITECTURE:
            logging.warning("Cannot select asset: architecture not detected")
            return None

        arch_suffix = _obtener_sufijo_arq_msi()

        # Asset naming patterns:
        # Stable: yasb-{version}-{arch}.msi (e.g., yasb-1.8.4-x64.msi)
        # Preview: yasb-preview-{arch}.msi (e.g., yasb-preview-x64.msi)
        if channel == "preview":
            pattern = f"yasb-preview-{arch_suffix}.msi"
        else:
            # Match any stable version pattern with architecture
            pattern = f"-{arch_suffix}.msi"

        for asset in assets:
            name = asset.get("name", "").lower()
            if channel == "preview":
                if name == pattern:
                    return asset
            else:
                if name.endswith(pattern) and not name.startswith("yasb-preview-"):
                    return asset

        logging.error("No suitable MSI asset found for %s channel, architecture: %s", channel, ARCHITECTURE)
        return None

    def _obtener_datos_lanzamiento(self, check_channel: str, timeout: int) -> dict[str, Any]:
        """Fetch release data from GitHub API with fallback to metadata endpoint."""
        context = ssl.create_default_context(cafile=certifi.where())
        api_url = GITHUB_API_PREVIEW_URL if check_channel == "preview" else GITHUB_API_URL

        try:
            request = urllib.request.Request(api_url, headers=USER_AGENT_HEADER)
            with urllib.request.urlopen(request, context=context, timeout=timeout) as response:
                return json.loads(response.read())
        except urllib.error.HTTPError as e:
            if e.code not in (403, 429) and e.headers.get("X-RateLimit-Remaining") != "0":
                raise
        except urllib.error.URLError:
            pass

        # Fallback to metadata endpoint
        request = urllib.request.Request(GITHUB_FALLBACK_URL, headers=USER_AGENT_HEADER)
        with urllib.request.urlopen(request, context=context, timeout=timeout) as response:
            meta = json.loads(response.read())
        key = "nightly_release" if check_channel == "preview" else "stable_release"
        if key not in meta:
            raise ValueError(f"Fallback metadata missing {key}")
        return meta[key]

    def comprobar_actualizaciones(
        self,
        timeout: int = 15,
        channel: str | None = None,
        skip_version_check: bool = False,
    ) -> InformacionLanzamiento | None:
        """Check GitHub for available updates.

        Supports both stable and preview channels:
        - Stable: Compares semantic versions
        - Preview: Compares commit hashes

        Args:
            timeout: Request timeout in seconds
            channel: Release channel to check ('stable' or 'preview'). If None, uses current channel
            skip_version_check: If True, returns release info without checking if it's newer

        Returns:
            ReleaseInfo if update is available (or skip_version_check=True), None otherwise

        Raises:
            urllib.error.URLError: Network errors
            ValueError: Invalid release data
        """
        check_channel = channel or self._current_channel

        try:
            release_data = self._obtener_datos_lanzamiento(check_channel, timeout)

            # YASB 2.x never updates to 3.0.0 or later
            version_text = release_data.get("name" if check_channel == "preview" else "tag_name", "")
            major = re.search(r"(\d+)\.\d+\.\d+", version_text)
            if not major or int(major.group(1)) >= 3:
                return None

            # Select appropriate asset for architecture
            assets = release_data.get("assets", [])
            msi_asset = self._seleccionar_recurso_arquitectura(assets, channel=check_channel)

            if not msi_asset:
                raise ValueError(f"No MSI installer found for {ARCHITECTURE} architecture")

            # Get version display based on channel
            if check_channel == "preview":
                release_name = release_data.get("name", "")
                commit_hash = self._extraer_commit_nombre_lanzamiento(release_name)
                version = f"preview-{commit_hash}"

                # Check if it's actually an update for preview channel
                if not skip_version_check:
                    current_commit = self._obtener_hash_commit_actual()
                    if commit_hash and commit_hash == current_commit:
                        return None
            else:
                version = release_data.get("tag_name", "").lstrip("vV")
                if not version:
                    raise ValueError("Release tag is missing")

                # Check if it's actually an update for stable channel
                if not skip_version_check and not self.es_version_mas_reciente(version):
                    return None

            release_info = InformacionLanzamiento(
                version=version,
                changelog=release_data.get("body", ""),
                download_url=cast(str, msi_asset.get("browser_download_url")),
                asset_name=msi_asset.get("name", ""),
                asset_size=msi_asset.get("size"),
                architecture=ARCHITECTURE or "",
            )

            return release_info

        except urllib.error.HTTPError as e:
            logging.error("GitHub API HTTP error: %s %s", e.code, e.reason)
            raise
        except urllib.error.URLError as e:
            logging.warning("Network error checking for updates: %s", e.reason)
            raise
        except json.JSONDecodeError as e:
            logging.error("Failed to parse GitHub API response: %s", e)
            raise ValueError("Invalid JSON response from GitHub API")
        except Exception as e:
            logging.error("Unexpected error checking for updates: %s", e)
            raise

    def debe_comprobar_actualizaciones(self) -> bool:
        """Determine if enough time has passed since last update check.

        Returns:
            True if check should be performed
        """
        try:
            if LAST_CHECK_FILE.exists():
                last_check = float(LAST_CHECK_FILE.read_text().strip())
                elapsed = time.time() - last_check

                if elapsed < CHECK_INTERVAL:
                    return False
        except Exception as e:
            logging.debug("Could not read last check time: %s", e)

        return True

    def actualizar_fecha_ultima_comprobacion(self) -> None:
        """Record the current time as the last update check time."""
        try:
            LAST_CHECK_FILE.write_text(str(time.time()))
        except Exception as e:
            logging.warning("Failed to update last check time: %s", e)

    def obtener_informacion_version(self) -> dict[str, Any]:
        """Get comprehensive version and architecture information.

        Returns:
            Dictionary with version, architecture, and system info
        """
        return {
            "version": self._current_version,
            "architecture": ARCHITECTURE,
            "platform": platform.platform(),
            "machine": platform.machine(),
        }

    def actualizaciones_compatibles(self) -> bool:
        """Check if updates are supported on this system.

        Updates are supported when:
        1. App is frozen (running as bundled executable)
        2. YASB is installed (not running from source)
        3. Architecture is known (x64 or ARM64)
        4. Updates are disabled for PR build channels.

        Updates are disabled for PR build channels.

        Returns:
            True if updates are supported, False otherwise
        """

        is_installed = obtener_identificador_aplicacion() == APP_ID
        is_arch_supported = ARCHITECTURE is not None
        is_pr_build = RELEASE_CHANNEL.startswith("pr-")

        return is_installed and is_arch_supported and IS_FROZEN and (not is_pr_build)


def obtener_servicio_actualizaciones() -> ServicioActualizaciones:
    """Get the singleton UpdateService instance.

    Returns:
        UpdateService instance
    """
    global _instancia_servicio_actualizaciones
    if _instancia_servicio_actualizaciones is None:
        _instancia_servicio_actualizaciones = ServicioActualizaciones()
    return _instancia_servicio_actualizaciones


def iniciar_comprobador_actualizaciones() -> None:
    """Start the background update checker service.

    This function starts a daemon thread that periodically checks for updates
    and displays toast notifications when new versions are available.
    Uses a singleton pattern to ensure only one checker runs at a time.
    """
    global _comprobador_actualizaciones_iniciado

    if _comprobador_actualizaciones_iniciado:
        return

    _comprobador_actualizaciones_iniciado = True

    def _check_for_update() -> None:
        """Check for updates and show notification if available."""
        update_service = obtener_servicio_actualizaciones()

        if not update_service.debe_comprobar_actualizaciones():
            return

        try:
            release_info = update_service.comprobar_actualizaciones(timeout=10)

            if release_info:
                for cb in _callbacks_actualizacion:
                    cb(release_info)
                icon_path = f"{SCRIPT_PATH}/assets/images/app_transparent.png"
                toaster = NotificadorToast()

                # Determine launch URL and message based on channel
                if update_service.canal_actual == "preview":
                    launch_url = "https://github.com/ninpl/nineyasb/releases/tag/preview"
                    message = "New preview build is available!"
                else:
                    launch_url = "https://github.com/ninpl/nineyasb/releases/latest"
                    message = f"New version {release_info.version} is available!"

                toaster.show(
                    icon_path=icon_path,
                    title="Update Available",
                    message=message,
                    launch_url=launch_url,
                    scenario="reminder",
                )
            # Update last check time
            update_service.actualizar_fecha_ultima_comprobacion()

        except Exception as e:
            logging.warning("Background update check failed: %s", e)

    # Start background thread
    threading.Thread(target=_check_for_update, daemon=True, name="UpdateChecker").start()
    logging.info("Background update checker started")
