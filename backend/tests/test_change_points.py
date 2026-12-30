import pandas as pd
from app.tools.change_points import detect_change_points


def test_detect_change_points_finds_step_jump():
    vals = [10, 10, 11, 10, 10, 100, 101, 100]
    dates = pd.date_range("2025-01-01", periods=len(vals), freq="D")
    df = pd.DataFrame({"d": dates, "v": vals})
    res = detect_change_points(df, "d", "v", z_threshold=1.8)
    assert len(res["change_points"]) >= 1
    assert res["change_points"][0]["delta"] == 90.0
