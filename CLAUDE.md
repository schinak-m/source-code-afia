# Project rules

## Commands

- Install: `pip install -r requirements.txt`
- One test file: `python -m pytest tests/test_booking.py -v`
- Before you say you are done: `python -m pytest -v`

## Decisions

- Reminders should be sent to patients as SMS 24h before their appointment
- Phone bookings and WhatsApp bookings must use the same booking service
- Patients must not be charged for appointments
- The system must create a monthly report for donors
- The system serves clinics in Iraq and Bangladesh, so both countries must be supported

## Limits

- Ask before adding a new dependency
- Avoid automatically creating tests for new code you've added