import re
from typing import Dict, Any
from app.services.dataset_service import dataset_service
from app.tools.sql_tool import SQLTool


def ensure_row_limit(sql: str, max_rows: int = 500) -> str:
    """Append a LIMIT clause to SELECT/WITH queries when none is present."""
    stripped = sql.strip().rstrip(";")
    if re.search(r"\bLIMIT\s+\d+\b", stripped, flags=re.IGNORECASE):
        return stripped
    return f"{stripped} LIMIT {max_rows}"


def execute_bounded_sql(sql_query: str, max_rows: int = 500) -> Dict[str, Any]:
    ok, msg = SQLTool.validate_sql(sql_query)
    if not ok:
        raise ValueError(msg)
    bounded = ensure_row_limit(sql_query, max_rows=max_rows)
    df = dataset_service.duckdb_conn.execute(bounded).df()
    return {"sql_query": bounded, "row_count": len(df), "columns": list(df.columns), "rows": df.to_dict(orient="records")}
