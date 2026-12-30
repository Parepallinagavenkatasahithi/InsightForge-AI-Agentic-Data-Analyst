import pandas as pd
from app.tools.anomaly_consensus import consensus_anomalies


def test_consensus_anomalies_finds_extreme_spike():
    df = pd.DataFrame({"rev": [10.0] * 15 + [10000.0]})
    res = consensus_anomalies(df, "ds1", "rev")
    assert res["consensus_count"] >= 1
    assert res["anomalies"][0]["value"] == 10000.0
