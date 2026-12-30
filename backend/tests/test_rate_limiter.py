from app.middleware.rate_limiter import SlidingWindowRateLimiter


def test_rate_limiter_enforces_and_resets():
    rl = SlidingWindowRateLimiter(max_requests=2, window_seconds=10)
    assert rl.allow("ip1", now=0.0) == (True, 0)
    assert rl.allow("ip1", now=1.0) == (True, 0)
    allowed, retry = rl.allow("ip1", now=2.0)
    assert not allowed and retry >= 1
    assert rl.allow("ip1", now=11.0) == (True, 0)
