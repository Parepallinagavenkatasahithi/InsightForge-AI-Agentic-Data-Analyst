from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.api.routes.sql import router
from app.services.dataset_service import dataset_service


def test_direct_sql_endpoint_executes_select_and_blocks_drop():
    test_app = FastAPI()
    test_app.include_router(router, prefix="/api")
    _, _ = dataset_service.load_dataset("sqlep.csv", b"r,v\nN,10\nS,20")
    client = TestClient(test_app)
    ok = client.post("/api/sql/execute", json={"sql_query": "SELECT SUM(v) AS total FROM sqlep"})
    assert ok.status_code == 200
    assert ok.json()["result_table"][0]["total"] == 30
    bad = client.post("/api/sql/execute", json={"sql_query": "DROP TABLE sqlep"})
    assert bad.status_code == 400
