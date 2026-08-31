import asyncio
import logging
from typing import Dict, List

from app.channels import EmailChannel, PushChannel, SmsChannel, WebhookChannel
from app.channels.base import Channel
from app.config import Settings
from app.models import DispatchRecord, OrderStatusRequest
from app.services.preferences import channels_for, unique_channels

logger = logging.getLogger("caldova.notifications.dispatcher")


class NotificationDispatcher:
    def __init__(self, settings: Settings) -> None:
        self._channels: Dict[str, Channel] = {
            "email": EmailChannel(settings),
            "sms": SmsChannel(),
            "push": PushChannel(),
            "webhook": WebhookChannel(settings),
        }

    async def dispatch(self, request: OrderStatusRequest) -> List[DispatchRecord]:
        names = unique_channels(channels_for(request))
        tasks = [self._channels[name].send(request) for name in names if name in self._channels]
        records = await asyncio.gather(*tasks)
        logger.info("dispatched order=%s customer=%s channels=%s", request.order_id, request.customer_id, ",".join(names))
        return list(records)
