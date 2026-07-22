from fastapi import APIRouter, Depends, Query

from .config import Settings, get_settings
from .models import DispatchRecord, DispatchResponse, OrderStatusRequest, PreviewRequest, PreviewResponse
from .services import NotificationDispatcher
from .services.preview import render_message_preview
from .store import store

router = APIRouter(prefix="/v1/notifications", tags=["notifications"])


def get_dispatcher(settings: Settings = Depends(get_settings)) -> NotificationDispatcher:
    return NotificationDispatcher(settings)


@router.post("/order-status", response_model=DispatchResponse)
async def order_status(
    request: OrderStatusRequest,
    dispatcher: NotificationDispatcher = Depends(get_dispatcher),
) -> DispatchResponse:
    records = await dispatcher.dispatch(request)
    store.add_many(records)
    return DispatchResponse(order_id=request.order_id, status=request.status, dispatches=records)


@router.get("/recent", response_model=list[DispatchRecord])
async def recent(limit: int = Query(default=25, ge=1, le=100)) -> list[DispatchRecord]:
    return store.recent(limit)


@router.post("/preview", response_model=PreviewResponse)
async def preview(request: PreviewRequest) -> PreviewResponse:
    body = render_message_preview(
        request.template,
        {"order_id": request.order_id, "status": request.status.value, "metadata": request.metadata},
    )
    return PreviewResponse(body=body)
