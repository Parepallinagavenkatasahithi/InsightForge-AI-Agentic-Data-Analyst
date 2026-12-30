import pandas as pd
from typing import Dict, Any


def duplicate_summary(df: pd.DataFrame, subset: list[str] | None = None) -> Dict[str, Any]:
    """Summarize exact or key-subset duplicate rows."""
    if df.empty:
        return {"total_rows": 0, "duplicate_rows": 0, "duplicate_percentage": 0.0}
    dup_mask = df.duplicated(subset=subset, keep="first")
    dup_count = int(dup_mask.sum())
    return {
        "total_rows": len(df),
        "duplicate_rows": dup_count,
        "duplicate_percentage": round((dup_count / len(df)) * 100, 2),
    }
