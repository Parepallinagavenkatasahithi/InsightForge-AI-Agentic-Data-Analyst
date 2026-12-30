from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.api.routes.dataset_join import router
from app.services.dataset_service import dataset_service


def test_join_and_register_datasets():
    test_app = FastAPI()
    test_app.include_router(router, prefix="/api")
    l_id, _ = dataset_service.load_dataset("orders_j.csv", b"cid,rev\n1,100\n2,200")
    r_id, _ = dataset_service.load_dataset("cust_j.csv", b"cid,name\n1,Alice\n3,Charlie")
    client = TestClient(test_app)

    r_inner = client.post(
        "/api/datasets/join",
        json={"left_dataset_id": l_id, "right_dataset_id": r_id, "join_key": "cid", "how": "inner"},
    )
    assert r_inner.status_code == 200
    assert r_inner.json()["rows"] == 1

    r_left = client.post(
        "/api/datasets/join",
        json={"left_dataset_id": l_id, "right_dataset_id": r_id, "join_key": "cid", "how": "left"},
    )
    assert r_left.status_code == 200
    assert r_left.json()["rows"] == 2
