from datetime import datetime, time
from zoneinfo import ZoneInfo

from clinics.booking import BookingStore, book
from clinics.donor_report import count_by_status, monthly_report_csv, patients_reached
from clinics.slots import Clinic

BAGHDAD = ZoneInfo("Asia/Baghdad")
CLINICS = {"DUH-1": Clinic("DUH-1", "Afia Duhok", "Asia/Baghdad", time(8), time(12))}


def make_store():
    store = BookingStore()
    book(store, "DUH-1", datetime(2026, 11, 16, 9, 0, tzinfo=BAGHDAD),
         "Layla Hassan", "0750 123 4567", "antenatal check")
    book(store, "DUH-1", datetime(2026, 11, 17, 9, 0, tzinfo=BAGHDAD),
         "Omar Ali", "0770 765 4321", "diabetes follow-up")
    return store


def test_report_has_one_row_per_appointment():
    csv_text = monthly_report_csv(make_store().appointments.values(), CLINICS, 2026, 11)
    assert len(csv_text.strip().splitlines()) == 3  # header + 2 rows


def test_patients_reached():
    assert patients_reached(make_store().appointments.values(), 2026, 11) == 2


def test_count_by_status():
    assert count_by_status(make_store().appointments.values(), 2026, 11) == {"booked": 2}


# ---------------------------------------------------------------
# YOUR TESTS: add your three unusual inputs below.
# Example ideas: the same patient coming twice, a cancelled
# appointment, or reading the CSV as if you were the donor.
# Run with:  python -m pytest tests/test_donor_report.py -v
# ---------------------------------------------------------------
