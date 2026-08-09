import time
import re
import duckdb
import pandas as pd
from typing import Dict, Any, Tuple
from app.services.dataset_service import dataset_service

class SQLTool:
    DANGEROUS_KEYWORDS = [
        "INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "CREATE", 
        "TRUNCATE", "GRANT", "REVOKE", "EXEC", "EXECUTE", "COPY",
        "ATTACH", "DETACH", "PRAGMA", "EXPORT", "IMPORT"
    ]

    @classmethod
    def validate_sql(cls, sql_query: str) -> Tuple[bool, str]:
        clean_query = sql_query.strip().upper()

        # Check for multiple statements separated by semicolon
        statements = [s for s in clean_query.split(';') if s.strip()]
        if len(statements) > 1:
            return False, "Multiple SQL statements are not allowed for security reasons."

        for kw in cls.DANGEROUS_KEYWORDS:
            # Word boundary regex check
            pattern = r'\b' + kw + r'\b'
            if re.search(pattern, clean_query):
                return False, f"Forbidden SQL keyword detected: '{kw}'. Only safe read-only SELECT queries are allowed."

        if not clean_query.startswith("SELECT") and not clean_query.startswith("WITH"):
            return False, "SQL query must begin with SELECT or WITH statement."

        return True, "Valid SQL query"

    @classmethod
    def execute_sql(cls, sql_query: str) -> Dict[str, Any]:
        start_time = time.time()

        is_valid, msg = cls.validate_sql(sql_query)
        if not is_valid:
            raise ValueError(msg)

        try:
            res_df = dataset_service.duckdb_conn.execute(sql_query).df()
        except Exception as e:
            raise ValueError(f"DuckDB SQL Execution Error: {str(e)}")

        exec_time_ms = round((time.time() - start_time) * 1000, 2)

        records = res_df.to_dict(orient="records")
        clean_records = []
        for r in records:
            clean_r = {}
            for k, v in r.items():
                if isinstance(v, (pd.Timestamp, str)):
                    clean_r[k] = str(v)
                elif isinstance(v, float):
                    clean_r[k] = round(v, 2) if not pd.isna(v) else 0.0
                else:
                    clean_r[k] = v
            clean_records.append(clean_r)

        return {
            "sql_query": sql_query,
            "result_table": clean_records,
            "columns": list(res_df.columns),
            "row_count": len(res_df),
            "execution_time_ms": exec_time_ms
        }
