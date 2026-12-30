from fastapi.testclient import TestClient
from app.main import app


def test_forecast_endpoint_with_monthly_series():
    with TestClient(app) as client:
        rows = ["order_date,revenue"]
        for m in range(1, 7):
            rows.append(f"2025-0{m}-01,{100 * m}")
        ds_id = client.post(
            "/api/datasets/upload",
            files={"file": ("fc_ep.csv", "\n".join(rows).encode(), "text/csv")},
        ).json()["dataset_id"]

        r = client.post("/api/forecast", json={"dataset_id": ds_id, "target_column": "revenue", "date_column": "order_date", "periods": 3})
        assert r.status_code == 200
        assert len(r.json()["forecast"]) == 3
