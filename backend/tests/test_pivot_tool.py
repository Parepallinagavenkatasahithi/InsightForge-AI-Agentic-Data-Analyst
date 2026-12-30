import pandas as pd
from app.tools.pivot_tool import compute_pivot


def test_compute_pivot_table():
    df = pd.DataFrame({"region": ["N", "N", "S"], "cat": ["A", "B", "A"], "rev": [10, 20, 30]})
    res = compute_pivot(df, index="region", columns="cat", values="rev", aggfunc="sum")
    assert res["columns"] == ["region", "A", "B"]
    assert len(res["rows"]) == 2
