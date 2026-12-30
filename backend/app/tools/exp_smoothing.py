from typing import Dict, Any, List


def simple_exponential_smoothing(values: List[float], alpha: float = 0.3, periods: int = 3) -> Dict[str, Any]:
    """Compute SES fitted values and multi-step flat forecast."""
    if not values:
        raise ValueError("values cannot be empty.")
    if not (0.0 < alpha <= 1.0):
        raise ValueError("alpha must be in (0, 1].")
    level = float(values[0])
    fitted = [round(level, 3)]
    for v in values[1:]:
        level = alpha * float(v) + (1.0 - alpha) * level
        fitted.append(round(level, 3))
    return {"alpha": alpha, "fitted": fitted, "forecast": [round(level, 3)] * periods}
