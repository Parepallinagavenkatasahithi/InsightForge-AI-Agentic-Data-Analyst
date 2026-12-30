import pandas as pd
from app.services.percentile_stats import compute_percentiles


def test_compute_percentiles():
    df = pd.DataFrame({"x": list(range(1, 101))})
    res = compute_percentiles(df)
    assert res["x"]["p50"] == 50.5
    assert res["x"]["p95"] > res["x"]["p75"] > res["x"]["p25"]
