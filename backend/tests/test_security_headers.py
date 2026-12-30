from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.middleware.security_headers import SecurityAndRequestIDMiddleware


def test_security_headers_and_request_id():
    app = FastAPI()
    app.add_middleware(SecurityAndRequestIDMiddleware)

    @app.get("/ping")
    def ping():
        return {"ok": True}

    client = TestClient(app)
    r = client.get("/ping", headers={"X-Request-ID": "abc-123"})
    assert r.headers["X-Request-ID"] == "abc-123"
    assert r.headers["X-Content-Type-Options"] == "nosniff"
    assert r.headers["X-Frame-Options"] == "DENY"
    assert "X-Process-Time-Ms" in r.headers
