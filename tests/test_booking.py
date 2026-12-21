from datetime import datetime
from zoneinfo import ZoneInfo

import pytest

from clinics.booking import BookingStore, SlotTakenError, book, cancel, find_by_phone

BAGHDAD = ZoneInfo("Asia/Baghdad")
NINE_AM = datetime(2026, 11, 16, 9, 0, tzinfo=BAGHDAD)


def test_book_a_free_slot():
    store = BookingStore()
    appt = book(store, "DUH-1", NINE_AM, "Layla Hassan", "0750 123 4567")
    assert appt.status == "booked"


def test_cannot_book_the_same_slot_twice():
    store = BookingStore()
    book(store, "DUH-1", NINE_AM, "Layla Hassan", "0750 123 4567")
    with pytest.raises(SlotTakenError):
        book(store, "DUH-1", NINE_AM, "Omar Ali", "0770 765 4321")


def test_cancel_an_appointment():
    store = BookingStore()
    appt = book(store, "DUH-1", NINE_AM, "Layla Hassan", "0750 123 4567")
    assert cancel(store, appt.appointment_id).status == "cancelled"


def test_find_by_phone():
    store = BookingStore()
    book(store, "DUH-1", NINE_AM, "Layla Hassan", "0750 123 4567")
    assert len(find_by_phone(store, "0750 123 4567")) == 1
    assert find_by_phone(store, "0770 123 4567") == []  # a different patient


# ---------------------------------------------------------------
# YOUR TESTS: add your three unusual inputs below.
# Example ideas: book a slot that was cancelled, search for a
# patient whose number is written differently, or one patient
# booking many slots.
# Run with:  python -m pytest tests/test_booking.py -v
# ---------------------------------------------------------------
