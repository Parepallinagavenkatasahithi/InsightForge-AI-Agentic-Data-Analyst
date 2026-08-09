import pandas as pd
from app.tools.anomaly_tool import AnomalyTool

def test_iqr_anomaly_detection():
    df = pd.DataFrame({
        "revenue": [100.0, 110.0, 105.0, 95.0, 102.0, 98.0, 101.0, 125000.0]
    })
    res = AnomalyTool.detect_anomalies(df, dataset_id="ds1", column_name="revenue", method="iqr")
    assert res.total_anomalies >= 1
    anom = res.anomalies[0]
    assert anom.actual_value == 125000.0
    assert "above upper bound" in anom.explanation
