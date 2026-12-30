from collections import deque
from typing import Dict, Any, List


class AnalysisHistory:
    """In-memory ring buffer tracking recent analytical queries and timings."""

    def __init__(self, max_items: int = 50):
        self._items: deque[Dict[str, Any]] = deque(maxlen=max_items)

    def record(self, query: str, tool_used: str, execution_time_ms: float, dataset_ids: List[str]) -> None:
        self._items.appendleft({
            "query": query,
            "tool_used": tool_used,
            "execution_time_ms": execution_time_ms,
            "dataset_ids": list(dataset_ids),
        })

    def list_recent(self, limit: int = 20) -> List[Dict[str, Any]]:
        return list(self._items)[:limit]
