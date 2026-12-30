import pandas as pd
from typing import List, Dict, Any


def profile_date_columns(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """Summarize min/max/span/missing gaps for parseable date columns."""
    out: List[Dict[str, Any]] = []
    for col in df.columns:
        if "date" not in col.lower() and not pd.api.types.is_datetime64_any_dtype(df[col]):
            continue
        parsed = pd.to_datetime(df[col], errors="coerce").dropna()
        if parsed.empty:
            continue
        min_d, max_d = parsed.min(), parsed.max()
        out.append({
            "column": col,
            "min_date": min_d.strftime("%Y-%m-%d"),
            "max_date": max_d.strftime("%Y-%m-%d"),
            "span_days": int((max_d - min_d).days),
            "unique_dates": int(parsed.nunique()),
        })
    return out
