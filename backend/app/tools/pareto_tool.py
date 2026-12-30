import pandas as pd
from typing import List, Dict, Any


def compute_pareto(df: pd.DataFrame, group_col: str, value_col: str) -> Dict[str, Any]:
    if group_col not in df.columns or value_col not in df.columns:
        raise ValueError("Missing group_col or value_col.")
    grouped = df.groupby(group_col)[value_col].sum().sort_values(ascending=False).reset_index()
    total = float(grouped[value_col].sum())
    if total == 0:
        grouped["share_pct"] = 0.0
        grouped["cumulative_pct"] = 0.0
    else:
        grouped["share_pct"] = (grouped[value_col] / total * 100).round(2)
        grouped["cumulative_pct"] = grouped["share_pct"].cumsum().round(2)
    rows: List[Dict[str, Any]] = grouped.to_dict(orient="records")
    top_80 = [r[group_col] for r in rows if r["cumulative_pct"] <= 80.0] or ([rows[0][group_col]] if rows else [])
    return {"total": round(total, 2), "top_80_contributors": top_80, "rows": rows}
