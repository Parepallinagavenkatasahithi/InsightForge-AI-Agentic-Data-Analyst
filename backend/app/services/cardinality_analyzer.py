import pandas as pd
from typing import List, Dict, Any


def find_high_cardinality_columns(df: pd.DataFrame, ratio_threshold: float = 0.9, min_rows: int = 10) -> List[Dict[str, Any]]:
    """Flag categorical columns whose unique ratio suggests IDs or free text."""
    if len(df) < min_rows:
        return []
    flagged: List[Dict[str, Any]] = []
    for col in df.select_dtypes(include=["object", "category"]).columns:
        non_null = df[col].dropna()
        if non_null.empty:
            continue
        ratio = float(non_null.nunique()) / len(non_null)
        if ratio >= ratio_threshold:
            flagged.append({"column": col, "unique_count": int(non_null.nunique()), "unique_ratio": round(ratio, 3)})
    return flagged
