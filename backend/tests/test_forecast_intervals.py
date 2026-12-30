import pandas as pd
from app.tools.forecast_intervals import forecast_with_intervals


def test_forecast_with_intervals_bounds():
    df = pd.DataFrame({
        "d": pd.date_range("2025-01-01", periods=6, freq="MS"),
        "v": [100, 120, 130, 155, 165, 190],
    })
    res = forecast_with_intervals(df, "d", "v", periods=3)
    assert len(res["forecast"]) == 3
    for pt in res["forecast"]:
        assert pt["lower_95"] <= pt["forecast"] <= pt["upper_95"]
