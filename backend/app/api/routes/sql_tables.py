from fastapi import APIRouter
from app.services.dataset_service import dataset_service

router = APIRouter()


@router.get("/sql/tables")
def list_sql_tables():
    tables = []
    for meta in dataset_service.list_datasets():
        df = dataset_service.get_dataset(meta["dataset_id"])
        cols = [{"name": c, "dtype": str(df[c].dtype)} for c in df.columns] if df is not None else []
        tables.append({"dataset_id": meta["dataset_id"], "table_name": meta["table_name"], "rows": meta["rows"], "columns": cols})
    return {"tables": tables}
