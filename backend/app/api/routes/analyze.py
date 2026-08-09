from fastapi import APIRouter, HTTPException
from app.schemas.analysis import AnalysisRequest, AnalysisResponse
from app.agents.analyst_agent import AnalystAgent

router = APIRouter()

@router.post("/analyze", response_model=AnalysisResponse)
def analyze_data(req: AnalysisRequest):
    try:
        response = AnalystAgent.run_agentic_workflow(
            query=req.query,
            dataset_ids=req.dataset_ids,
            conversation_id=req.conversation_id or "default"
        )
        return response
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")
