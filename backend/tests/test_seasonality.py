import pandas as pd
from app.tools.seasonality import detect_seasonality_by_month


def test_seasonality_index():
    df = pd.DataFrame({
        "d": ["2025-01-01", "2025-02-01", "2025-03-01"],
        "v": [100, 200, 300],
    })
    res = detect_seasonality_by_month(df, "d", "v")
    assert res["overall_mean"] == 200.0
    assert res["months"][1]["seasonal_index"] == 1.0
