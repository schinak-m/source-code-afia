# Spec: reminders that never arrive

## Goal

Fix the SMS reminder functionality so that reminders are delivered correctly and only successfully sent reminders are
counted.

## Context

- The code for the SMS reminders lives in `clinics/reminders.py`
- Follow the coding pattern of the file

## Behaviour

- Normalize phone numbers for Iraq (+964) and Bangladesh (+880). Accept all of these input shapes and produce the
  `+<country><number>` form:
    - Local with leading 0 (e.g. `0750 123 4567`, `01712 345 678`)
    - International with `+` (e.g. `+964 750 123 4567`)
    - International with `00` prefix (e.g. `00964 750 123 4567`)
    - International with no `+` or `00` (e.g. `9647501234567`, `8801712345678`)
- Local numbers starting with 07 are Iraq; local numbers starting with 01 are Bangladesh (mobile numbers only).
- If a phone number fits none of the 4 shapes above raise a ValueError
- increment the `sent` counter only after an SMS reminder has been successfully sent
- Check the appointment status before sending. If status is "booked", send the reminder. If it's "cancelled" skip the
  reminder.

## Limits

- Do not add libraries
- Do not change the dataclass `Appointment` in `clinics/booking.py`

## Acceptance criteria

- [] The three issues above pass as tests
- [] Both Iraqi and Bangladeshi patients receive reminders
- [] a number that fits no shape raises a `ValueError`
- [] Failed messages are not counted
- [] Cancelled appointments receive no reminders