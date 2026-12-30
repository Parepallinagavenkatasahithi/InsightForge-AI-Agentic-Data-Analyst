import pandas as pd
from app.services.distribution_stats import detect_skewness_kurtosis, top_categories


def test_skewness_and_top_categories():
    df = pd.DataFrame({
        "region": ["North", "North", "South", "East"],
        "val": [1.0, 2.0, 2.0, 100.0],
    })
    sk = detect_skewness_kurtosis(df)
    assert sk["val"]["shape"] == "right-skewed"
    tc = top_categories(df, max_categories=2)
    assert tc["region"][0] == {"value": "North", "count": 2}
