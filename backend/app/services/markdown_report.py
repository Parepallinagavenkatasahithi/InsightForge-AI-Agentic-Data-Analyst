from typing import Dict, Any, List


def generate_markdown_report(dataset_filename: str, query: str, response_dict: Dict[str, Any]) -> str:
    """Render an analysis result as clean, portable Markdown."""
    answer = response_dict.get("answer", "")
    insights: List[str] = response_dict.get("insights", []) or []
    tool_used = response_dict.get("tool_used", "unknown")
    exec_ms = response_dict.get("execution_time_ms", 0)
    code = response_dict.get("generated_code") or response_dict.get("sql_query") or ""
    bullets = "\n".join(f"- {ins}" for ins in insights) or "- No additional insights."
    code_block = f"\n## Generated Code\n\n```\n{code}\n```\n" if code else ""
    return (
        f"# InsightForge AI — Analysis Report\n\n"
        f"- **Dataset:** `{dataset_filename}`\n"
        f"- **Tool:** `{tool_used}`\n"
        f"- **Execution Time:** {exec_ms} ms\n\n"
        f"## Query\n\n> {query}\n\n"
        f"## Executive Answer\n\n{answer}\n\n"
        f"## Key Insights\n\n{bullets}\n"
        f"{code_block}"
    )
