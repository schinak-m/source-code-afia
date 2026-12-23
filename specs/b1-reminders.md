# Spec: reminders that never arrive

## Goal

Fix the SMS reminder functionality so that reminders are delivered correctly and only successfully sent reminders are
counted.

## Context

- The code for the SMS reminders lives in `clinics/reminders.py`
- Follow the coding pattern of the file

## Behaviour

- Normalize phone numbers for both Iraq and Bangladesh, while supporting local and international formats.
- increment the `sent` counter only after an SMS reminder has been successfully sent
- Check the appointment status before sending. If status is "booked", send the reminder. If it's "cancelled" skip the
  reminder.

## Limits

- Do not add libraries
- Do not change the dataclass `Appointment` in `clinics/booking.py`

## Acceptance criteria

- [ ] The three issues above pass as tests
- [ ] Both Iraqi and Bangladeshi patients receive reminders
- [ ] Failed messages are not counted
- [ ] Cancelled appointments receive no reminders