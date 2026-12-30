from app.agents.column_resolver import resolve_column


def test_resolve_column_exact_and_fuzzy():
    cols = ["order_date", "revenue", "customer_region"]
    assert resolve_column("Revenue", cols) == "revenue"
    assert resolve_column("revnue", cols) == "revenue"
    assert resolve_column("completely_unrelated_xyz", cols) is None
