from typing import Dict, Any
from app.services.dataset_service import dataset_service
from app.tools.sql_tool import SQLTool


def explain_sql(sql_query: str) -> Dict[str, Any]:
    ok, msg = SQLTool.validate_sql(sql_query)
    if not ok:
        raise ValueError(msg)
    df = dataset_service.duckdb_conn.execute(f"EXPLAIN {sql_query}").df()
    plan_text = "\n".join(str(v) for v in df.iloc[:, -1].tolist())
    return {"sql_query": sql_query, "plan": plan_text}
