from app.tools.sql_tool import SQLTool


def test_sql_allows_leading_comment_select():
    valid, _ = SQLTool.validate_sql("/* summary */ SELECT 1 AS ok")
    assert valid


def test_sql_allows_semicolon_inside_string_literal():
    valid, _ = SQLTool.validate_sql("SELECT * FROM sales WHERE note = 'a;b'")
    assert valid


def test_sql_blocks_duckdb_file_read_functions():
    for q in [
        "SELECT * FROM read_csv_auto('/etc/passwd')",
        "SELECT * FROM read_parquet('secret.parquet')",
        "SELECT * FROM read_json('config.json')",
        "SELECT * FROM glob('/etc/*')",
    ]:
        valid, msg = SQLTool.validate_sql(q)
        assert not valid
        assert "Forbidden DuckDB function" in msg


def test_sql_blocks_comment_obfuscated_drop():
    valid, msg = SQLTool.validate_sql("SELECT 1; -- safe\nDROP TABLE sales")
    assert not valid
    assert "Multiple SQL statements" in msg


def test_sql_rejects_empty_query():
    valid, msg = SQLTool.validate_sql("   ")
    assert not valid
    assert "empty" in msg.lower()
