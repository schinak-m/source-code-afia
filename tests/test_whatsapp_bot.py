from datetime import datetime
from zoneinfo import ZoneInfo

from clinics.booking import BookingStore, book, find_by_phone
from clinics.whatsapp_bot import handle_message

BAGHDAD = ZoneInfo("Asia/Baghdad")
NINE_AM = datetime(2026, 12, 21, 9, 0, tzinfo=BAGHDAD)


class FakeModel:
    """Returns the same answer every time, like a well-behaved model."""

    def __init__(self, answer):
        self.answer = answer

    def classify(self, prompt):
        return self.answer


class FakeWhatsApp:
    def __init__(self):
        self.sent = []

    def send(self, to, text, token):
        self.sent.append((to, text))


def test_list_my_appointments():
    store = BookingStore()
    book(store, "DUH-1", NINE_AM, "Layla Hassan", "0750 123 4567", "antenatal check")
    reply = handle_message(
        store, "0750 123 4567", "my appointments", FakeModel({"action": "list"}), FakeWhatsApp()
    )
    assert "21 Dec 09:00" in reply


def test_cancel_my_appointment():
    store = BookingStore()
    appt = book(store, "DUH-1", NINE_AM, "Layla Hassan", "0750 123 4567")
    model = FakeModel({"action": "cancel", "appointment_id": appt.appointment_id})
    reply = handle_message(store, "0750 123 4567", "cancel please", model, FakeWhatsApp())
    assert "cancelled" in reply
    assert appt.status == "cancelled"


def test_unknown_message():
    reply = handle_message(
        BookingStore(), "0750 123 4567", "hello", FakeModel({"action": "unknown"}), FakeWhatsApp()
    )
    assert "did not understand" in reply


def test_reply_is_sent_by_whatsapp():
    whatsapp = FakeWhatsApp()
    model = FakeModel({"action": "unknown"})
    handle_message(BookingStore(), "0750 123 4567", "hi", model, whatsapp)
    assert len(whatsapp.sent) == 1


def test_find_by_phone_works_with_international_format():
    store = BookingStore()
    book(store, "DUH-1", NINE_AM, "Layla Hassan", "0750 123 4567")
    assert len(find_by_phone(store, "+964 750 123 4567")) == 1
