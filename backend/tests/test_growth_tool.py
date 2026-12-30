import pandas as pd
from app.tools.growth_tool import compute_growth_rates


def test_monthly_growth_rates():
    df = pd.DataFrame({"d": ["2025-01-10", "2025-02-10", "2025-03-10"], "v": [100, 150, 150]})
    res = compute_growth_rates(df, "d", "v")
    assert res["rows"][0]["mom_growth_pct"] is None
    assert res["rows"][1]["mom_growth_pct"] == 50.0
    assert res["rows"][2]["mom_growth_pct"] == 0.0
