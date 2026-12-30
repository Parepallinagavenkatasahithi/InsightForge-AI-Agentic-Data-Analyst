import pandas as pd
from typing import Dict, Any


def compute_weighted_quality_score(df: pd.DataFrame) -> Dict[str, Any]:
    """Compute a 0-100 quality score broken into completeness, uniqueness, and consistency."""
    if df.empty:
        return {"score": 0, "completeness": 0.0, "uniqueness": 0.0, "consistency": 0.0}
    total_cells = df.shape[0] * df.shape[1]
    non_null = int(df.notna().sum().sum())
    completeness = non_null / max(1, total_cells)

    dup_ratio = float(df.duplicated().sum()) / len(df)
    uniqueness = max(0.0, 1.0 - dup_ratio)

    constant_cols = sum(1 for c in df.columns if df[c].nunique(dropna=True) <= 1)
    consistency = max(0.0, 1.0 - (constant_cols / max(1, len(df.columns))) * 0.5)

    score = round((completeness * 0.5 + uniqueness * 0.3 + consistency * 0.2) * 100)
    return {
        "score": max(0, min(100, int(score))),
        "completeness": round(completeness * 100, 2),
        "uniqueness": round(uniqueness * 100, 2),
        "consistency": round(consistency * 100, 2),
    }
