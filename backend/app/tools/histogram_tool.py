import pandas as pd
from typing import Dict, Any


def bucket_histogram(df: pd.DataFrame, column: str, bins: int = 10) -> Dict[str, Any]:
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found.")
    s = pd.to_numeric(df[column], errors="coerce").dropna()
    if s.empty:
        return {"column": column, "bins": []}
    counts, edges = pd.cut(s, bins=bins, retbins=True)
    vc = counts.value_counts().sort_index()
    out = [{"range": str(idx), "count": int(val)} for idx, val in vc.items()]
    return {"column": column, "total_values": int(len(s)), "bins": out}
