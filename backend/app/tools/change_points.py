import pandas as pd
from typing import Dict, Any


def detect_change_points(df: pd.DataFrame, date_col: str, value_col: str, z_threshold: float = 2.0) -> Dict[str, Any]:
    """Identify sudden period-over-period shifts in a time series."""
    w = df[[date_col, value_col]].copy()
    w[date_col] = pd.to_datetime(w[date_col], errors="coerce")
    w = w.dropna().sort_values(date_col)
    diffs = w[value_col].diff().dropna()
    if len(diffs) < 3 or diffs.std() == 0:
        return {"change_points": []}
    mean_d, std_d = float(diffs.mean()), float(diffs.std())
    pts = []
    for idx, delta in diffs.items():
        z = abs((float(delta) - mean_d) / std_d)
        if z >= z_threshold:
            pts.append({
                "date": w.loc[idx, date_col].strftime("%Y-%m-%d"),
                "value": round(float(w.loc[idx, value_col]), 2),
                "delta": round(float(delta), 2),
                "z_score": round(z, 2),
            })
    return {"change_points": pts}
