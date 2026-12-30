import pandas as pd
from app.services.pii_detector import detect_pii_columns


def test_detect_pii_by_header_and_values():
    df = pd.DataFrame({
        "contact": ["alice@example.com", "bob@example.com"],
        "phone_number": ["555-0100", "555-0101"],
        "revenue": [100, 200],
    })
    res = detect_pii_columns(df)
    by_col = {r["column"]: r["pii_type"] for r in res}
    assert by_col == {"contact": "email", "phone_number": "phone"}
