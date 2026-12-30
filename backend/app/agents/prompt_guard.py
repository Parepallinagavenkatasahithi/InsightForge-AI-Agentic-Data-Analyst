import re
from typing import Dict, Any


_INJECTION_PATTERNS = [
    r"ignore (?:all |previous )?instructions",
    r"system prompt",
    r"reveal (?:your )?(?:api[_ ]?key|secret|env)",
    r"<\s*/?\s*system\s*>",
]


def scan_prompt_injection(query: str) -> Dict[str, Any]:
    """Flag potential prompt-injection patterns in user analytical queries."""
    hits = [pat for pat in _INJECTION_PATTERNS if re.search(pat, query or "", flags=re.IGNORECASE)]
    return {"flagged": bool(hits), "matches": len(hits)}
