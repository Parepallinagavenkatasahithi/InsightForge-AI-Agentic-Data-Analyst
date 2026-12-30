import pandas as pd
from app.tools.winsorize_tool import winsorize_column


def test_winsorize_caps_extreme_values():
    df = pd.DataFrame({"x": list(range(1, 20)) + [1000]})
    res = winsorize_column(df, "x", lower_q=0.05, upper_q=0.95)
    assert res["clipped_count"] >= 1
    assert res["clipped_mean"] < df["x"].mean()
