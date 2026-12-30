import pandas as pd
from app.services.mixed_type_checker import detect_mixed_type_columns


def test_detects_mixed_numeric_and_text_column():
    df = pd.DataFrame({"price": ["10", "20", "30", "N/A"], "city": ["NY", "LA", "SF", "TX"]})
    issues = detect_mixed_type_columns(df)
    assert len(issues) == 1
    assert issues[0]["column"] == "price"
    assert "N/A" in issues[0]["non_numeric_samples"]
