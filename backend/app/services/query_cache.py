import hashlib
from collections import OrderedDict
from typing import Any, Optional


class QueryCache:
    """Deterministic LRU cache for computed analysis responses."""

    def __init__(self, max_entries: int = 64):
        self.max_entries = max_entries
        self._data: OrderedDict[str, Any] = OrderedDict()

    @staticmethod
    def make_key(dataset_ids: list[str], query: str) -> str:
        raw = "|".join(sorted(dataset_ids)) + "::" + query.strip().lower()
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]

    def get(self, key: str) -> Optional[Any]:
        if key not in self._data:
            return None
        self._data.move_to_end(key)
        return self._data[key]

    def set(self, key: str, value: Any) -> None:
        if key in self._data:
            self._data.move_to_end(key)
        self._data[key] = value
        while len(self._data) > self.max_entries:
            self._data.popitem(last=False)
