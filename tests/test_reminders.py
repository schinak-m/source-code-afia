from datetime import datetime
from zoneinfo import ZoneInfo

from clinics.booking import BookingStore, book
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
