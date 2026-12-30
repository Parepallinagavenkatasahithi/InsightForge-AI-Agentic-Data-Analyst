import pandas as pd
from app.tools.cohort_tool import compute_retention_cohorts


def test_retention_cohorts():
    df = pd.DataFrame({
        "cid": ["c1", "c1", "c2"],
        "dt": ["2025-01-05", "2025-02-05", "2025-01-10"],
    })
    res = compute_retention_cohorts(df, "cid", "dt")
    assert res["cohorts"][0]["m0"] == 2
    assert res["cohorts"][0]["m1"] == 1
