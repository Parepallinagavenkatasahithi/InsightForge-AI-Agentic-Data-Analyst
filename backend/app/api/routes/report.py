from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import Dict, Any
from app.services.dataset_service import dataset_service
from app.services.report_service import ReportService

router = APIRouter()

class ReportRequest(BaseModel):
    dataset_id: str
    query: str
    response_data: Dict[str, Any]

@router.post("/report", response_class=HTMLResponse)
def export_report(req: ReportRequest):
    meta = dataset_service.get_metadata(req.dataset_id)
    filename = meta["filename"] if meta else "dataset.csv"

    html_content = ReportService.generate_html_report(
        dataset_filename=filename,
        query=req.query,
        response_dict=req.response_data
    )
    return HTMLResponse(content=html_content)
