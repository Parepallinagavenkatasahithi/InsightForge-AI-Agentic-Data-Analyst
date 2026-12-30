import json
from app.services.json_report import generate_json_report


def test_json_report_structure():
    raw = generate_json_report("sales.csv", "Total?", {"tool_used": "pandas", "answer": "100", "insights": ["x"]})
    data = json.loads(raw)
    assert data["dataset"] == "sales.csv"
    assert data["report_version"] == "1.0"
