from typing import Dict, Any, List
import pandas as pd
from app.tools.anomaly_tool import AnomalyTool


def consensus_anomalies(df: pd.DataFrame, dataset_id: str, column: str) -> Dict[str, Any]:
    """Flag rows detected by both IQR and Z-score anomaly detectors."""
    iqr_res = AnomalyTool.detect_anomalies(df, dataset_id, column_name=column, method="iqr")
    z_res = AnomalyTool.detect_anomalies(df, dataset_id, column_name=column, method="zscore")
    iqr_idx = {a.row_index for a in iqr_res.anomalies}
    z_idx = {a.row_index for a in z_res.anomalies}
    shared = sorted(iqr_idx & z_idx)
    items: List[Dict[str, Any]] = [
        {"row_index": idx, "value": float(df.loc[idx, column]), "methods": ["iqr", "zscore"]}
        for idx in shared
    ]
    return {"dataset_id": dataset_id, "column": column, "consensus_count": len(items), "anomalies": items}
