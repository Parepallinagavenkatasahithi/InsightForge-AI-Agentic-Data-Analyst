from difflib import get_close_matches
from typing import List, Optional


def resolve_column(query_term: str, columns: List[str], cutoff: float = 0.6) -> Optional[str]:
    """Match a user term to a DataFrame column case-insensitively with fuzzy fallback."""
    if not query_term or not columns:
        return None
    norm = query_term.strip().lower().replace(" ", "_")
    exact = {c.lower(): c for c in columns}
    if norm in exact:
        return exact[norm]
    matches = get_close_matches(norm, list(exact.keys()), n=1, cutoff=cutoff)
    return exact[matches[0]] if matches else None
