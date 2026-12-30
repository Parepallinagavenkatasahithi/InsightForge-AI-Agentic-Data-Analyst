from typing import List
import pandas as pd


def suggest_questions(df: pd.DataFrame) -> List[str]:
    """Generate schema-aware starter analytical questions for any CSV dataset."""
    num_cols = df.select_dtypes(include=["number"]).columns.tolist()
    cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
    date_cols = [c for c in df.columns if "date" in c.lower() or "time" in c.lower()]
    suggestions: List[str] = ["Check data quality score."]
    if num_cols and cat_cols:
        suggestions.append(f"Which {cat_cols[0]} has the highest total {num_cols[0]}?")
        suggestions.append(f"Compare {num_cols[0]} across {cat_cols[0]} categories.")
    if num_cols:
        suggestions.append(f"Detect anomalies in {num_cols[0]}.")
    if num_cols and date_cols:
        suggestions.append(f"Show monthly {num_cols[0]} trend over {date_cols[0]}.")
        suggestions.append(f"Forecast {num_cols[0]} for the next 6 months.")
    suggestions.append("Generate SQL for this analysis.")
    return suggestions[:8]
