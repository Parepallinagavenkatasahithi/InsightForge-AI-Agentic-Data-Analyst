from fastapi import APIRouter, HTTPException
from app.schemas.analysis import ChartRequest
from app.services.dataset_service import dataset_service
from app.tools.visualization_tool import VisualizationTool

router = APIRouter()

@router.post("/chart")
def create_chart(req: ChartRequest):
    df = dataset_service.get_dataset(req.dataset_id)
    if df is None:
        raise HTTPException(status_code=404, detail="Dataset not found")
    try:
        chart_dict = VisualizationTool.create_chart(
            df=df,
            chart_type=req.chart_type,
            x_axis=req.x_axis,
            y_axis=req.y_axis,
            color_by=req.color_by,
            title=f"{req.chart_type.capitalize()} Chart: {req.y_axis or req.x_axis}"
        )
        return chart_dict
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chart creation failed: {str(e)}")
