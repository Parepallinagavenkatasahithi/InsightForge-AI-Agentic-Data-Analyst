import pandas as pd
from typing import Dict, Any


def compute_rolling_stats(df: pd.DataFrame, date_col: str, value_col: str, window: int = 3) -> Dict[str, Any]:
    if date_col not in df.columns or value_col not in df.columns:
        raise ValueError("Specified date_col or value_col not found.")
    if window < 1:
        raise ValueError("Window must be >= 1.")
    w = df[[date_col, value_col]].copy()
    w[date_col] = pd.to_datetime(w[date_col], errors="coerce")
    w = w.dropna().sort_values(date_col)
    w["rolling_mean"] = w[value_col].rolling(window=window, min_periods=1).mean().round(2)
    w["rolling_std"] = w[value_col].rolling(window=window, min_periods=1).std().fillna(0).round(2)
    w[date_col] = w[date_col].dt.strftime("%Y-%m-%d")
    return {"window": window, "rows": w.to_dict(orient="records")}
