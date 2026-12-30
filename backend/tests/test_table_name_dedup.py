from app.services.dataset_service import DatasetService


def test_duplicate_filenames_get_unique_table_names():
    svc = DatasetService()
    id1, _ = svc.load_dataset("sales.csv", b"a,b\n1,2")
    id2, _ = svc.load_dataset("sales.csv", b"a,b\n3,4")
    t1 = svc.get_metadata(id1)["table_name"]
    t2 = svc.get_metadata(id2)["table_name"]
    assert t1 == "sales"
    assert t2 == "sales_2"
    assert svc.duckdb_conn.execute(f"SELECT COUNT(*) FROM {t1}").fetchone()[0] == 1
    assert svc.duckdb_conn.execute(f"SELECT COUNT(*) FROM {t2}").fetchone()[0] == 1
