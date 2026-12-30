from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.api.routes.sql_tables import router
from app.services.dataset_service import dataset_service


def test_list_sql_tables_returns_schema():
    test_app = FastAPI()
    test_app.include_router(router, prefix="/api")
    dataset_service.load_dataset("tbl_meta.csv", b"k,v\na,1")
    client = TestClient(test_app)
    r = client.get("/api/sql/tables")
    assert r.status_code == 200
    assert any(t["table_name"] == "tbl_meta" for t in r.json()["tables"])
