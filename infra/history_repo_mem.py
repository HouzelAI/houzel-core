from typing import Dict, Any, List
from datetime import datetime
from ..domain.ports import HistoryRepository

class InMemoryHistoryRepository(HistoryRepository):
    def __init__(self, max_len: int = 50):
        self._items: List[Dict[str, Any]] = []
        self._max = max_len

    def save(self, payload: Dict[str, Any]) -> None:
        self._items.append({**payload, 'timestamp': datetime.now().isoformat()})
        if len(self._items) > self._max:
            self._items = self._items[-self._max:]
