import pandas as pd
from app.services.quality_scorer import compute_weighted_quality_score


def test_quality_scorer_penalizes_nulls_and_dups():
    clean = pd.DataFrame({"a": [1, 2, 3], "b": ["x", "y", "z"]})
    dirty = pd.DataFrame({"a": [1, 1, None], "b": ["x", "x", None]})
    s_clean = compute_weighted_quality_score(clean)
    s_dirty = compute_weighted_quality_score(dirty)
    assert s_clean["score"] == 100
    assert s_dirty["score"] < s_clean["score"]
    assert compute_weighted_quality_score(pd.DataFrame())["score"] == 0
