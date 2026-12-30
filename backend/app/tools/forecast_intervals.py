import numpy as np
import pandas as pd
from typing import Dict, Any


def forecast_with_intervals(df: pd.DataFrame, date_col: str, value_col: str, periods: int = 6) -> Dict[str, Any]:
    """Linear trend forecast returning 95% residual prediction intervals."""
    w = df[[date_col, value_col]].copy()
    w[date_col] = pd.to_datetime(w[date_col], errors="coerce")
    w = w.dropna().set_index(date_col).resample("MS")[value_col].sum().reset_index()
    if len(w) < 3:
        raise ValueError("Need at least 3 monthly points for interval forecast.")
    x = np.arange(len(w), dtype=float)
    y = w[value_col].astype(float).values
    slope, intercept = np.polyfit(x, y, 1)
    resid = y - (slope * x + intercept)
    sigma = float(np.std(resid))
    last = w[date_col].max()
    fc = []
    for i in range(1, periods + 1):
        pred = max(0.0, float(slope * (len(w) - 1 + i) + intercept))
        fc.append({
            "date": (last + pd.DateOffset(months=i)).strftime("%Y-%m-%d"),
            "forecast": round(pred, 2),
            "lower_95": round(max(0.0, pred - 1.96 * sigma), 2),
            "upper_95": round(pred + 1.96 * sigma, 2),
        })
    return {"slope": round(float(slope), 3), "residual_std": round(sigma, 3), "forecast": fc}
