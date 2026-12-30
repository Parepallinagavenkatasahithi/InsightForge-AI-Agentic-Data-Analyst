from collections import OrderedDict
from typing import Dict, Any, Optional


class ConversationMemory:
    """Bounded LRU conversation state store for multi-turn analytical follow-ups."""

    def __init__(self, max_sessions: int = 100):
        self.max_sessions = max_sessions
        self._store: OrderedDict[str, Dict[str, Any]] = OrderedDict()

    def set(self, session_id: str, payload: Dict[str, Any]) -> None:
        if session_id in self._store:
            self._store.move_to_end(session_id)
        self._store[session_id] = payload
        while len(self._store) > self.max_sessions:
            self._store.popitem(last=False)

    def get(self, session_id: str) -> Optional[Dict[str, Any]]:
        if session_id not in self._store:
            return None
        self._store.move_to_end(session_id)
        return self._store[session_id]

    def clear(self, session_id: str) -> None:
        self._store.pop(session_id, None)

    def __len__(self) -> int:
        return len(self._store)
