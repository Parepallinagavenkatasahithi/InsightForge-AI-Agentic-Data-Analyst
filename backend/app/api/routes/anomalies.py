from fastapi import APIRouter, HTTPException
from app.schemas.analysis import AnomalyRequest, AnomalyResponse
from app.services.dataset_service import dataset_service
from app.tools.anomaly_tool import AnomalyTool

router = APIRouter()

@router.post("/anomalies", response_model=AnomalyResponse)
def detect_anomalies(req: AnomalyRequest):
    df = dataset_service.get_dataset(req.dataset_id)
    if df is None:
        raise HTTPException(status_code=404, detail="Dataset not found")
    try:
        return AnomalyTool.detect_anomalies(
            df=df,
            dataset_id=req.dataset_id,
            column_name=req.column_name,
            method=req.method
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Anomaly detection failed: {str(e)}")
