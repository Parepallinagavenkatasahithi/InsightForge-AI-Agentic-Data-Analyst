from fastapi.testclient import TestClient
from app.main import app


def test_anomalies_and_chart_endpoints():
    with TestClient(app) as client:
        csv_bytes = b"region,revenue\nA,10\nB,11\nC,10\nD,12\nE,9\nF,10000"
        ds_id = client.post("/api/datasets/upload", files={"file": ("anom_ep.csv", csv_bytes, "text/csv")}).json()["dataset_id"]

        anom = client.post("/api/anomalies", json={"dataset_id": ds_id, "method": "iqr"})
        assert anom.status_code == 200
        assert anom.json()["total_anomalies"] >= 1

        chart = client.post("/api/chart", json={"dataset_id": ds_id, "chart_type": "bar", "x_axis": "region", "y_axis": "revenue"})
        assert chart.status_code == 200
        assert "data" in chart.json()
