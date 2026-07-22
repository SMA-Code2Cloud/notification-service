from typing import Iterable, List

from app.models import OrderStatus, OrderStatusRequest


QUIET_STATUSES = {OrderStatus.accepted, OrderStatus.preparing}


def channels_for(request: OrderStatusRequest) -> List[str]:
    selected: List[str] = []
    prefs = request.preferences
    if prefs.email:
        selected.append("email")
    if prefs.sms and request.status not in QUIET_STATUSES:
        selected.append("sms")
    if prefs.push:
        selected.append("push")
    if prefs.webhook:
        selected.append("webhook")
    return selected


def unique_channels(channels: Iterable[str]) -> List[str]:
    seen = set()
    ordered: List[str] = []
    for channel in channels:
        if channel not in seen:
            ordered.append(channel)
            seen.add(channel)
    return ordered
