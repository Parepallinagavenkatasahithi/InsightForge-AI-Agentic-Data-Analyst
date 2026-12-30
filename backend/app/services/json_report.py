import json
from typing import Dict, Any


def generate_json_report(dataset_filename: str, query: str, response_dict: Dict[str, Any]) -> str:
    payload = {
        "report_version": "1.0",
        "dataset": dataset_filename,
        "query": query,
        "tool_used": response_dict.get("tool_used"),
        "execution_time_ms": response_dict.get("execution_time_ms"),
        "answer": response_dict.get("answer"),
        "insights": response_dict.get("insights", []),
        "generated_code": response_dict.get("generated_code") or response_dict.get("sql_query"),
    }
    return json.dumps(payload, indent=2, default=str)
