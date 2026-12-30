from fastapi.testclient import TestClient
from app.main import app


def test_delete_dataset_removes_from_store_and_404s_missing():
    with TestClient(app) as client:
        up = client.post(
            "/api/datasets/upload",
            files={"file": ("temp_del.csv", b"id,val\n1,10\n2,20", "text/csv")},
        )
        assert up.status_code == 200
        ds_id = up.json()["dataset_id"]

        d = client.delete(f"/api/datasets/{ds_id}")
        assert d.status_code == 200
        assert d.json() == {"deleted": True, "dataset_id": ds_id}

        assert client.get(f"/api/datasets/{ds_id}").status_code == 404
        assert client.delete(f"/api/datasets/{ds_id}").status_code == 404
