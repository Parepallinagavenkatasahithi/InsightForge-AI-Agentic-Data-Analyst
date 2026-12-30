from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.api.routes.dataset_columns import router
from app.services.dataset_service import dataset_service


def test_rename_dataset_columns_and_conflict():
    test_app = FastAPI()
    test_app.include_router(router, prefix="/api")
    ds_id, _ = dataset_service.load_dataset("ren.csv", b"a,b\n1,2\n3,4")
    client = TestClient(test_app)

    r_ok = client.patch(f"/api/datasets/{ds_id}/columns", json={"mapping": {"a": "alpha"}})
    assert r_ok.status_code == 200
    assert r_ok.json()["columns"] == ["alpha", "b"]

    r_dup = client.patch(f"/api/datasets/{ds_id}/columns", json={"mapping": {"alpha": "b"}})
    assert r_dup.status_code == 409

    r_miss = client.patch(f"/api/datasets/{ds_id}/columns", json={"mapping": {"nope": "x"}})
    assert r_miss.status_code == 400
