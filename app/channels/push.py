from uuid import uuid4

from app.models import DispatchRecord, OrderStatusRequest


class PushChannel:
    name = "push"

    async def send(self, request: OrderStatusRequest) -> DispatchRecord:
        destination = request.customer.push_token or ""
        return DispatchRecord(
            dispatch_id=f"psh_{uuid4().hex[:12]}",
            order_id=request.order_id,
            customer_id=request.customer_id,
            channel=self.name,
            destination=destination,
            status="queued" if destination else "skipped",
            detail=f"device notification created for {request.status.value}" if destination else "missing device token",
        )
