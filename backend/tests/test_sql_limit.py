from app.tools.sql_limit import ensure_row_limit


def test_ensure_row_limit_appends_only_when_missing():
    assert ensure_row_limit("SELECT * FROM sales;", max_rows=50) == "SELECT * FROM sales LIMIT 50"
    assert ensure_row_limit("SELECT * FROM sales LIMIT 5", max_rows=50) == "SELECT * FROM sales LIMIT 5"
