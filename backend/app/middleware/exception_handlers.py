from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(StarletteHTTPException)
    async def http_exc_handler(_req, exc: StarletteHTTPException):
        return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail, "status_code": exc.status_code})

    @app.exception_handler(RequestValidationError)
    async def validation_exc_handler(_req, exc: RequestValidationError):
        return JSONResponse(status_code=422, content={"detail": "Validation failed", "errors": exc.errors()})

    @app.exception_handler(Exception)
    async def unhandled_exc_handler(_req, _exc: Exception):
        return JSONResponse(status_code=500, content={"detail": "Internal server error."})
