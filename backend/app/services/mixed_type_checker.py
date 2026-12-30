import pandas as pd
from typing import Dict, Any, List


def detect_mixed_type_columns(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """Identify object columns that contain a mix of numeric strings and non-numeric text."""
    issues: List[Dict[str, Any]] = []
    for col in df.select_dtypes(include=["object"]).columns:
        non_null = df[col].dropna().astype(str).str.strip()
        if non_null.empty:
            continue
        parsed_num = pd.to_numeric(non_null, errors="coerce")
        num_ratio = float(parsed_num.notna().mean())
        if 0.2 <= num_ratio < 0.99:
            issues.append({
                "column": col,
                "numeric_ratio": round(num_ratio, 3),
                "non_numeric_samples": non_null[parsed_num.isna()].head(3).tolist(),
            })
    return issues
