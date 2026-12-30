from fastapi.testclient import TestClient
from app.main import app


def test_api_health_and_datasets_listing():
    with TestClient(app) as client:
        h = client.get("/api/health")
        assert h.status_code == 200
        assert h.json()["status"] == "healthy"
        ds = client.get("/api/datasets")
        assert ds.status_code == 200
        assert isinstance(ds.json(), list)
        assert len(ds.json()) >= 1
