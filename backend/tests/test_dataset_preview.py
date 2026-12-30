from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.api.routes.dataset_preview import router as preview_router
from app.services.dataset_service import dataset_service


def test_dataset_preview_pagination():
    test_app = FastAPI()
    test_app.include_router(preview_router, prefix="/api")
    ds_id, _ = dataset_service.load_dataset("prev.csv", b"a,b\n1,10\n2,20\n3,30\n4,40")
    client = TestClient(test_app)
    resp = client.get(f"/api/datasets/{ds_id}/preview?limit=2&offset=1")
    assert resp.status_code == 200
    body = resp.json()
    assert body["total_rows"] == 4
    assert len(body["rows"]) == 2
    assert body["rows"][0]["a"] == 2
    assert client.get("/api/datasets/nonexistent/preview").status_code == 404
