import numpy as np
import pandas as pd
from typing import Dict, Any, List


def detect_mad_anomalies(df: pd.DataFrame, column: str, threshold: float = 3.5) -> Dict[str, Any]:
    """Detect robust outliers using Modified Z-Score based on Median Absolute Deviation (MAD)."""
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found.")
    s = pd.to_numeric(df[column], errors="coerce").dropna()
    if len(s) < 4:
        return {"column": column, "total_anomalies": 0, "anomalies": []}
    median = float(s.median())
    mad = float(np.median(np.abs(s - median)))
    if mad == 0:
        return {"column": column, "total_anomalies": 0, "anomalies": []}
    anomalies: List[Dict[str, Any]] = []
    for idx, val in s.items():
        mod_z = 0.6745 * abs(float(val) - median) / mad
        if mod_z > threshold:
            anomalies.append({"row_index": int(idx), "value": float(val), "modified_z": round(mod_z, 2)})
    anomalies.sort(key=lambda a: a["modified_z"], reverse=True)
    return {"column": column, "median": median, "mad": mad, "total_anomalies": len(anomalies), "anomalies": anomalies}
