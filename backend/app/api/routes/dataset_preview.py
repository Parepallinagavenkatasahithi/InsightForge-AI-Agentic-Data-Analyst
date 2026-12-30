import math
import pandas as pd
from fastapi import APIRouter, HTTPException, Query
from app.services.dataset_service import dataset_service

router = APIRouter()


def _sanitize_value(v):
    if pd.isna(v):
        return None
    if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
        return None
    if isinstance(v, pd.Timestamp):
        return v.isoformat()
    return v


@router.get("/datasets/{dataset_id}/preview")
def preview_dataset(
    dataset_id: str,
    limit: int = Query(default=25, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
):
    df = dataset_service.get_dataset(dataset_id)
    meta = dataset_service.get_metadata(dataset_id)
    if df is None or meta is None:
        raise HTTPException(status_code=404, detail="Dataset not found")
    page = df.iloc[offset : offset + limit]
    rows = [{k: _sanitize_value(v) for k, v in rec.items()} for rec in page.to_dict(orient="records")]
    return {
        "dataset_id": dataset_id,
        "filename": meta["filename"],
        "columns": list(df.columns),
        "total_rows": len(df),
        "limit": limit,
        "offset": offset,
        "rows": rows,
    }
