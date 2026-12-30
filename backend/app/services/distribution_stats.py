import pandas as pd
from typing import Dict, Any, List


def detect_skewness_kurtosis(df: pd.DataFrame) -> Dict[str, Dict[str, float]]:
    """Compute skewness and kurtosis for numeric columns with >= 3 non-null values."""
    out: Dict[str, Dict[str, float]] = {}
    for col in df.select_dtypes(include=["number"]).columns:
        s = df[col].dropna()
        if len(s) < 3:
            continue
        skew = float(s.skew())
        kurt = float(s.kurt())
        out[col] = {
            "skewness": 0.0 if pd.isna(skew) else round(skew, 3),
            "kurtosis": 0.0 if pd.isna(kurt) else round(kurt, 3),
            "shape": "right-skewed" if skew > 0.5 else ("left-skewed" if skew < -0.5 else "symmetric"),
        }
    return out


def top_categories(df: pd.DataFrame, max_categories: int = 5) -> Dict[str, List[Dict[str, Any]]]:
    """Return top value frequencies per categorical column."""
    result: Dict[str, List[Dict[str, Any]]] = {}
    for col in df.select_dtypes(include=["object", "category"]).columns:
        vc = df[col].value_counts(dropna=True).head(max_categories)
        result[col] = [{"value": str(k), "count": int(v)} for k, v in vc.items()]
    return result
