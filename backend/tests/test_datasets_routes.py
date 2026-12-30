from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.api.routes.datasets import router


def test_static_joins_route_precedes_dataset_id_route():
    test_app = FastAPI()
    test_app.include_router(router, prefix="/api")
    client = TestClient(test_app)
    r = client.get("/api/datasets/joins/suggestions")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
    assert client.get("/api/datasets/missing-id").status_code == 404
