from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.api.routes.readiness import router


def test_readiness_endpoint_checks_duckdb():
    app = FastAPI()
    app.include_router(router, prefix="/api")
    client = TestClient(app)
    r = client.get("/api/ready")
    assert r.status_code == 200
    assert r.json()["status"] == "ready"
