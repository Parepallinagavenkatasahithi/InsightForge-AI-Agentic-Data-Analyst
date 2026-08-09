from fastapi import APIRouter, HTTPException
from app.schemas.analysis import ForecastRequest, ForecastResponse
from app.services.dataset_service import dataset_service
from app.tools.forecasting_tool import ForecastingTool

router = APIRouter()

@router.post("/forecast", response_model=ForecastResponse)
def generate_forecast(req: ForecastRequest):
    df = dataset_service.get_dataset(req.dataset_id)
    if df is None:
        raise HTTPException(status_code=404, detail="Dataset not found")
    try:
        res = ForecastingTool.forecast(
            df=df,
            target_column=req.target_column,
            date_column=req.date_column,
            periods=req.periods
        )
        return ForecastResponse(**res)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Forecasting error: {str(e)}")
