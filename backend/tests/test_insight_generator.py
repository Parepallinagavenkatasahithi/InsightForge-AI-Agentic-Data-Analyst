from app.services.insight_generator import compute_summary_insights


def test_deterministic_insights_math():
    rows = [{"region": "North", "rev": 75}, {"region": "South", "rev": 25}]
    ins = compute_summary_insights(rows, "region", "rev")
    assert "75.0%" in ins[0]
    assert "100.00" in ins[1]
