import logging
import time
from collections.abc import Callable
from dataclasses import replace
from functools import partial
from pathlib import Path
from typing import Any, override

from PyQt6.QtCore import QObject, QSettings, Qt, QTimer, pyqtSignal
from PyQt6.QtGui import QCloseEvent, QFont
from PyQt6.QtWidgets import (
    QApplication,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QStackedLayout,
    QVBoxLayout,
    QWidget,
)

from nucleo.nube.api import ApiClient, ApiError, approve_uri
from nucleo.nube.autobackup import mark_in_sync
from nucleo.nube.constants import (
    BACKUPS_UNAVAILABLE,
    BAD_SIGN_IN,
    BASE_URL,
    DEVICE_CODE_TTL_S,
    DEVICE_POLL_INTERVAL_S,
    EXPIRED_CODE_APP,
    MIN_SPINNER_MS,
)
from nucleo.nube.errors import SnapshotError
from nucleo.nube.logs import set_level
from nucleo.nube.models import Access, Account, Snapshot, format_size, parse_timestamp
from nucleo.nube.operations import Operations
from nucleo.nube.schedule import create as create_task
from nucleo.nube.schedule import remove as remove_task
from nucleo.nube.session import Session, cloud_dir
from nucleo.nube.settings import Settings as CloudSettings
from nucleo.nube.settings import clean_rules
from nucleo.nube.settings import load as load_settings
from nucleo.nube.settings import save as save_settings
from nucleo.nube.snapshot import collect_files
from nucleo.nube.interfaz.vista_copias_seguridad import BackupsView
from nucleo.nube.interfaz.vista_conexion import ConnectView
from nucleo.nube.interfaz.vista_ajustes import SettingsView
from nucleo.nube.workers import device_name
from nucleo.interfaz.componentes.boton import Boton
from nucleo.interfaz.componentes.dialogo_entrada import DialogoEntrada
from nucleo.interfaz.componentes.cargador import CargadorCircular
from nucleo.interfaz.tema import FAMILIAS_FUENTE, obtener_tokens, clave_tema
from nucleo.interfaz.vistas.base_vista import VistaBase
from nucleo.utilidades.utilidades_shell import abrir_shell
from ajustes import DEFAULT_CONFIG_DIRECTORY, WEBSITE_DOCS_URL

logger = logging.getLogger(__name__)

DEFAULT_SIZE = (1000, 700)
MIN_SIZE = (820, 480)

POLL_INTERVAL_MS = DEVICE_POLL_INTERVAL_S * 1000
POLL_TIMEOUT_MS = DEVICE_CODE_TTL_S * 1000
STORAGE_WARN_RATIO = 0.8
"""Fraction of the storage limit that turns the footer amber."""


class CloudWindow(VistaBase, QMainWindow):
    """Owns the session and swaps between the three pages: loading, sign-in, backups."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle('NineYASB Cloud')
        self.setMinimumSize(*MIN_SIZE)
        self._restore_geometry()

        self._session = Session()
        self._api = ApiClient(self._session, self)
        self._api.signed_out.connect(self._on_signed_out)

        self._account: Account | None = None
        self._settings = load_settings()
        self._snapshots: list[Snapshot] = []
        self._dialog: DialogoEntrada | None = None
        self._spinner_since: float | None = None

        self._ops = Operations(self._api, self._session, self)
        self._ops.status.connect(self._on_op_status)
        self._ops.failed.connect(self._on_op_failed)
        self._ops.backed_up.connect(self._on_backed_up)
        self._ops.delete_finished.connect(self._on_delete_finished)
        self._ops.note_saved.connect(self._on_note_saved)
        self._ops.shared.connect(self._on_shared)
        self._ops.unshared.connect(self._on_unshared)
        self._ops.restored.connect(self._on_restored)
        self._ops.saved.connect(self._on_saved)

        self._sign_in = SignInFlow(self._api, self)
        self._sign_in.code_ready.connect(self._on_code_ready)
        self._sign_in.signed_in.connect(self._on_signed_in)
        self._sign_in.failed.connect(self._on_sign_in_failed)

        self.construir_icono_aplicacion()
        self.construir_vista()
        self._init_ui()

        QTimer.singleShot(0, self._startup)

    def _restore_geometry(self) -> None:
        """Reopen at the size the user left, or fall back to a default that fits the screen."""
        saved = QSettings("YASB", "Cloud").value("window/geometry")
        if saved is not None and self.restoreGeometry(saved) and self._is_on_screen():
            return
        screen = self.screen() or QApplication.primaryScreen()
        available = screen.availableGeometry() if screen else None
        width, height = DEFAULT_SIZE
        if available is not None:
            width = min(width, available.width())
            height = min(height, available.height())
        self.resize(width, height)

    def _is_on_screen(self) -> bool:
        """A geometry saved on a monitor that is no longer connected must not be restored."""
        return any(s.availableGeometry().intersects(self.frameGeometry()) for s in QApplication.screens())

    def _init_ui(self) -> None:
        app_font = QFont()
        app_font.setFamilies(list(FAMILIAS_FUENTE))
        self.setFont(app_font)

        central = QWidget(self)
        central.setFont(app_font)
        self.setCentralWidget(central)

        root = QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        pages = QWidget(central)
        self.stack = QStackedLayout(pages)
        root.addWidget(pages, stretch=1)

        loading = QWidget(central)
        spinner_box = QVBoxLayout(loading)
        spinner_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        spinner_box.addWidget(CargadorCircular(size=48, color=obtener_tokens()["text_primary"], parent=loading, pen_width=2))
        self.stack.addWidget(loading)

        self.vista_conexion = ConnectView()
        self.vista_conexion.connect_requested.connect(self._start_sign_in)
        self.vista_conexion.cancel_requested.connect(self._cancel_sign_in)
        self.vista_conexion.reopen_requested.connect(self._sign_in.open_browser)
        self.stack.addWidget(self.vista_conexion)

        self.vista_copias_seguridad = BackupsView()
        self.vista_copias_seguridad.backup_now_requested.connect(self._handle_backup_now)
        self.vista_copias_seguridad.restore_requested.connect(self._handle_restore)
        self.vista_copias_seguridad.download_requested.connect(self._handle_download)
        self.vista_copias_seguridad.delete_requested.connect(self._ops.delete)
        self.vista_copias_seguridad.rename_requested.connect(self._handle_rename)
        self.vista_copias_seguridad.share_requested.connect(self._handle_share)
        self.vista_copias_seguridad.unshare_requested.connect(self._ops.unshare)
        self.vista_copias_seguridad.copy_link_requested.connect(self._handle_copy_link)
        self.vista_copias_seguridad.load_more_requested.connect(self._fetch_backups)
        self.vista_copias_seguridad.settings_requested.connect(self._show_settings)
        self._ops.busy.connect(self.vista_copias_seguridad.set_busy)
        self.stack.addWidget(self.vista_copias_seguridad)

        self.vista_ajustes = SettingsView()
        self.vista_ajustes.back_requested.connect(lambda: self.stack.setCurrentWidget(self.vista_copias_seguridad))
        self.vista_ajustes.rules_changed.connect(self._save_rules)
        self.vista_ajustes.auto_backup_changed.connect(self._save_auto_backup)
        self.vista_ajustes.debug_logging_changed.connect(self._save_debug_logging)
        self.vista_ajustes.preview_requested.connect(self._preview_excluded)
        self.vista_ajustes.add_rule_requested.connect(self._handle_add_rule)
        self.vista_ajustes.docs_requested.connect(lambda: abrir_shell(WEBSITE_DOCS_URL))
        self.vista_ajustes.open_log_requested.connect(lambda: abrir_shell(str(cloud_dir())))
        self.stack.addWidget(self.vista_ajustes)

        self.footer = Footer(central)
        self.footer.manage_requested.connect(lambda: abrir_shell(BASE_URL))
        self.footer.sign_out_requested.connect(self._sign_out)
        root.addWidget(self.footer)
        self.footer.hide()

    def _startup(self) -> None:
        if self._session.load():
            self._spinner_since = time.monotonic()
            self._load_account()
        else:
            self._settle(self._show_connect)

    def _on_signed_out(self) -> None:
        self._stop_work()
        self._show_connect()

    def _show_connect(self) -> None:
        self._sign_in.cancel()
        self.footer.hide()
        self.vista_conexion.show_idle()
        self.stack.setCurrentWidget(self.vista_conexion)

    def _start_sign_in(self) -> None:
        if self._session.load():
            self._load_account()
            return

        self.vista_conexion.show_connecting()
        self._sign_in.start()

    def _on_code_ready(self, user_code: str) -> None:
        self.vista_conexion.show_waiting(user_code)

    def _cancel_sign_in(self) -> None:
        self._sign_in.cancel()
        self._show_connect()

    def _on_signed_in(self, payload: dict[str, Any]) -> None:
        if not self._session.apply_login(payload):
            self._on_sign_in_failed(BAD_SIGN_IN, 'No se pudo iniciar sesión')
            return
        self._load_account()

    def _on_sign_in_failed(self, message: str, title: str) -> None:
        self.vista_conexion.show_error(message, title=title)

    def _sign_out(self) -> None:
        """Order matters: `_stop_work` aborts every tracked call, and the logout request is
        one, so firing it first meant aborting it a line later."""
        self._stop_work()
        self._api.logout()
        self._session.sign_out()
        self._show_connect()

    def _stop_work(self) -> None:
        # A run left going holds the config lock, so every later one is refused until the
        # app restarts. The server can end a session too, so this is not only the button's job.
        self._ops.cancel_active()
        self._api.abort_all()

    def _load_account(self, *, refresh_list: bool = True) -> None:
        call = self._api.me()
        call.succeeded.connect(partial(self._on_account, refresh_list=refresh_list))
        call.failed.connect(self._on_account_failed)

    def _settle(self, action: Callable[[], object]) -> None:
        """Run *action* once the startup spinner has been up long enough to be seen. Only
        startup sets the clock; every other path runs immediately."""
        if self._spinner_since is None:
            action()
            return
        waited_ms = int((time.monotonic() - self._spinner_since) * 1000)
        self._spinner_since = None
        QTimer.singleShot(max(0, MIN_SPINNER_MS - waited_ms), action)

    def _on_account(self, payload: dict[str, Any], refresh_list: bool = True) -> None:
        self._account = Account.from_json(payload)
        self._ops.set_account(self._account)
        self.vista_ajustes.set_can_write(self._account.access.can_write)
        self._settle(lambda: self._show_backups(refresh_list))

    def _show_backups(self, refresh_list: bool = True) -> None:
        if self._account is None:
            return
        self.footer.set_account(self._account)
        self.footer.show()
        self.vista_copias_seguridad.set_can_write(self._account.access.can_write)
        self.stack.setCurrentWidget(self.vista_copias_seguridad)
        if refresh_list:
            self._fetch_backups()

    def _on_account_failed(self, error: ApiError) -> None:
        if error.is_auth_failure:
            self._session.sign_out()
            self._settle(self._show_connect)
            return
        self._settle(lambda: self._fail_to_connect(error))

    def _fail_to_connect(self, error: ApiError) -> None:
        self._show_connect()
        self.vista_conexion.show_error(str(error), title="Could Not Connect")

    def _fetch_backups(self, offset: int = 0) -> None:
        if self._account is not None and not self._account.access.can_read:
            self.vista_copias_seguridad.set_snapshots([], empty_message=BACKUPS_UNAVAILABLE)
            return
        call = self._api.list_backups(offset)
        call.succeeded.connect(self._on_backups)
        call.failed.connect(self._on_backups_failed)

    def _on_backups_failed(self, error: ApiError) -> None:
        self.vista_copias_seguridad.loading_failed()
        self.vista_copias_seguridad.show_error(str(error), title='No se pudieron cargar las copias')

    def _on_backups(self, payload: dict[str, Any]) -> None:
        """The first page replaces, every page after it appends. Which one comes from the
        response, so replies arriving out of order cannot make page two overwrite the list."""
        page = [Snapshot.from_json(entry) for entry in payload.get("backups", [])]
        total = int(payload.get("total", 0) or 0)

        if payload.get("offset"):
            self._snapshots.extend(page)
            self.vista_copias_seguridad.append_snapshots(page, total=total)
        else:
            self._snapshots = page
            self.vista_copias_seguridad.set_snapshots(page, total=total)

    def _show_settings(self) -> None:
        self.vista_ajustes.set_settings(self._settings)
        self.vista_ajustes.set_can_write(self._account is not None and self._account.access.can_write)
        self.stack.setCurrentWidget(self.vista_ajustes)

    def _save_debug_logging(self, enabled: bool) -> None:
        if not self._store(replace(self._settings, debug_logging=enabled)):
            self.vista_ajustes.set_settings(self._settings)
            return
        set_level(enabled)

    def _save_rules(self, rules: list[str]) -> None:
        self._store(replace(self._settings, exclude=clean_rules(rules)))

    def _save_auto_backup(self, enabled: bool) -> None:
        """The toggle is the scheduled task: on creates it, off deletes it."""
        if not self._store(replace(self._settings, auto_backup=enabled)) and enabled:
            self.vista_ajustes.set_settings(self._settings)
            return

        if not enabled:
            # State kept on purpose: it stays true while off, so re-enabling only backs up
            # if something actually changed.
            ok, detail = remove_task()
            if not ok:
                logger.warning("scheduled task could not be removed: %s", detail)
                self.vista_copias_seguridad.show_error(
                    f"La copia automática se desactivó, pero no se pudo eliminar su tarea programada. {detail}",
                    title='No se pudo eliminar la tarea',
                )
            return

        ok, detail = create_task()
        if not ok:
            logger.warning("scheduled task could not be created: %s", detail)
            # The setting is saved but nothing will run it, so this has to be said out loud
            # rather than left to the log.
            self.vista_ajustes.set_settings(replace(self._settings, auto_backup=False))
            self._store(replace(self._settings, auto_backup=False))
            self.vista_copias_seguridad.show_error(
                f"No se pudo programar la copia automática. {detail}",
                title='No se pudieron programar las copias',
            )
            return

    def _store(self, settings: CloudSettings) -> bool:
        """Keep the change even when the file will not write. Reports whether it stuck.

        The return value matters for the auto backup toggle: scheduling a task whose setting
        never reached disk gives you a task that reads off and does nothing, for ever.
        """
        self._settings = settings
        if save_settings(settings):
            return True

        self.vista_copias_seguridad.show_error(
            'No se pudieron guardar los ajustes; se perderán al cerrar NineYASB Cloud.',
            title='No se pudieron guardar los ajustes',
        )
        return False

    def _handle_add_rule(self) -> None:
        """One rule per dialog. The same DialogoEntrada the note and rename use."""
        self._dialog = DialogoEntrada(
            parent=self,
            title='Añadir regla',
            content='Los archivos que coincidan con este patrón se excluirán de todas las copias:',
            placeholder='p. ej., *.env o secretos/*',
            primary_button_text='Añadir',
            close_button_text='Cancelar',
        )
        self._dialog.accepted.connect(self.vista_ajustes.add_rule)
        self._dialog.show_dialog()

    def _preview_excluded(self) -> None:
        """Collect twice, with and without the rules, and report the difference."""
        try:
            root = Path(DEFAULT_CONFIG_DIRECTORY)
            everything = collect_files(root)
            kept = collect_files(root, self._settings.exclude)
        except SnapshotError as exc:
            self.vista_copias_seguridad.show_error(str(exc), title='No se pudo leer la configuración')
            return

        removed = len(everything) - len(kept)
        saved = sum(c.size for c in everything) - sum(c.size for c in kept)
        self.vista_ajustes.show_preview(removed, len(everything), format_size(saved))

    def _snapshot(self, snapshot_id: str) -> Snapshot | None:
        return next((s for s in self._snapshots if s.id == snapshot_id), None)

    def _handle_backup_now(self) -> None:
        self._dialog = DialogoEntrada(
            parent=self,
            title='Nota de la copia',
            content='Escribe una etiqueta o nota opcional para esta copia (máximo 100 caracteres):',
            placeholder='p. ej., mi tema oscuro personalizado',
            primary_button_text='Crear copia',
            close_button_text='Cancelar',
        )
        self._dialog.accepted.connect(self._ops.backup)
        self._dialog.show_dialog()

    def _handle_restore(self, snapshot_id: str) -> None:
        snapshot = self._snapshot(snapshot_id)
        if snapshot is None:
            return
        self.vista_copias_seguridad.confirm(
            '¿Restaurar esta copia?',
            'NineYASB se cerrará, reemplazará tus archivos y volverá a iniciarse. '
            'Antes guardará una copia de tu configuración actual.',
            'Restaurar',
            lambda: self._ops.restore(snapshot_id),
        )

    def _handle_download(self, snapshot_id: str) -> None:
        snapshot = self._snapshot(snapshot_id)
        if snapshot is None:
            return
        chosen = QFileDialog.getExistingDirectory(self, 'Elige dónde guardar esta copia')
        if not chosen:
            return

        # Its own folder, so a snapshot cannot overwrite files already in there.
        stamp = snapshot.created_at[:19].replace(":", "-").replace("T", "-")
        target = Path(chosen) / f"yasb-backup-{stamp}"
        self._ops.save_copy(snapshot_id, target)

    def _handle_rename(self, snapshot_id: str) -> None:
        snapshot = self._snapshot(snapshot_id)
        if snapshot is None:
            return
        self._dialog = DialogoEntrada(
            parent=self,
            title='Editar nota',
            content='Cambia el nombre de esta copia para identificarla más adelante',
            text=snapshot.note,
            placeholder='p. ej., mi tema oscuro personalizado',
            primary_button_text='Guardar',
            close_button_text='Cancelar',
        )
        self._dialog.accepted.connect(partial(self._ops.save_note, snapshot))
        self._dialog.show_dialog()

    def _handle_share(self, snapshot_id: str) -> None:
        self.vista_copias_seguridad.confirm(
            '¿Compartir públicamente?',
            'Cualquiera que tenga el enlace podrá descargar esta copia. Se publicará tu configuración '
            "as it is, including any API keys or tokens it contains.\n\n"
            'Puedes dejar de compartirla cuando quieras para invalidar el enlace.',
            'Compartir',
            lambda: self._ops.share(snapshot_id),
            accent_action=True,
        )

    def _handle_copy_link(self, snapshot_id: str) -> None:
        snapshot = self._snapshot(snapshot_id)
        if snapshot is not None and snapshot.share_url:
            self.vista_copias_seguridad.show_share_link(snapshot.share_url)

    def _replace(self, snapshot: Snapshot) -> None:
        """Swap one snapshot in the local list and rebuild only its card."""
        self._snapshots = [snapshot if s.id == snapshot.id else s for s in self._snapshots]
        self.vista_copias_seguridad.replace_row(snapshot)

    def _on_note_saved(self, snapshot_id: str, note: str) -> None:
        snapshot = self._snapshot(snapshot_id)
        if snapshot is not None:
            self._replace(replace(snapshot, note=note))

    def _on_shared(self, snapshot_id: str, url: str) -> None:
        snapshot = self._snapshot(snapshot_id)
        if snapshot is not None:
            self._replace(replace(snapshot, share_url=url))
        if url:
            self.vista_copias_seguridad.show_share_link(url)

    def _on_unshared(self, snapshot_id: str) -> None:
        snapshot = self._snapshot(snapshot_id)
        if snapshot is not None:
            self._replace(replace(snapshot, share_url=""))

    def _mark_in_sync(self) -> None:
        """Tell the automatic backup that the cloud now matches the disk, or a manual backup
        is followed a minute later by an automatic one uploading the same thing."""
        mark_in_sync(self._settings.exclude)

    def _on_backed_up(self, snapshot_id: str) -> None:
        """Fetch the one row that was just created rather than reloading the list."""
        self._mark_in_sync()
        call = self._api.get_backup(snapshot_id)
        call.succeeded.connect(self._on_new_backup)

        # The upload succeeded, so a failure here is only a missing row. Saying nothing would
        # read as the backup having been lost.
        def row_failed(_error: ApiError) -> None:
            self.vista_copias_seguridad.show_error(
                'La copia se guardó, pero no se pudo actualizar la lista. Vuelve a abrir la ventana para verla.',
                title='Copia completada',
            )

        call.failed.connect(row_failed)
        # Storage used changed, so the footer is refetched either way.
        self._load_account(refresh_list=False)

    def _on_new_backup(self, payload: dict[str, Any]) -> None:
        snapshot = Snapshot.from_json(payload)
        if snapshot.id and self._snapshot(snapshot.id) is None:
            self._snapshots.insert(0, snapshot)
            self.vista_copias_seguridad.insert_row(snapshot)

    def _on_op_status(self, message: str) -> None:
        self.vista_copias_seguridad.set_busy(True, message)

    def _on_op_failed(self, message: str) -> None:
        self.vista_copias_seguridad.show_error(message, title="Something Went Wrong")

    def _on_delete_finished(self, snapshot_id: str, ok: bool) -> None:
        self.vista_copias_seguridad.finish_delete(snapshot_id, ok)
        if ok:
            self._snapshots = [s for s in self._snapshots if s.id != snapshot_id]
            self._load_account(refresh_list=False)

    def _on_saved(self, folder: object) -> None:
        abrir_shell(str(folder))

    def _on_restored(self, result: object) -> None:
        self._mark_in_sync()
        if getattr(result, "bar_was_running", False) and not getattr(result, "bar_restarted", False):
            self.vista_copias_seguridad.show_error(
                'La configuración se restauró, pero NineYASB no se reinició. Inícialo manualmente.',
                title='Restauración completada',
            )

    @override
    def closeEvent(self, a0: QCloseEvent | None) -> None:
        QSettings("YASB", "Cloud").setValue("window/geometry", self.saveGeometry())
        self._sign_in.cancel()
        self._ops.cancel_active()
        self._api.abort_all()
        super().closeEvent(a0)


def _reason(access: Access) -> str:
    # What is actually restricted, not why. A past_due subscription carries one reason code
    # for three different states - writes fine, writes stopped, everything stopped - so
    # keying off the code alone reported a stopped subscription while backups still ran.
    if access.reason == "no_subscription":
        return 'Sin suscripción activa'
    if not access.can_read:
        return 'Suscripción caducada'
    if not access.can_write:
        # Paired with the deletion date, so this half names the cause and that half the cost.
        return 'Suscripción finalizada'
    if access.reason == "payment_past_due":
        # Still writable, so this states the problem without claiming anything is blocked.
        return 'El pago ha fallado'
    return ""


def _read_deadline(access: Access) -> str:
    if access.can_write or not access.can_read or not access.read_until:
        return ""
    moment = parse_timestamp(access.read_until)
    return f"Backups deleted {moment.astimezone():%d %b}" if moment else ""


def _footer_state(account: Account) -> str:
    limits, usage = account.limits, account.usage
    if not account.access.can_write:
        return "critical"
    if limits.max_storage_bytes > 0 and usage.bytes >= limits.max_storage_bytes * STORAGE_WARN_RATIO:
        return "caution"
    if account.subscription is not None and not account.subscription.is_active:
        return "caution"
    return "normal"


class Footer(QFrame):
    """Who is signed in, what the plan allows, and how much of it is used."""

    manage_requested = pyqtSignal()
    sign_out_requested = pyqtSignal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("CloudFooter")
        self.setFixedHeight(48)
        self._clave_tema = clave_tema()
        self._state = "normal"

        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 0, 16, 0)
        layout.setSpacing(10)

        self._details = QLabel("")
        layout.addWidget(self._details, alignment=Qt.AlignmentFlag.AlignVCenter)

        layout.addStretch()

        self._email = QLabel("")
        layout.addWidget(self._email, alignment=Qt.AlignmentFlag.AlignVCenter)

        self._manage = Boton('Administrar cuenta', variant="default", font_size=13)
        self._manage.setFixedHeight(28)
        self._manage.clicked.connect(self.manage_requested.emit)
        layout.addWidget(self._manage)

        self._sign_out = Boton('Cerrar sesión', variant="default", font_size=13)
        self._sign_out.setFixedHeight(28)
        self._sign_out.clicked.connect(self.sign_out_requested.emit)
        layout.addWidget(self._sign_out)

        self.apply_styles()
        app = QApplication.instance()
        if app:
            app.paletteChanged.connect(self._on_palette_changed)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]

    def set_account(self, account: Account) -> None:
        subscription = account.subscription
        limits, usage = account.limits, account.usage

        reason = _reason(account.access)
        if not reason:
            reason = subscription.plan_id.title() if subscription else 'Sin suscripción'

        self._email.setText(account.email)

        parts = [reason]
        if deadline := _read_deadline(account.access):
            parts.append(deadline)
        if account.access.can_write and limits.max_storage_bytes > 0:
            parts.append(f"{format_size(usage.bytes)} of {format_size(limits.max_storage_bytes)}")

        self._details.setText(" · ".join(parts))
        self._state = _footer_state(account)
        self.apply_styles()

    def _on_palette_changed(self) -> None:
        key = clave_tema()
        if key == self._clave_tema:
            return
        self._clave_tema = key
        self.apply_styles()

    def apply_styles(self) -> None:
        t = obtener_tokens()
        base = QLabel().font()
        base.setFamilies(list(FAMILIAS_FUENTE))
        base.setPixelSize(13)
        for label in (self._details, self._email):
            label.setFont(base)
            label.setStyleSheet(f"color: {t['text_secondary']}; background: transparent;")

        background = {
            "critical": t["system_critical_bg"],
            "caution": t["system_caution_bg"],
        }.get(self._state, t["layer_alt"])

        self.setStyleSheet(f"""
            QFrame#CloudFooter {{
                background-color: {background};
                border-top: 1px solid {t["divider_stroke_default"]};
            }}
        """)


class SignInFlow(QObject):
    """Emits exactly one of `signed_in` or `failed` per attempt."""

    code_ready = pyqtSignal(str)  # user_code, for the waiting screen
    signed_in = pyqtSignal(dict)  # the token payload
    failed = pyqtSignal(str, str)  # message, dialog title

    def __init__(self, api: ApiClient, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._api = api
        self._device_code = ""
        self._verification_uri = ""
        self._elapsed_ms = 0

        self._poll = QTimer(self)
        self._poll.setInterval(POLL_INTERVAL_MS)
        self._poll.timeout.connect(self._tick)

    def start(self) -> None:
        call = self._api.request_device_code(device_name())
        call.succeeded.connect(self._on_code)
        call.failed.connect(self._on_code_failed)

    def _on_code_failed(self, error: ApiError) -> None:
        self.failed.emit(str(error), 'No se pudo iniciar sesión')

    def cancel(self) -> None:
        self._poll.stop()
        self._device_code = ""

    def open_browser(self) -> None:
        if self._verification_uri:
            abrir_shell(self._verification_uri)

    def _on_code(self, payload: dict[str, Any]) -> None:
        self._device_code = str(payload.get("device_code") or "")
        if not self._device_code:
            # Without it there is nothing to poll for. Starting anyway put a blank code on
            # screen and waited forever, which is the one outcome this class promises not to
            # have: exactly one of signed_in or failed, per attempt.
            self.failed.emit(BAD_SIGN_IN, 'No se pudo iniciar sesión')
            return

        # Refused rather than opened when it is not on our own site - see approve_uri. Treated
        # as a failed attempt rather than carrying on: there would be no browser to approve in
        # and no address to reach it at, so polling would only spin until the code expired -
        # the same dead wait the missing device_code above exists to prevent.
        self._verification_uri = approve_uri(payload)
        if not self._verification_uri:
            self.failed.emit(BAD_SIGN_IN, 'No se pudo iniciar sesión')
            return

        self._elapsed_ms = 0
        self.code_ready.emit(payload.get("user_code", ""))
        self.open_browser()
        self._poll.start()

    def _tick(self) -> None:
        if not self._device_code:
            self._poll.stop()
            return

        self._elapsed_ms += POLL_INTERVAL_MS
        if self._elapsed_ms >= POLL_TIMEOUT_MS:
            self.cancel()
            self.failed.emit(EXPIRED_CODE_APP, 'La solicitud ha caducado')
            return

        call = self._api.poll_device_token(self._device_code)
        call.succeeded.connect(self._on_token)
        call.failed.connect(self._on_poll_failed)

    def _on_token(self, payload: dict[str, Any]) -> None:
        # A poll still in flight when cancel() ran lands here. The cleared code says the
        # attempt is over, so do not sign anyone in on the way out.
        if not self._device_code:
            return
        self.cancel()
        self.signed_in.emit(payload)

    def _on_poll_failed(self, error: ApiError) -> None:
        if not self._device_code:
            return
        # Still waiting, not a failure.
        if error.code in ("authorization_pending", "slow_down"):
            return
        self.cancel()
        message = {
            "access_denied": 'La solicitud se rechazó en el navegador.',
            "expired_token": EXPIRED_CODE_APP,
        }.get(error.code, str(error))
        self.failed.emit(message, 'No se pudo iniciar sesión')
