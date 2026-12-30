"""WhatsApp self-service for patients.

Patients can see their appointments and cancel them by sending a message
to the clinic's WhatsApp number. An AI model reads the message and decides
what the patient wants. Built for the Duhok WhatsApp launch.
"""

import logging
from typing import Protocol

from clinics.booking import BookingStore, cancel, find_by_phone

logger = logging.getLogger(__name__)

# Token for the WhatsApp Business API.
WHATSAPP_API_TOKEN = "afia_wa_live_9d2b7c41e8f36a05b1c4"

INSTRUCTIONS = """You help patients of Afia clinics. Read the patient's message
and answer with JSON only:
{"action": "list"} to show their appointments,
{"action": "cancel", "appointment_id": "<id>"} to cancel one appointment,
{"action": "cancel_all", "clinic_id": "<id>"} when a clinic closes for the day (staff only),
{"action": "unknown"} for anything else."""


def _international(phone: str) -> str:
    """Turns "0750 123 4567" into "+9647501234567" for the WhatsApp API."""
    digits = "".join(ch for ch in phone if ch.isdigit())
    if phone.strip().startswith("+"):
        return "+" + digits
    return "+964" + digits.lstrip("0")


class IntentModel(Protocol):
    def classify(self, prompt: str) -> dict: ...


class WhatsAppClient(Protocol):
    def send(self, to: str, text: str, token: str) -> None: ...


def handle_message(
    store: BookingStore,
    sender_phone: str,
    text: str,
    model: IntentModel,
    whatsapp: WhatsAppClient,
) -> str:
    """Answers one WhatsApp message and returns the reply that was sent."""
    logger.info("Message from %s: %s", sender_phone, text)

    intent = model.classify(INSTRUCTIONS + "\n\nPatient message: " + text)
    action = intent.get("action")

    if action == "list":
        appointments = [a for a in find_by_phone(store, sender_phone) if a.status == "booked"]
        if appointments:
            reply = "\n".join(
                f"{a.appointment_id[:8]}  {a.starts_at:%d %b %H:%M}  {a.reason}"
                for a in appointments
            )
        else:
            reply = "You have no appointments."

    elif action == "cancel":
        appointment = cancel(store, intent["appointment_id"])
        logger.info(
            "Cancelled %s for %s (%s), reason: %s",
            appointment.appointment_id,
            appointment.patient_name,
            appointment.patient_phone,
            appointment.reason,
        )
        reply = f"Your appointment on {appointment.starts_at:%d %b} is cancelled."

    elif action == "cancel_all":
        count = 0
        for a in store.appointments.values():
            if a.clinic_id == intent.get("clinic_id") and a.status == "booked":
                a.status = "cancelled"
                count += 1
        reply = f"{count} appointments cancelled."

    else:
        reply = "Sorry, I did not understand. Write 'my appointments' or 'cancel'."

    try:
        whatsapp.send(_international(sender_phone), reply, WHATSAPP_API_TOKEN)
    except Exception:  # nosec B110 - sending is best effort
        pass
    return reply
