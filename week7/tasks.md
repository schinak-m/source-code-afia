# Week 7: tasks for "Ticket to merge"

Choose **two** tasks. Turn each message into a ticket as a GitHub Issue, using the issue template "Ticket". Then decide which ticket goes to the agent and which stays with a person, and write why.

## Task B7-1: closing days

> **Dr. Hevin (clinic manager, Duhok), on WhatsApp:** From January the Duhok clinics are closed on Fridays. The Cox's Bazar clinics are closed on Fridays and Saturdays. The bot still offers slots on those days. Please fix it before the new year.

Code: `clinics/slots.py`

## Task B7-2: one patient, two records

> **Nasrin (call centre lead, Cox's Bazar), by email:** Many patients are in the system twice: the same phone number with the name spelled two ways, or the same name with an old and a new number. Can the agent merge the duplicates? Then each patient has one record.

Code: `clinics/booking.py`

## Task B7-3: the no-show list

> **Shilan (data analyst), on Slack:** Clinic managers want a weekly list of no-shows, so the call centre can phone those patients. A no-show is an appointment in the past that is still "booked". A CSV with all the details would be perfect. I'll email it to the managers every Monday.

Code: `clinics/donor_report.py` (or a new module next to it)

---

*All people and messages are fictional and created for this course.*
