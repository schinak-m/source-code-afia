from datetime import datetime
from zoneinfo import ZoneInfo

import pytest

from clinics.booking import BookingStore, book, cancel
from clinics.reminders import normalise_phone, send_reminders

BAGHDAD = ZoneInfo("Asia/Baghdad")


class FakeSms:
    """Records messages instead of sending them."""

    def __init__(self, fail=False):
        self.sent = []
        self.fail = fail

    def send(self, to, text):
        if self.fail:
            raise ConnectionError("SMS provider is down")
        self.sent.append((to, text))


def test_normalise_iraqi_number():
    assert normalise_phone("0750 123 4567") == "+9647501234567"


def test_keeps_international_number():
    assert normalise_phone("+964 770 765 4321") == "+9647707654321"


def test_sends_reminder_for_tomorrow():
    store = BookingStore()
    tomorrow = datetime(2026, 11, 17, 9, 0, tzinfo=BAGHDAD)
    book(store, "DUH-1", tomorrow, "Layla Hassan", "0750 123 4567")
    now = datetime(2026, 11, 16, 10, 0, tzinfo=BAGHDAD)

    sms = FakeSms()
    assert send_reminders(store.appointments.values(), sms, now) == 1
    assert sms.sent[0][0] == "+9647501234567"


# ---------------------------------------------------------------
# YOUR TESTS: add your three unusual inputs below.
# Example ideas: a phone number from Bangladesh, an SMS provider
# that is down, or an appointment that was cancelled.
# Run with:  python -m pytest tests/test_reminders.py -v
# ---------------------------------------------------------------


def test_normalise_bangladeshi_local_number():
    assert normalise_phone("01712 345 678") == "+8801712345678"


def test_failed_sms_is_not_counted():
    store = BookingStore()
    tomorrow = datetime(2026, 11, 17, 9, 0, tzinfo=BAGHDAD)
    appt = book(store, "DUH-1", tomorrow, "Layla Hassan", "0750 123 4567")
    now = datetime(2026, 11, 16, 10, 0, tzinfo=BAGHDAD)

    sms = FakeSms(fail=True)
    assert send_reminders(store.appointments.values(), sms, now) == 0
    assert appt.reminder_sent is False


def test_cancelled_appointment_gets_no_reminder():
    store = BookingStore()
    tomorrow = datetime(2026, 11, 17, 9, 0, tzinfo=BAGHDAD)
    appt = book(store, "DUH-1", tomorrow, "Layla Hassan", "0750 123 4567")
    cancel(store, appt.appointment_id)
    now = datetime(2026, 11, 16, 10, 0, tzinfo=BAGHDAD)

    sms = FakeSms()
    assert send_reminders(store.appointments.values(), sms, now) == 0
    assert sms.sent == []
    assert appt.reminder_sent is False


def test_normalise_iraqi_mobile_without_leading_zero():
    # Patients often quote their number as "750 ..." (Asiacell),
    # "770 ..." (Korek) or "780 ..." (Zain) without the leading 0.
    assert normalise_phone("750 123 4567") == "+9647501234567"
    assert normalise_phone("770 765 4321") == "+9647707654321"
    assert normalise_phone("780 111 2222") == "+9647801112222"


def test_normalise_bare_country_code_iraq():
    assert normalise_phone("9647501234567") == "+9647501234567"


def test_normalise_bare_country_code_bangladesh():
    assert normalise_phone("8801712345678") == "+8801712345678"


def test_normalise_raises_for_unrecognised_shape():
    with pytest.raises(ValueError):
        normalise_phone("0500 123 4567")


def test_unrecognised_phone_is_not_counted():
    store = BookingStore()
    tomorrow = datetime(2026, 11, 17, 9, 0, tzinfo=BAGHDAD)
    appt = book(store, "DUH-1", tomorrow, "Layla Hassan", "0500 123 4567")
    now = datetime(2026, 11, 16, 10, 0, tzinfo=BAGHDAD)

    sms = FakeSms()
    assert send_reminders(store.appointments.values(), sms, now) == 0
    assert sms.sent == []
    assert appt.reminder_sent is False


def test_mixed_batch_only_counts_booked():
    store = BookingStore()
    tomorrow_9 = datetime(2026, 11, 17, 9, 0, tzinfo=BAGHDAD)
    tomorrow_10 = datetime(2026, 11, 17, 10, 0, tzinfo=BAGHDAD)
    book(store, "DUH-1", tomorrow_9, "Layla Hassan", "0750 123 4567")
    cancelled = book(store, "DUH-1", tomorrow_10, "Omar Ali", "0770 765 4321")
    cancel(store, cancelled.appointment_id)
    now = datetime(2026, 11, 16, 10, 0, tzinfo=BAGHDAD)

    sms = FakeSms()
    assert send_reminders(store.appointments.values(), sms, now) == 1
    assert len(sms.sent) == 1
