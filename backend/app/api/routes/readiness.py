from fastapi import APIRouter
from app.services.dataset_service import dataset_service

router = APIRouter()


@router.get("/ready")
def readiness_check():
    try:
        dataset_service.duckdb_conn.execute("SELECT 1").fetchone()
        return {"status": "ready", "datasets_loaded": len(dataset_service.list_datasets())}
    except Exception:
        return {"status": "degraded", "datasets_loaded": len(dataset_service.list_datasets())}
