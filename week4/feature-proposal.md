# Week 4: the donor's request

*An email from Afia's main donor, a government development agency in Europe, received on 1 December. Shortened.*

> Dear Afia team,
>
> Thank you for the monthly reports. From January, we would like two changes.
>
> **1. Patient-level data.** For verification, please include in the monthly report each patient's name, phone number and reason for the visit. Our auditors will check a sample by calling patients.
>
> **2. No-show prediction.** About one in four appointments is missed. We will fund a pilot of an AI model that predicts which patients will not come. Clinics can then book an extra patient in those slots. Patients with a high predicted no-show risk should confirm their appointment by phone 24 hours before. If they do not confirm, their slot is given to someone on the waiting list.
>
> We would like the pilot to start in February in all 14 clinics.

## Facts the team collected

| Missed appointments, September and October | Booked | Missed |
| --- | --- | --- |
| Duhok clinics (5) | 3,900 | 18% |
| Ninewa clinics (4) | 3,100 | 23% |
| Cox's Bazar clinics (5) | 4,200 | 31% |
| All clinics | 11,200 | 24% |

- Patients who live more than 10 km from the clinic miss 35% of appointments. Patients who live closer miss 17%.
- Many patients share a phone with their family. In the camps near Cox's Bazar, the call centre estimates that about half of the phone numbers are shared.
- Patients book in Kurdish (Badini dialect in Duhok), Arabic, Bengali or Rohingya. The WhatsApp bot understands Arabic and English well. Its Kurdish is weak. Rohingya patients usually book by voice message or by phone.
- The data analyst suggested these inputs for the model: past missed appointments, distance from the clinic, age, sex, reason for the visit, clinic, booking language, and whether the patient booked by phone or WhatsApp.
- When patients book, the call-centre agent says: "We will use your information to give you care." Nothing is said about sharing data with the donor or about predictions.
- The current donor report is built by `clinics/donor_report.py`. Read it before you start.

*All names and numbers are fictional and created for this course.*
