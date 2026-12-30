import os
from fastapi import APIRouter
from app.services.dataset_service import dataset_service

router = APIRouter()
SAMPLE_FILES = ("sales.csv", "customers.csv", "products.csv")


@router.post("/datasets/reload-samples")
def reload_sample_datasets():
    sample_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "data"))
    existing_names = {m["filename"] for m in dataset_service.list_datasets()}
    loaded = []
    skipped = []
    for fname in SAMPLE_FILES:
        if fname in existing_names:
            skipped.append(fname)
            continue
        fpath = os.path.join(sample_dir, fname)
        if os.path.exists(fpath):
            with open(fpath, "rb") as f:
                ds_id, _ = dataset_service.load_dataset(fname, f.read())
            loaded.append({"filename": fname, "dataset_id": ds_id})
    return {"loaded": loaded, "skipped": skipped}
