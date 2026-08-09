import pandas as pd
from app.services.profiling_service import ProfilingService

def test_dataset_profiling():
    svc = ProfilingService()
    df = pd.DataFrame({
        "order_id": [1, 2, 3, 4, 5],
        "region": ["North", "South", "North", "East", "West"],
        "revenue": [100.0, 200.0, 150.0, 300.0, 250.0]
    })
    profile = svc.profile_dataset("ds1", "test.csv", df)
    assert profile.row_count == 5
    assert profile.column_count == 3
    assert "revenue" in profile.numerical_columns
    assert "region" in profile.categorical_columns
    assert profile.data_quality_score >= 80
