import pytest
from app.tools.sql_tool import SQLTool

def test_sql_validation_safe():
    valid, msg = SQLTool.validate_sql("SELECT * FROM sales WHERE revenue > 1000")
    assert valid

def test_sql_validation_forbidden_drop():
    valid, msg = SQLTool.validate_sql("DROP TABLE sales")
    assert not valid
    assert "Forbidden SQL keyword" in msg

def test_sql_validation_forbidden_delete():
    valid, msg = SQLTool.validate_sql("DELETE FROM sales WHERE region = 'North'")
    assert not valid
    assert "Forbidden SQL keyword" in msg

def test_sql_validation_multiple_statements():
    valid, msg = SQLTool.validate_sql("SELECT * FROM sales; DROP TABLE sales")
    assert not valid
    assert "Multiple SQL statements" in msg
