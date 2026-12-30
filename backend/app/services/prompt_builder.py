from typing import Dict, Any


def build_grounded_prompt(query: str, evidence: Dict[str, Any], max_rows: int = 20) -> str:
    """Build a bounded, evidence-first prompt payload for LLM synthesis."""
    table = evidence.get("result_table", []) if isinstance(evidence, dict) else []
    trimmed = dict(evidence) if isinstance(evidence, dict) else {"value": evidence}
    if isinstance(table, list) and len(table) > max_rows:
        trimmed["result_table"] = table[:max_rows]
        trimmed["truncated_rows"] = len(table) - max_rows
    return (
        f"User Query: {query}\n"
        f"Rules: Cite ONLY numbers present in Evidence.\n"
        f"Evidence: {trimmed}"
    )
