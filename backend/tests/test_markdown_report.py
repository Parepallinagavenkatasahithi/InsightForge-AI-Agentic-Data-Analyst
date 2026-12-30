from app.services.markdown_report import generate_markdown_report


def test_markdown_report_sections():
    md = generate_markdown_report("sales.csv", "Top region?", {"answer": "North", "insights": ["A", "B"], "tool_used": "pandas_analysis", "execution_time_ms": 5.2, "sql_query": "SELECT 1"})
    assert "# InsightForge AI" in md
    assert "`sales.csv`" in md
    assert "- A" in md and "SELECT 1" in md
