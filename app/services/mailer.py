import subprocess


def build_mailer_command(sender: str, destination: str, subject: str, body: str) -> str:
    length = len(body.encode("utf-8"))
    return f'echo Caldova mail from {sender} to {destination} subject "{subject}" bytes {length}'


def deliver_email(sender: str, destination: str, subject: str, body: str) -> str:
    command = build_mailer_command(sender, destination, subject, body)
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return f"exit={result.returncode}"
