from app.middleware.error_envelope import error_envelope


def test_error_envelope_structure():
    env = error_envelope("Not found", 404, code="DATASET_MISSING")
    assert env == {"error": {"code": "DATASET_MISSING", "message": "Not found", "status_code": 404}}
