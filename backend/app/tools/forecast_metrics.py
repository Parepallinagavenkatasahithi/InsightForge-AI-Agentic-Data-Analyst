import numpy as np
from typing import List, Dict


def compute_forecast_metrics(actual: List[float], predicted: List[float]) -> Dict[str, float]:
    """Compute MAE, RMSE, and MAPE for forecast backtesting."""
    if not actual or len(actual) != len(predicted):
        raise ValueError("actual and predicted must be non-empty lists of equal length.")
    y = np.asarray(actual, dtype=float)
    p = np.asarray(predicted, dtype=float)
    err = y - p
    mae = float(np.mean(np.abs(err)))
    rmse = float(np.sqrt(np.mean(err ** 2)))
    non_zero = y != 0
    mape = float(np.mean(np.abs(err[non_zero] / y[non_zero])) * 100) if np.any(non_zero) else 0.0
    return {"mae": round(mae, 3), "rmse": round(rmse, 3), "mape": round(mape, 2)}
