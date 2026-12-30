from app.services.dataset_service import dataset_service
from app.tools.sql_explain import explain_sql


def test_explain_sql_returns_plan():
    dataset_service.load_dataset("exp_tbl.csv", b"a,b\n1,2\n3,4")
    res = explain_sql("SELECT SUM(b) FROM exp_tbl")
    assert res["plan"]
