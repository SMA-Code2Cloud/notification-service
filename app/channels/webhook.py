from uuid import uuid4

import httpx

from app.config import Settings
from app.models import DispatchRecord, OrderStatusRequest


class WebhookChannel:
    name = "webhook"

    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def send(self, request: OrderStatusRequest) -> DispatchRecord:
        if not request.merchant_webhook:
            return self._record(request, "", "skipped", "missing merchant endpoint")

        target = str(request.merchant_webhook)
        payload = {
            "order_id": request.order_id,
            "customer_id": request.customer_id,
            "status": request.status.value,
            "metadata": request.metadata,
        }
        try:
            async with httpx.AsyncClient(timeout=self._settings.request_timeout_seconds, follow_redirects=False) as client:
                response = await client.post(target, json=payload)
            return self._record(request, target, "sent", f"merchant response {response.status_code}")
        except httpx.HTTPError as exc:
            return self._record(request, target, "retrying", exc.__class__.__name__)

    def _record(self, request: OrderStatusRequest, destination: str, status: str, detail: str) -> DispatchRecord:
        return DispatchRecord(
            dispatch_id=f"whk_{uuid4().hex[:12]}",
            order_id=request.order_id,
            customer_id=request.customer_id,
            channel=self.name,
            destination=destination,
            status=status,
            detail=detail,
        )
