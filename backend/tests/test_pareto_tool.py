import pandas as pd
from app.tools.pareto_tool import compute_pareto


def test_pareto_cumulative_share():
    df = pd.DataFrame({"p": ["A", "B", "C"], "rev": [70, 20, 10]})
    res = compute_pareto(df, "p", "rev")
    assert res["total"] == 100.0
    assert res["rows"][-1]["cumulative_pct"] == 100.0
    assert "A" in res["top_80_contributors"]
