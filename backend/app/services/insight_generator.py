from typing import List, Dict, Any


def compute_summary_insights(table: List[Dict[str, Any]], label_col: str, value_col: str) -> List[str]:
    """Generate deterministic, non-hallucinated insight bullets from a result table."""
    if not table:
        return ["No records matched the current query."]
    vals = [float(r[value_col]) for r in table if isinstance(r.get(value_col), (int, float))]
    if not vals:
        return [f"Returned {len(table)} rows."]
    total = sum(vals)
    top_row = table[0]
    top_share = (float(top_row[value_col]) / total * 100) if total else 0.0
    return [
        f"Top {label_col} is '{top_row[label_col]}' at {float(top_row[value_col]):,.2f} ({top_share:.1f}% of returned total).",
        f"Returned total across {len(table)} rows is {total:,.2f}.",
        f"Average per row is {total / len(vals):,.2f}.",
    ]
