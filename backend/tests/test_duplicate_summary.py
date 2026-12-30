import pandas as pd
from app.services.duplicate_summary import duplicate_summary


def test_duplicate_summary_full_and_subset():
    df = pd.DataFrame({"id": [1, 1, 2, 3], "val": [10, 10, 20, 30]})
    assert duplicate_summary(df)["duplicate_rows"] == 1
    assert duplicate_summary(df, subset=["id"])["duplicate_percentage"] == 25.0
