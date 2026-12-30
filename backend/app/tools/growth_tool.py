import pandas as pd
from typing import Dict, Any


def compute_growth_rates(df: pd.DataFrame, date_col: str, value_col: str) -> Dict[str, Any]:
    w = df[[date_col, value_col]].copy()
    w[date_col] = pd.to_datetime(w[date_col], errors="coerce")
    w = w.dropna().set_index(date_col).resample("MS")[value_col].sum().reset_index()
    w["pct_change"] = (w[value_col].pct_change() * 100).replace([float("inf"), float("-inf")], None)
    rows = [
        {
            "period": r[date_col].strftime("%Y-%m"),
            "value": round(float(r[value_col]), 2),
            "mom_growth_pct": None if pd.isna(r["pct_change"]) else round(float(r["pct_change"]), 2),
        }
        for _, r in w.iterrows()
    ]
    return {"periods": len(rows), "rows": rows}
