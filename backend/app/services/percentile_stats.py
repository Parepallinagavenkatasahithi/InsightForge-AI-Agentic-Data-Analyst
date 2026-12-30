import pandas as pd
from typing import Dict


def compute_percentiles(df: pd.DataFrame, quantiles: list[float] | None = None) -> Dict[str, Dict[str, float]]:
    """Compute configurable quantiles for every numeric column."""
    qs = quantiles or [0.05, 0.25, 0.5, 0.75, 0.95]
    out: Dict[str, Dict[str, float]] = {}
    for col in df.select_dtypes(include=["number"]).columns:
        s = df[col].dropna()
        if s.empty:
            continue
        out[col] = {f"p{int(q * 100)}": round(float(s.quantile(q)), 3) for q in qs}
    return out
