from fastapi.testclient import TestClient
from app.main import app


def test_full_upload_profile_analyze_report_flow():
    with TestClient(app) as client:
        csv_bytes = b"region,revenue\nNorth,100\nNorth,200\nSouth,500"
        up = client.post("/api/datasets/upload", files={"file": ("e2e_flow.csv", csv_bytes, "text/csv")})
        assert up.status_code == 200
        ds_id = up.json()["dataset_id"]

        prof = client.get(f"/api/datasets/{ds_id}/profile")
        assert prof.status_code == 200
        assert prof.json()["row_count"] == 3

        ans = client.post("/api/analyze", json={"query": "Which region had the highest revenue?", "dataset_ids": [ds_id]})
        assert ans.status_code == 200
        assert "South" in ans.json()["answer"] or "500" in ans.json()["answer"]

        rep = client.post("/api/report", json={"dataset_id": ds_id, "query": "Top region?", "response_data": ans.json()})
        assert rep.status_code == 200
        assert "text/html" in rep.headers["content-type"]
