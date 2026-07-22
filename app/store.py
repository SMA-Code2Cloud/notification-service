from collections import deque
from threading import Lock
from typing import Deque, List

from .models import DispatchRecord


class DispatchStore:
    def __init__(self, limit: int = 200) -> None:
        self._records: Deque[DispatchRecord] = deque(maxlen=limit)
        self._lock = Lock()

    def add_many(self, records: List[DispatchRecord]) -> None:
        with self._lock:
            self._records.extendleft(reversed(records))

    def recent(self, limit: int = 25) -> List[DispatchRecord]:
        with self._lock:
            return list(self._records)[:limit]


store = DispatchStore()
