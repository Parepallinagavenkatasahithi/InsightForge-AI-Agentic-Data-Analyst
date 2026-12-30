import pandas as pd
from app.tools.mad_anomaly import detect_mad_anomalies


def test_mad_anomaly_detects_extreme_outlier():
    df = pd.DataFrame({"val": [10, 11, 10, 9, 10, 12, 11, 1000]})
    res = detect_mad_anomalies(df, "val")
    assert res["total_anomalies"] >= 1
    assert res["anomalies"][0]["value"] == 1000.0
