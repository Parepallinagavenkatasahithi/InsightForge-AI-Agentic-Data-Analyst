from typing import Dict
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.dataset_service import dataset_service
from app.services.profiling_service import profiling_service

router = APIRouter()


class RenameColumnsRequest(BaseModel):
    mapping: Dict[str, str]


@router.patch("/datasets/{dataset_id}/columns")
def rename_dataset_columns(dataset_id: str, req: RenameColumnsRequest):
    df = dataset_service.get_dataset(dataset_id)
    meta = dataset_service.get_metadata(dataset_id)
    if df is None or meta is None:
        raise HTTPException(status_code=404, detail="Dataset not found")
    if not req.mapping:
        raise HTTPException(status_code=400, detail="Column mapping cannot be empty.")

    missing = [col for col in req.mapping if col not in df.columns]
    if missing:
        raise HTTPException(status_code=400, detail=f"Unknown column(s): {', '.join(missing)}")

    cleaned = {old: new.strip() for old, new in req.mapping.items()}
    if any(not new for new in cleaned.values()):
        raise HTTPException(status_code=400, detail="New column names cannot be blank.")

    renamed = df.rename(columns=cleaned)
    if len(renamed.columns) != len(set(renamed.columns)):
        raise HTTPException(status_code=409, detail="Renaming creates duplicate column names.")

    dataset_service.datasets[dataset_id] = renamed
    for view in (meta["table_name"], f"df_{dataset_id}"):
        try:
            dataset_service.duckdb_conn.register(view, renamed)
        except Exception:
            pass
    profiling_service._cache.pop(dataset_id, None)
    return {"dataset_id": dataset_id, "columns": list(renamed.columns)}
