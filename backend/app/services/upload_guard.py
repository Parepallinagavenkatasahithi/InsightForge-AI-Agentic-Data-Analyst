import os
from typing import Tuple
from app.config import settings


def sanitize_upload_filename(filename: str) -> str:
    """Strip directory traversal components and normalize empty filenames."""
    base = os.path.basename((filename or "").replace("\\", "/")).strip()
    return base or "uploaded.csv"


def validate_upload_bytes(filename: str, content: bytes, max_mb: int | None = None) -> Tuple[bool, str]:
    """Validate extension, non-empty size, max size limit, and absence of binary null bytes."""
    clean = sanitize_upload_filename(filename)
    ext = clean.rsplit(".", 1)[-1].lower() if "." in clean else ""
    if ext != "csv":
        return False, "Invalid file format. Only CSV files are supported."
    if not content:
        return False, "File is empty."
    limit_mb = max_mb if max_mb is not None else settings.MAX_FILE_SIZE_MB
    if len(content) > limit_mb * 1024 * 1024:
        return False, f"File size exceeds limit of {limit_mb} MB."
    if b"\x00" in content[:4096]:
        return False, "Binary content detected. Please upload a valid text CSV file."
    return True, "Valid file"
