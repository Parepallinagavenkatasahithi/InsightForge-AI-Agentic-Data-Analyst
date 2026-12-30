import pandas as pd
from typing import Dict, Any


def compute_pivot(df: pd.DataFrame, index: str, columns: str, values: str, aggfunc: str = "sum") -> Dict[str, Any]:
    for col in (index, columns, values):
        if col not in df.columns:
            raise ValueError(f"Column '{col}' not found.")
    allowed = {"sum", "mean", "count", "min", "max"}
    if aggfunc not in allowed:
        raise ValueError(f"Unsupported aggfunc '{aggfunc}'.")
    piv = pd.pivot_table(df, index=index, columns=columns, values=values, aggfunc=aggfunc, fill_value=0).reset_index()
    piv.columns = [str(c) for c in piv.columns]
    return {"columns": list(piv.columns), "rows": piv.to_dict(orient="records")}
