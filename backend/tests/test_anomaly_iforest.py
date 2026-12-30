import pandas as pd
import pytest
from app.tools.anomaly_tool import AnomalyTool


def test_isolation_forest_picks_most_deviant_column():
    df = pd.DataFrame({
        "normal_col": [10.0] * 25,
        "spike_col": [1.0] * 24 + [5000.0],
    })
    res = AnomalyTool.detect_anomalies(df, dataset_id="d1", method="isolation_forest")
    assert res.total_anomalies >= 1
    assert res.anomalies[0].column_name == "spike_col"


def test_invalid_anomaly_method_raises():
    df = pd.DataFrame({"a": [1, 2, 3, 4]})
    with pytest.raises(ValueError, match="Unsupported"):
        AnomalyTool.detect_anomalies(df, dataset_id="d1", method="bogus")
