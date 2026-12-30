import pandas as pd
import pytest
from app.tools.pandas_tool import PandasTool, validate_filter_expr


def test_safe_filter_expr_allowed():
    df = pd.DataFrame({"region": ["North", "South"], "revenue": [100.0, 500.0]})
    res = PandasTool.run_analysis(
        df,
        operation="groupby",
        group_by=["region"],
        agg_col="revenue",
        filter_expr="revenue >= 200",
    )
    assert len(res["result_table"]) == 1
    assert res["result_table"][0]["region"] == "South"


def test_unsafe_filter_expr_blocked():
    for bad in ["@os.system('id')", "__import__('os')", "eval('1+1')", "lambda x: x"]:
        with pytest.raises(ValueError, match="disallowed"):
            validate_filter_expr(bad)


def test_invalid_filter_expr_raises_value_error():
    df = pd.DataFrame({"revenue": [1.0, 2.0]})
    with pytest.raises(ValueError, match="Invalid filter expression"):
        PandasTool.run_analysis(df, operation="summary_stats", filter_expr="nonexistent_col > 5")
