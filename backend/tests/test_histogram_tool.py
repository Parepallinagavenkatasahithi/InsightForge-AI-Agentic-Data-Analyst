import pandas as pd
from app.tools.histogram_tool import bucket_histogram


def test_bucket_histogram():
    df = pd.DataFrame({"x": [1, 2, 3, 10, 11, 12]})
    res = bucket_histogram(df, "x", bins=2)
    assert res["total_values"] == 6
    assert len(res["bins"]) == 2
