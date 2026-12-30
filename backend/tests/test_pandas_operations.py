from app.tools.pandas_tool import PandasTool
import pandas as pd


def test_pandas_tool_summary_stats_and_correlation():
    df = pd.DataFrame({"a": [1, 2, 3, 4], "b": [2, 4, 6, 8]})
    s = PandasTool.run_analysis(df, operation="summary_stats")
    assert s["columns"][0] == "column"
    c = PandasTool.run_analysis(df, operation="correlation")
    assert len(c["result_table"]) == 2
    t = PandasTool.run_analysis(df, operation="top_n", sort_by="a", limit=2, ascending=False)
    assert t["result_table"][0]["a"] == 4
