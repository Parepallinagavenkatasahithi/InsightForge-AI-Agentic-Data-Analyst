import numpy as np
import pandas as pd
from app.services.profiling_service import ProfilingService


def test_profiling_handles_all_null_and_inf_columns():
    svc = ProfilingService()
    df = pd.DataFrame({
        "empty_col": [None, None, None],
        "metric": [10.0, np.inf, 20.0],
    })
    profile = svc.profile_dataset("ds_null", "nulls.csv", df)
    assert any(i.category == "All-Null Column" for i in profile.quality_issues)
    assert profile.summary_stats["metric"]["sum"] == 30.0
    assert profile.summary_stats["metric"]["max"] == 20.0


def test_profiling_invalidate_clears_cache():
    svc = ProfilingService()
    df1 = pd.DataFrame({"a": [1, 2]})
    svc.profile_dataset("ds_cache", "a.csv", df1)
    assert svc.get_cached_profile("ds_cache") is not None
    svc.invalidate("ds_cache")
    assert svc.get_cached_profile("ds_cache") is None
