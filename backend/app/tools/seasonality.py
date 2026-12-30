import pandas as pd
from typing import Dict, Any, List


def detect_seasonality_by_month(df: pd.DataFrame, date_col: str, value_col: str) -> Dict[str, Any]:
    """Compute monthly index scores comparing each calendar month to the overall mean."""
    w = df[[date_col, value_col]].copy()
    w[date_col] = pd.to_datetime(w[date_col], errors="coerce")
    w = w.dropna()
    if w.empty:
        return {"months": []}
    w["month"] = w[date_col].dt.month
    overall = float(w[value_col].mean()) or 1.0
    grp = w.groupby("month")[value_col].mean().sort_index()
    months: List[Dict[str, Any]] = [
        {"month": int(m), "avg_value": round(float(v), 2), "seasonal_index": round(float(v) / overall, 3)}
        for m, v in grp.items()
    ]
    return {"overall_mean": round(overall, 2), "months": months}
