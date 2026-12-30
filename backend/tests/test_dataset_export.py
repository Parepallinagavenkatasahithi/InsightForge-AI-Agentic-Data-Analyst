from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.api.routes.dataset_export import router as export_router
from app.services.dataset_service import dataset_service


def test_dataset_export_csv_and_json():
    test_app = FastAPI()
    test_app.include_router(export_router, prefix="/api")
    ds_id, _ = dataset_service.load_dataset("exp test.csv", b"region,rev\nNorth,100\nSouth,200")
    client = TestClient(test_app)

    r_csv = client.get(f"/api/datasets/{ds_id}/export?format=csv")
    assert r_csv.status_code == 200
    assert "text/csv" in r_csv.headers["content-type"]
    assert "North,100" in r_csv.text

    r_json = client.get(f"/api/datasets/{ds_id}/export?format=json")
    assert r_json.status_code == 200
    assert len(r_json.json()) == 2
    assert client.get(f"/api/datasets/{ds_id}/export?format=xml").status_code == 422
