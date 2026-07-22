from datetime import datetime, timezone
from enum import Enum
from typing import Dict, List, Optional

from pydantic import BaseModel, EmailStr, Field, HttpUrl, field_validator


class OrderStatus(str, Enum):
    accepted = "accepted"
    preparing = "preparing"
    ready_for_pickup = "ready_for_pickup"
    en_route = "en_route"
    delivered = "delivered"
    delayed = "delayed"
    canceled = "canceled"


class CustomerContact(BaseModel):
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(default=None, min_length=7, max_length=32)
    push_token: Optional[str] = Field(default=None, min_length=3, max_length=256)


class NotificationPreferences(BaseModel):
    email: bool = True
    sms: bool = True
    push: bool = True
    webhook: bool = True


class OrderStatusRequest(BaseModel):
    order_id: str = Field(min_length=3, max_length=64)
    customer_id: str = Field(min_length=3, max_length=64)
    status: OrderStatus
    customer: CustomerContact
    preferences: NotificationPreferences = Field(default_factory=NotificationPreferences)
    merchant_webhook: Optional[HttpUrl] = None
    metadata: Dict[str, str] = Field(default_factory=dict)

    @field_validator("metadata")
    @classmethod
    def metadata_size(cls, value: Dict[str, str]) -> Dict[str, str]:
        if len(value) > 20:
            raise ValueError("metadata is limited to 20 keys")
        return value


class DispatchRecord(BaseModel):
    dispatch_id: str
    order_id: str
    customer_id: str
    channel: str
    destination: str
    status: str
    detail: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class DispatchResponse(BaseModel):
    order_id: str
    status: OrderStatus
    dispatches: List[DispatchRecord]


class PreviewRequest(BaseModel):
    template: str
    order_id: str = Field(min_length=3, max_length=64)
    status: OrderStatus
    metadata: Dict[str, str] = Field(default_factory=dict)


class PreviewResponse(BaseModel):
    body: str
