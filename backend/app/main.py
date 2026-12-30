import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api.routes import health, datasets, analyze, anomalies, chart, forecast, report
from app.services.dataset_service import dataset_service


def _parse_cors_origins() -> list[str]:
    raw = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173,http://localhost")
    origins = [o.strip() for o in raw.split(",") if o.strip()]
    return origins or ["http://localhost:5173"]


@asynccontextmanager
async def lifespan(_app: FastAPI):
    sample_dir = os.path.join(os.path.dirname(__file__), "..", "..", "data")
    if os.path.exists(sample_dir):
        for fname in ["sales.csv", "customers.csv", "products.csv"]:
            fpath = os.path.join(sample_dir, fname)
            if os.path.exists(fpath):
                with open(fpath, "rb") as f:
                    content = f.read()
                try:
                    dataset_service.load_dataset(fname, content)
                except Exception as e:
                    print(f"Failed to pre-load {fname}: {e}")
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="InsightForge AI — Production-Grade Agentic Data Analyst Engine",
    lifespan=lifespan,
)


@app.get("/")
def root():
    return {
        "message": f"Welcome to {settings.APP_NAME} Backend API",
        "docs": "/docs",
        "health": f"{settings.API_PREFIX}/health",
    }


cors_origins = _parse_cors_origins()
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials="*" not in cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix=settings.API_PREFIX, tags=["Health"])
app.include_router(datasets.router, prefix=settings.API_PREFIX, tags=["Datasets"])
app.include_router(analyze.router, prefix=settings.API_PREFIX, tags=["Analysis"])
app.include_router(anomalies.router, prefix=settings.API_PREFIX, tags=["Anomalies"])
app.include_router(chart.router, prefix=settings.API_PREFIX, tags=["Visualization"])
app.include_router(forecast.router, prefix=settings.API_PREFIX, tags=["Forecasting"])
app.include_router(report.router, prefix=settings.API_PREFIX, tags=["Reports"])

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
