import pandas as pd
from typing import Dict, Any


def winsorize_column(df: pd.DataFrame, column: str, lower_q: float = 0.05, upper_q: float = 0.95) -> Dict[str, Any]:
    """Return summary of clipping extreme values to [lower_q, upper_q] quantiles."""
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found.")
    s = pd.to_numeric(df[column], errors="coerce").dropna()
    if s.empty:
        return {"column": column, "clipped_count": 0, "lower_cap": 0.0, "upper_cap": 0.0}
    lo, hi = float(s.quantile(lower_q)), float(s.quantile(upper_q))
    clipped = s.clip(lower=lo, upper=hi)
    n_clipped = int((clipped != s).sum())
    return {
        "column": column,
        "lower_cap": round(lo, 3),
        "upper_cap": round(hi, 3),
        "clipped_count": n_clipped,
        "clipped_mean": round(float(clipped.mean()), 3),
    }
