# Week 5: tasks for "Spec, plan, build"

Choose **one** task. Each one arrives the way real work often does: as a short message from a colleague, with details missing. Turning it into a clear spec is your job. Where a detail is missing, decide, and write your decision in the spec.

Do not fix the other tasks at the same time. One task, one spec, one small change.

## Task B1: reminders that never arrive

> **Nasrin (call centre lead, Cox's Bazar), by email:** Our patients say they never get the SMS reminders. Patients in Duhok get them. Also, the dashboard says "214 reminders sent" yesterday, but the SMS provider's bill shows far fewer. And one mother got a reminder for an appointment she had already cancelled. Can you fix the reminders?

Code: `clinics/reminders.py`

## Task B2: the appointment at closing time

> **Dr. Hevin (clinic manager, Duhok), on WhatsApp:** Twice this week a patient arrived for a 4:00 pm appointment and we close at 4:00. The system offered it! Also the Bangladesh team says the bot offers times that have already passed that day. Please fix before we open WhatsApp booking to everyone.

Code: `clinics/slots.py`

## Task B3: the donor's main number

> **Shilan (data analyst), on Slack:** The donor asked why we "reached" 2,800 patients last month when the clinics only saw about 1,900 people. I think we're counting appointments, not people. Can you fix patients_reached? And while you're in that file: the monthly CSV has every patient's name and phone number in it. That file goes by email to the donor. I don't think it should.

Code: `clinics/donor_report.py`

---

*All people and messages are fictional and created for this course.*
