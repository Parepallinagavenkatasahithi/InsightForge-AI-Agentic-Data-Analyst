import pandas as pd
from typing import Dict, Any, List


def missingness_matrix(df: pd.DataFrame) -> Dict[str, Any]:
    """Compute per-column missing counts and percentages sorted descending."""
    n = len(df)
    cols: List[Dict[str, Any]] = []
    for col in df.columns:
        miss = int(df[col].isna().sum())
        cols.append({
            "column": col,
            "missing_count": miss,
            "missing_percentage": round((miss / n) * 100, 2) if n > 0 else 0.0,
        })
    cols.sort(key=lambda c: c["missing_count"], reverse=True)
    return {"total_rows": n, "columns": cols}
