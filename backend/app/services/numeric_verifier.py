import re
from typing import Dict, Any, List


_NUM_RE = re.compile(r"\b\d+(?:,\d{3})*(?:\.\d+)?\b")


def _extract_numbers(text: str) -> set[str]:
    return {m.replace(",", "") for m in _NUM_RE.findall(text)}


def verify_numeric_grounding(answer: str, evidence: Any) -> Dict[str, Any]:
    """Verify every numeric literal in an LLM answer appears in computed data evidence."""
    ans_nums = _extract_numbers(answer)
    if not ans_nums:
        return {"grounded": True, "checked_numbers": [], "unverified_numbers": []}
    ev_nums = _extract_numbers(str(evidence))
    unverified: List[str] = sorted(ans_nums - ev_nums)
    return {
        "grounded": len(unverified) == 0,
        "checked_numbers": sorted(ans_nums),
        "unverified_numbers": unverified,
    }
