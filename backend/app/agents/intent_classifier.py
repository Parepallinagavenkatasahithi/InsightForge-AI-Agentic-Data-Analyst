from typing import Dict, Any, List


def classify_intent(query: str) -> Dict[str, Any]:
    """Classify an analytical query into a normalized intent with confidence."""
    q = (query or "").lower().strip()
    rules: List[tuple[str, tuple[str, ...], float]] = [
        ("anomaly_detection", ("anomaly", "anomalies", "outlier", "spike", "suspicious"), 0.92),
        ("forecasting", ("forecast", "predict", "projection", "next 6", "future"), 0.90),
        ("data_quality", ("quality", "missing", "null", "duplicate", "clean"), 0.88),
        ("sql_query", ("sql", "select ", "duckdb"), 0.90),
        ("trend_analysis", ("trend", "monthly", "over time", "growth", "seasonality"), 0.85),
        ("comparison", ("compare", "versus", "vs", "breakdown", "by region"), 0.80),
        ("ranking", ("top ", "bottom ", "highest", "lowest", "best", "worst"), 0.82),
    ]
    for intent, keywords, conf in rules:
        if any(k in q for k in keywords):
            return {"intent": intent, "confidence": conf}
    return {"intent": "summary_aggregation", "confidence": 0.55}
