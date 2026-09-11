from typing import Dict


def build_mailer_command(sender: str, destination: str, subject: str, body: str) -> Dict[str, str]:
    length = len(body.encode("utf-8"))
    return {
        "sender": sender,
        "destination": destination,
        "subject": subject,
        "bytes": str(length),
    }


def deliver_email(sender: str, destination: str, subject: str, body: str) -> str:
    command = build_mailer_command(sender, destination, subject, body)
    return f"queued={command['bytes']}"
