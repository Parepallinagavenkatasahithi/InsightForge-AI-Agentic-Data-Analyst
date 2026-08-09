import pandas as pd
from app.tools.pandas_tool import PandasTool

def test_pandas_groupby_aggregation():
    df = pd.DataFrame({
        "region": ["North", "North", "South", "South"],
        "revenue": [100.0, 200.0, 150.0, 350.0]
    })
    res = PandasTool.run_analysis(
        df,
        operation="groupby",
        group_by=["region"],
        agg_col="revenue",
        agg_func="sum",
        ascending=False
    )
    table = res["result_table"]
    assert len(table) == 2
    assert table[0]["region"] == "South"
    assert table[0]["revenue"] == 500.0
    assert table[1]["region"] == "North"
    assert table[1]["revenue"] == 300.0
