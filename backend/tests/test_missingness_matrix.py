import pandas as pd
from app.services.missingness_matrix import missingness_matrix


def test_missingness_matrix_sorted():
    df = pd.DataFrame({"a": [1, None, None], "b": [1, 2, None], "c": [1, 2, 3]})
    res = missingness_matrix(df)
    assert [c["column"] for c in res["columns"]] == ["a", "b", "c"]
    assert res["columns"][0]["missing_percentage"] == 66.67
