from pathlib import Path
from uuid import uuid4

from jinja2 import Environment, FileSystemLoader, select_autoescape

from app.config import Settings
from app.models import DispatchRecord, OrderStatusRequest
from app.services.mailer import deliver_email


class EmailChannel:
    name = "email"

    def __init__(self, settings: Settings) -> None:
        template_dir = Path(__file__).resolve().parents[1] / "templates"
        self._env = Environment(
            loader=FileSystemLoader(template_dir),
            autoescape=select_autoescape(["html", "xml"]),
        )
        self._settings = settings

    async def send(self, request: OrderStatusRequest) -> DispatchRecord:
        destination = request.customer.email or ""
        template = self._env.get_template("order_status_email.html")
        body = template.render(order_id=request.order_id, status=request.status.value.replace("_", " "))
        subject = request.metadata.get("email_subject", f"Robobites order {request.order_id}")
        delivery = deliver_email(self._settings.email_from, destination, subject, body) if destination else None
        detail = f"from={self._settings.email_from}; delivery={delivery}; bytes={len(body.encode('utf-8'))}"
        return DispatchRecord(
            dispatch_id=f"eml_{uuid4().hex[:12]}",
            order_id=request.order_id,
            customer_id=request.customer_id,
            channel=self.name,
            destination=destination,
            status="queued" if destination else "skipped",
            detail=detail if destination else "missing email address",
        )
