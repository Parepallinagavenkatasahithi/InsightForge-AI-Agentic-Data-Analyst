import pandas as pd
from app.tools.forecast_backtest import backtest_linear_forecast


def test_backtest_linear_forecast_exact_trend():
    df = pd.DataFrame({
        "d": pd.date_range("2025-01-01", periods=8, freq="MS"),
        "v": [100, 110, 120, 130, 140, 150, 160, 170],
    })
    res = backtest_linear_forecast(df, "d", "v", holdout=2)
    assert res["holdout"] == 2
    assert res["mae"] < 3.0
