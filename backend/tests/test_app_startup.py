from fastapi.testclient import TestClient
from app.main import app, _parse_cors_origins


def test_parse_cors_origins_env(monkeypatch):
    monkeypatch.setenv("CORS_ORIGINS", "https://app.example.com, https://admin.example.com")
    assert _parse_cors_origins() == ["https://app.example.com", "https://admin.example.com"]


def test_root_and_health_endpoints():
    with TestClient(app) as client:
        r = client.get("/")
        assert r.status_code == 200
        assert r.json()["health"] == "/api/health"
        h = client.get("/api/health")
        assert h.status_code == 200
        assert h.json()["status"] == "healthy"
