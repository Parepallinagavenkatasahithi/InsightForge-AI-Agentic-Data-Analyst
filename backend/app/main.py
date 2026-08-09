import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api.routes import health, datasets, analyze, anomalies, chart, forecast, report
from app.services.dataset_service import dataset_service

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="InsightForge AI — Production-Grade Agentic Data Analyst Engine"
)

@app.get("/")
def root():
    return {
        "message": f"Welcome to {settings.APP_NAME} Backend API",
        "docs": "/docs",
        "health": f"{settings.API_PREFIX}/health"
    }

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(health.router, prefix=settings.API_PREFIX, tags=["Health"])
app.include_router(datasets.router, prefix=settings.API_PREFIX, tags=["Datasets"])
app.include_router(analyze.router, prefix=settings.API_PREFIX, tags=["Analysis"])
app.include_router(anomalies.router, prefix=settings.API_PREFIX, tags=["Anomalies"])
app.include_router(chart.router, prefix=settings.API_PREFIX, tags=["Visualization"])
app.include_router(forecast.router, prefix=settings.API_PREFIX, tags=["Forecasting"])
app.include_router(report.router, prefix=settings.API_PREFIX, tags=["Reports"])

@app.on_event("startup")
async def startup_event():
    # Pre-load sample datasets if available
    sample_dir = os.path.join(os.path.dirname(__file__), "..", "..", "data")
    if os.path.exists(sample_dir):
        for fname in ["sales.csv", "customers.csv", "products.csv"]:
            fpath = os.path.join(sample_dir, fname)
            if os.path.exists(fpath):
                with open(fpath, "rb") as f:
                    content = f.read()
                    try:
                        dataset_service.load_dataset(fname, content)
                        print(f"Pre-loaded sample dataset: {fname}")
                    except Exception as e:
                        print(f"Failed to pre-load {fname}: {e}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
