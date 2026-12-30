import pandas as pd
from typing import Dict, List


def detect_pii_columns(df: pd.DataFrame) -> List[Dict[str, str]]:
    """Flag columns likely containing PII based on header names and regex sampling."""
    header_rules = {
        "email": ("email", "e_mail", "mail"),
        "phone": ("phone", "mobile", "tel", "cell"),
        "ssn": ("ssn", "social_security", "tax_id"),
        "card": ("credit_card", "card_number", "cc_num"),
    }
    findings: List[Dict[str, str]] = []
    for col in df.columns:
        low = col.lower()
        matched = next((kind for kind, kws in header_rules.items() if any(k in low for k in kws)), None)
        if matched:
            findings.append({"column": col, "pii_type": matched, "source": "header"})
            continue
        sample = df[col].dropna().astype(str).head(25)
        if len(sample) > 0 and sample.str.contains(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", regex=True).mean() >= 0.6:
            findings.append({"column": col, "pii_type": "email", "source": "value_pattern"})
    return findings
