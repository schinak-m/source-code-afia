from datetime import date, datetime, time

from clinics.slots import Clinic, available_slots, day_slots

DUHOK = Clinic("DUH-1", "Afia Duhok", "Asia/Baghdad", time(8, 0), time(12, 0))
COXS_BAZAR = Clinic("CXB-2", "Afia Camp 2", "Asia/Dhaka", time(9, 0), time(13, 0))

MONDAY = date(2026, 11, 16)
FRIDAY = date(2026, 11, 20)


def test_first_slot_is_opening_time():
    slots = day_slots(DUHOK, MONDAY)
    assert slots[0].hour == 8 and slots[0].minute == 0


def test_slots_are_20_minutes_apart():
    slots = day_slots(DUHOK, MONDAY)
    assert (slots[1] - slots[0]).seconds == 20 * 60


def test_closed_on_friday():
    assert day_slots(DUHOK, FRIDAY) == []


def test_booked_slot_is_not_available():
    first = day_slots(DUHOK, MONDAY)[0]
    early_morning = datetime(2026, 11, 16, 6, 0)  # 06:00 local, before opening
    free = available_slots(DUHOK, MONDAY, booked={first}, now=early_morning)
    assert first not in free


# ---------------------------------------------------------------
# YOUR TESTS: add your three unusual inputs below.
# Example ideas: count the slots in one morning, a clinic in
# Bangladesh, or calling available_slots without `now`.
# Run with:  python -m pytest tests/test_slots.py -v
# ---------------------------------------------------------------
