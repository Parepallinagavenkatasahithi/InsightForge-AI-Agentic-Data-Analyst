import uuid
import pandas as pd
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.dataset_service import dataset_service
from app.services.profiling_service import profiling_service

router = APIRouter()


class JoinDatasetsRequest(BaseModel):
    left_dataset_id: str
    right_dataset_id: str
    join_key: str
    how: str = Field(default="inner", pattern="^(inner|left|right|outer)$")
    output_name: str | None = None


@router.post("/datasets/join")
def join_and_register_datasets(req: JoinDatasetsRequest):
    left = dataset_service.get_dataset(req.left_dataset_id)
    right = dataset_service.get_dataset(req.right_dataset_id)
    if left is None or right is None:
        raise HTTPException(status_code=404, detail="One or both datasets not found.")
    if req.join_key not in left.columns or req.join_key not in right.columns:
        raise HTTPException(status_code=400, detail=f"Join key '{req.join_key}' missing from one or both datasets.")

    merged = pd.merge(left, right, on=req.join_key, how=req.how, suffixes=("_left", "_right"))
    new_id = str(uuid.uuid4())[:8]
    filename = req.output_name or f"joined_{req.left_dataset_id}_{req.right_dataset_id}.csv"
    table_name = f"joined_{new_id}"

    dataset_service.datasets[new_id] = merged
    dataset_service.metadata[new_id] = {
        "dataset_id": new_id,
        "filename": filename,
        "table_name": table_name,
        "rows": len(merged),
        "columns": len(merged.columns),
        "memory_kb": round(merged.memory_usage(deep=True).sum() / 1024, 2),
    }
    try:
        dataset_service.duckdb_conn.register(table_name, merged)
        dataset_service.duckdb_conn.register(f"df_{new_id}", merged)
    except Exception:
        pass
    profile = profiling_service.profile_dataset(new_id, filename, merged)
    return {"dataset_id": new_id, "filename": filename, "rows": len(merged), "profile": profile}
