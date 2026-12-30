from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
from app.services.dataset_service import dataset_service
from app.services.profiling_service import profiling_service
from app.schemas.dataset import DatasetUploadResponse, DatasetProfile, JoinSuggestion

router = APIRouter()


@router.post("/datasets/upload", response_model=DatasetUploadResponse)
async def upload_dataset(file: UploadFile = File(...)):
    filename = file.filename or "uploaded.csv"
    content = await file.read()
    try:
        dataset_id, df = dataset_service.load_dataset(filename, content)
        profile = profiling_service.profile_dataset(dataset_id, filename, df)
        return DatasetUploadResponse(
            dataset_id=dataset_id,
            filename=filename,
            message="Dataset uploaded, validated, and profiled successfully.",
            profile=profile,
        )
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Server upload error: {str(e)}")


@router.get("/datasets")
def list_datasets():
    return dataset_service.list_datasets()


@router.get("/datasets/joins/suggestions", response_model=List[JoinSuggestion])
def get_join_suggestions():
    return dataset_service.infer_joins()


@router.get("/datasets/{dataset_id}")
def get_dataset_info(dataset_id: str):
    meta = dataset_service.get_metadata(dataset_id)
    if not meta:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return meta


@router.delete("/datasets/{dataset_id}")
def delete_dataset(dataset_id: str):
    deleted = dataset_service.delete_dataset(dataset_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Dataset not found")
    profiling_service._cache.pop(dataset_id, None)
    return {"deleted": True, "dataset_id": dataset_id}


@router.get("/datasets/{dataset_id}/profile", response_model=DatasetProfile)
def get_dataset_profile(dataset_id: str):
    df = dataset_service.get_dataset(dataset_id)
    meta = dataset_service.get_metadata(dataset_id)
    if df is None or meta is None:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return profiling_service.profile_dataset(dataset_id, meta["filename"], df)
