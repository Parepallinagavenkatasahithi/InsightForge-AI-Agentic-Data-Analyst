from app.services.prompt_builder import build_grounded_prompt


def test_prompt_builder_truncates_large_tables():
    ev = {"result_table": [{"i": i} for i in range(50)]}
    prompt = build_grounded_prompt("Top items?", ev, max_rows=5)
    assert "truncated_rows': 45" in prompt
