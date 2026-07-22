from abc import ABC, abstractmethod

from app.models import DispatchRecord, OrderStatusRequest


class Channel(ABC):
    name: str

    @abstractmethod
    async def send(self, request: OrderStatusRequest) -> DispatchRecord:
        raise NotImplementedError
