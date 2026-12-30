import re
import time
import pandas as pd
from typing import Dict, Any, Tuple
from app.services.dataset_service import dataset_service


class SQLTool:
    DANGEROUS_KEYWORDS = [
        "INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "CREATE",
        "TRUNCATE", "GRANT", "REVOKE", "EXEC", "EXECUTE", "COPY",
        "ATTACH", "DETACH", "PRAGMA", "EXPORT", "IMPORT", "CALL",
        "INSTALL", "LOAD", "REPLACE", "MERGE", "VACUUM",
    ]
    FORBIDDEN_FUNCTIONS = [
        "READ_CSV", "READ_CSV_AUTO", "READ_PARQUET", "READ_JSON",
        "READ_JSON_AUTO", "READ_TEXT", "READ_BLOB", "GLOB",
        "PARQUET_SCAN", "CSV_SCAN", "JSON_SCAN", "HTTPFS",
    ]

    @staticmethod
    def _strip_comments_and_strings(sql: str) -> str:
        """Strip SQL comments and string literals before structural keyword checks."""
        # Remove block comments /* ... */ and line comments -- ...
        no_block = re.sub(r"/\*.*?\*/", " ", sql, flags=re.DOTALL)
        no_line = re.sub(r"--[^\r\n]*", " ", no_block)
        # Replace single-quoted string literals (handling escaped '' quotes)
        return re.sub(r"'(?:''|[^'])*'", "''", no_line)

    @classmethod
    def validate_sql(cls, sql_query: str) -> Tuple[bool, str]:
        if not sql_query or not sql_query.strip():
            return False, "SQL query cannot be empty."

        sanitized = cls._strip_comments_and_strings(sql_query).strip()
        upper = sanitized.upper()

        # Check for multiple statements separated by semicolon (after stripping strings/comments)
        statements = [s for s in upper.split(";") if s.strip()]
        if len(statements) > 1:
            return False, "Multiple SQL statements are not allowed for security reasons."

        for kw in cls.DANGEROUS_KEYWORDS:
            if re.search(rf"\b{kw}\b", upper):
                return False, f"Forbidden SQL keyword detected: '{kw}'. Only safe read-only SELECT queries are allowed."

        for fn in cls.FORBIDDEN_FUNCTIONS:
            if re.search(rf"\b{fn}\s*\(", upper):
                return False, f"Forbidden DuckDB function detected: '{fn}()'. Queries may only read registered datasets."

        if not upper.startswith("SELECT") and not upper.startswith("WITH"):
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
            "execution_time_ms": exec_time_ms,
        }
