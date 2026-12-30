import time
from collections import defaultdict, deque
from typing import Tuple


class SlidingWindowRateLimiter:
    """In-memory per-key sliding-window rate limiter."""

    def __init__(self, max_requests: int = 60, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._hits: dict[str, deque[float]] = defaultdict(deque)

    def allow(self, key: str, now: float | None = None) -> Tuple[bool, int]:
        ts = now if now is not None else time.monotonic()
        q = self._hits[key]
        cutoff = ts - self.window_seconds
        while q and q[0] <= cutoff:
            q.popleft()
        if len(q) >= self.max_requests:
            retry_after = max(1, int(self.window_seconds - (ts - q[0])))
            return False, retry_after
        q.append(ts)
        return True, 0
