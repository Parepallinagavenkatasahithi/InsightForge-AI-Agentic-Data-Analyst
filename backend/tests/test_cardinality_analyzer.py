import pandas as pd
from app.services.cardinality_analyzer import find_high_cardinality_columns


def test_flags_high_cardinality_id_column():
    df = pd.DataFrame({"txn_id": [f"T{i}" for i in range(12)], "region": ["N"] * 6 + ["S"] * 6})
    flagged = find_high_cardinality_columns(df)
    assert len(flagged) == 1
    assert flagged[0]["column"] == "txn_id"
