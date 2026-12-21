# Case B: Afia Health Network

Afia is an international NGO that runs 14 clinics. Nine are in Duhok and Ninewa in northern Iraq. Five are in camps near Cox's Bazar in Bangladesh. The clinics offer check-ups for pregnant women, care for diabetes and high blood pressure, and children's vaccinations. Everything is free for patients. Afia's money comes from donors, who ask for a report every month.

Patients book appointments by phone with a call centre, or through a WhatsApp bot. Both use the same booking service. About one patient in four does not come to their appointment, so Afia sends SMS reminders.

The tech team is two developers and a part-time data analyst. To keep up with requests, they now use an AI coding agent for most new features. The code works and the tests pass. Nobody has had time to read all of it carefully.

You have just joined the team.

*Afia is a fictional organisation created for this course.*

## The code

- Python 3, with tests in pytest.
- To start, run `pip install -r requirements.txt` once. Then run `python -m pytest -v` to run all tests, or `python -m pytest tests/test_booking.py -v` to run one file.
- Each module in `clinics/` has a test file in `tests/`. Add your own tests at the bottom of that file, where it says `YOUR TESTS`.

## Checks

The same checks run on GitHub for every pull request (see `.github/workflows/ci.yml`). You can run them on your computer too:

- `ruff check .` (lint)
- `python -m pytest -v` (tests)
- `bandit -r clinics -q` (common security mistakes)

Install the tools once with `pip install ruff bandit`.

## Written with AI

| Module | What it does |
| --- | --- |
| `clinics/slots.py` | Creates the list of 20-minute appointment times for each clinic and hides times that have already passed. |
| `clinics/booking.py` | Books and cancels appointments, and finds a patient's appointments by phone number. |
| `clinics/reminders.py` | Sends an SMS reminder the day before each appointment. |
| `clinics/donor_report.py` | Builds the monthly report for Afia's main donor. |

## What is happening at Afia now

- **Missed appointments.** The clinic managers disagree. Some want to book more patients than there are slots, because many will not come. Others say this makes waiting times worse for the patients who do come.
- **The new Duhok line.** The Duhok clinic manager wants to open WhatsApp booking to everyone next week. The team knows about some problems in the booking code that are not fixed yet.
- **The donor.** The donor now asks for more detail in the monthly report, and wants to use AI to predict which patients will miss their appointments.

You will work in this code in Weeks 5 to 7. Week 6 material is in `week6/` and Week 7 material in `week7/`.
