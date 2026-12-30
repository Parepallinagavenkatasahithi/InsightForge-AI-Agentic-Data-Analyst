from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.middleware.exception_handlers import register_exception_handlers


def test_exception_handlers_sanitize_500():
    app = FastAPI()
    register_exception_handlers(app)

    @app.get("/boom")
    def boom():
        raise RuntimeError("secret stack trace")

    client = TestClient(app, raise_server_exceptions=False)
    r = client.get("/boom")
    assert r.status_code == 500
    assert "secret stack trace" not in r.text
