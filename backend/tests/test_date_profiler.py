import pandas as pd
from app.services.date_profiler import profile_date_columns


def test_profile_date_columns():
    df = pd.DataFrame({"order_date": ["2025-01-01", "2025-01-11", "2025-02-01"], "rev": [1, 2, 3]})
    res = profile_date_columns(df)
    assert len(res) == 1
    assert res[0]["span_days"] == 31
    assert res[0]["unique_dates"] == 3
