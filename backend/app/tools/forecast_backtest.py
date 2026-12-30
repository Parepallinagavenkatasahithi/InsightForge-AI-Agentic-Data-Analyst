import numpy as np
import pandas as pd
from typing import Dict, Any
from sklearn.linear_model import Ridge


def backtest_linear_forecast(df: pd.DataFrame, date_col: str, value_col: str, holdout: int = 2) -> Dict[str, Any]:
    """Hold out the last N monthly intervals and measure Ridge trend error."""
    w = df[[date_col, value_col]].copy()
    w[date_col] = pd.to_datetime(w[date_col], errors="coerce")
    w = w.dropna().set_index(date_col).resample("MS")[value_col].sum().reset_index()
    if len(w) <= holdout + 2:
        raise ValueError("Not enough intervals to run backtest.")
    split = len(w) - holdout
    x = np.arange(len(w)).reshape(-1, 1)
    y = w[value_col].values.astype(float)
    model = Ridge(alpha=1.0).fit(x[:split], y[:split])
    preds = np.maximum(0.0, model.predict(x[split:]))
    mae = float(np.mean(np.abs(y[split:] - preds)))
    return {
        "holdout": holdout,
        "actual": [round(float(v), 2) for v in y[split:]],
        "predicted": [round(float(v), 2) for v in preds],
        "mae": round(mae, 2),
    }
