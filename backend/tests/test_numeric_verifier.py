from app.services.numeric_verifier import verify_numeric_grounding


def test_numeric_verifier_flags_fabricated_number():
    ev = {"result_table": [{"region": "North", "revenue": 12500}]}
    ok = verify_numeric_grounding("North generated 12,500 in revenue.", ev)
    assert ok["grounded"] is True
    bad = verify_numeric_grounding("North generated 99,999 in revenue.", ev)
    assert bad["grounded"] is False
    assert "99999" in bad["unverified_numbers"]
