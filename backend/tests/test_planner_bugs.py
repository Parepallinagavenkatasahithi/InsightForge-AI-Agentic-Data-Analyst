import pandas as pd
from app.agents.planner import QueryPlanner


def test_planner_followup_does_not_mutate_previous_plan():
    df = pd.DataFrame({"region": ["North", "South", "East"], "revenue": [10, 20, 30]})
    p = QueryPlanner()
    first = p.plan_query("Which region had highest revenue?", df, conversation_id="s1")
    assert first.params["limit"] == 10
    second = p.plan_query("Now show top 2", df, conversation_id="s1")
    assert second.params["limit"] == 2
    assert first.params["limit"] == 10


def test_planner_handles_dataframe_without_numeric_columns():
    df = pd.DataFrame({"city": ["NYC", "LA"]})
    p = QueryPlanner()
    plan = p.plan_query("Forecast future trend", df, conversation_id="s2")
    assert plan.tool_name == "data_quality_checker"
    fallback = p.plan_query("summarize everything", df, conversation_id="s3")
    assert fallback.tool_name == "pandas_analysis"
