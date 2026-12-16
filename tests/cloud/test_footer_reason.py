# pyright: reportPrivateUsage=false

"""What the footer tells you about a subscription in trouble.

    python -m pytest tests/cloud/test_footer_reason.py -q

A past_due subscription carries one reason code, `payment_past_due`, for three states: still
writable, read-only, and closed. Reading the code alone would tell someone whose payment is
only being retried that their backups had stopped.
"""

from nucleo.nube.models import Access
from nucleo.nube.interfaz.ventana import _reason


def test_a_retrying_payment_names_the_problem_without_claiming_backups_stopped():
    access = Access(can_read=True, can_write=True, reason="payment_past_due")

    assert _reason(access) == "El pago ha fallado", "still writable, so nothing may be described as blocked"


def test_a_lapsed_payment_says_the_subscription_ended_once_writes_stop():
    access = Access(can_read=True, can_write=False, reason="payment_past_due")

    assert _reason(access) == "Suscripción finalizada"


def test_the_end_of_the_download_window_is_not_still_called_paused():
    access = Access(can_read=False, can_write=False, reason="payment_past_due")

    assert _reason(access) == "Suscripción caducada"


def test_an_expired_subscription_reads_the_same_however_it_lapsed():
    assert _reason(Access(reason="subscription_expired")) == "Suscripción caducada"


def test_never_having_subscribed_is_not_an_expiry():
    assert _reason(Access(reason="no_subscription")) == "Sin suscripción activa"
