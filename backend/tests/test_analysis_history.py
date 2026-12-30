from app.services.analysis_history import AnalysisHistory


def test_analysis_history_orders_newest_first():
    hist = AnalysisHistory(max_items=2)
    hist.record("q1", "pandas_analysis", 10.0, ["d1"])
    hist.record("q2", "sql_analysis", 12.0, ["d1"])
    hist.record("q3", "anomaly_detector", 8.0, ["d2"])
    recent = hist.list_recent()
    assert [r["query"] for r in recent] == ["q3", "q2"]
