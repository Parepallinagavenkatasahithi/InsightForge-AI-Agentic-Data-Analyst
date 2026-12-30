import pandas as pd
from app.services.correlation_insights import top_correlations


def test_top_correlations_filters_and_sorts():
    df = pd.DataFrame({
        "a": [1, 2, 3, 4, 5],
        "b": [2, 4, 6, 8, 10],
        "c": [10, 8, 6, 4, 2],
        "d": [1, 5, 2, 4, 3],
    })
    pairs = top_correlations(df, threshold=0.9)
    assert len(pairs) == 3
    assert abs(pairs[0]["correlation"]) == 1.0
    assert {p["direction"] for p in pairs} == {"positive", "negative"}
