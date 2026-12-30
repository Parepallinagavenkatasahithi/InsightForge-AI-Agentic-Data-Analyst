import pandas as pd
from app.tools.rolling_tool import compute_rolling_stats


def test_rolling_mean_calculation():
    df = pd.DataFrame({"d": ["2025-01-01", "2025-01-02", "2025-01-03"], "v": [10, 20, 30]})
    res = compute_rolling_stats(df, "d", "v", window=2)
    assert res["rows"][2]["rolling_mean"] == 25.0
