from app.agents.memory import ConversationMemory


def test_conversation_memory_evicts_lru():
    mem = ConversationMemory(max_sessions=2)
    mem.set("s1", {"q": 1})
    mem.set("s2", {"q": 2})
    mem.get("s1")  # touch s1 so s2 is LRU
    mem.set("s3", {"q": 3})
    assert len(mem) == 2
    assert mem.get("s2") is None
    assert mem.get("s1") == {"q": 1}
