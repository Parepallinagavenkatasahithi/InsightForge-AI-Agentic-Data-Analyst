import pandas as pd
from typing import Dict, Any


def compute_retention_cohorts(df: pd.DataFrame, customer_col: str, date_col: str) -> Dict[str, Any]:
    w = df[[customer_col, date_col]].copy()
    w[date_col] = pd.to_datetime(w[date_col], errors="coerce")
    w = w.dropna()
    w["order_month"] = w[date_col].dt.to_period("M")
    w["cohort_month"] = w.groupby(customer_col)["order_month"].transform("min")
    w["period_index"] = (w["order_month"] - w["cohort_month"]).apply(lambda p: p.n)
    cohorts = w.groupby(["cohort_month", "period_index"])[customer_col].nunique().unstack(fill_value=0)
    cohorts.index = cohorts.index.astype(str)
    cohorts.columns = [f"m{int(c)}" for c in cohorts.columns]
    return {"cohorts": cohorts.reset_index().to_dict(orient="records")}
