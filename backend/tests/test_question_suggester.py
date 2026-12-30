import pandas as pd
from app.agents.question_suggester import suggest_questions


def test_suggest_questions_adapts_to_schema():
    df = pd.DataFrame({"dept": ["Eng", "Sales"], "spend": [100, 200], "tx_date": ["2025-01-01", "2025-02-01"]})
    qs = suggest_questions(df)
    assert any("dept" in q and "spend" in q for q in qs)
    assert any("Forecast spend" in q for q in qs)
