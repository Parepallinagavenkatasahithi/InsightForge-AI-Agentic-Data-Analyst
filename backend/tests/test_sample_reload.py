from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.api.routes.sample_reload import router


def test_reload_samples_is_idempotent():
    test_app = FastAPI()
    test_app.include_router(router, prefix="/api")
    client = TestClient(test_app)
    r1 = client.post("/api/datasets/reload-samples")
    assert r1.status_code == 200
    assert "loaded" in r1.json()
    r2 = client.post("/api/datasets/reload-samples")
    assert r2.status_code == 200
    assert r2.json()["loaded"] == []
