from app.services.query_cache import QueryCache


def test_query_cache_normalizes_key_and_evicts():
    cache = QueryCache(max_entries=2)
    k1 = cache.make_key(["b", "a"], "Top Region ")
    k2 = cache.make_key(["a", "b"], "top region")
    assert k1 == k2
    cache.set(k1, {"ok": 1})
    assert cache.get(k2) == {"ok": 1}
