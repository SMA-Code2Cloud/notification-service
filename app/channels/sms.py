from uuid import uuid4

from app.models import DispatchRecord, OrderStatusRequest


class SmsChannel:
    name = "sms"

    async def send(self, request: OrderStatusRequest) -> DispatchRecord:
        destination = request.customer.phone or ""
        return DispatchRecord(
            dispatch_id=f"sms_{uuid4().hex[:12]}",
            order_id=request.order_id,
            customer_id=request.customer_id,
            channel=self.name,
            destination=destination,
            status="queued" if destination else "skipped",
            detail=f"order {request.status.value} message prepared" if destination else "missing phone number",
        )
