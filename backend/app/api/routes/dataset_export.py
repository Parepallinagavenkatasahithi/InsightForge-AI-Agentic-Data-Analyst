import io
import json
import re
from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import Response
from app.services.dataset_service import dataset_service

router = APIRouter()


def _safe_download_name(filename: str, ext: str) -> str:
    stem = re.sub(r"[^a-zA-Z0-9_-]", "_", filename.rsplit(".", 1)[0]) or "dataset"
    return f"{stem}.{ext}"


@router.get("/datasets/{dataset_id}/export")
def export_dataset(
    dataset_id: str,
    format: str = Query(default="csv", pattern="^(csv|json)$"),
):
    df = dataset_service.get_dataset(dataset_id)
    meta = dataset_service.get_metadata(dataset_id)
    if df is None or meta is None:
        raise HTTPException(status_code=404, detail="Dataset not found")

    if format == "csv":
        buf = io.StringIO()
        df.to_csv(buf, index=False)
        dl_name = _safe_download_name(meta["filename"], "csv")
        return Response(
            content=buf.getvalue(),
            media_type="text/csv; charset=utf-8",
            headers={"Content-Disposition": f'attachment; filename="{dl_name}"'},
        )

    payload = json.dumps(df.to_dict(orient="records"), default=str, indent=2)
    dl_name = _safe_download_name(meta["filename"], "json")
    return Response(
        content=payload,
        media_type="application/json",
        headers={"Content-Disposition": f'attachment; filename="{dl_name}"'},
    )
