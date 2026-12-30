import pandas as pd
from typing import List, Dict, Any


def top_correlations(df: pd.DataFrame, threshold: float = 0.5) -> List[Dict[str, Any]]:
    """Return unique numeric column pairs with |Pearson r| >= threshold."""
    num_df = df.select_dtypes(include=["number"])
    cols = list(num_df.columns)
    if len(cols) < 2:
        return []
    corr = num_df.corr()
    pairs: List[Dict[str, Any]] = []
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            val = float(corr.iloc[i, j])
            if pd.isna(val):
                continue
            if abs(val) >= threshold:
                pairs.append({
                    "column_a": cols[i],
                    "column_b": cols[j],
                    "correlation": round(val, 4),
                    "direction": "positive" if val > 0 else "negative",
                })
    pairs.sort(key=lambda p: abs(p["correlation"]), reverse=True)
    return pairs
