from unittest.mock import patch
from app.services.llm_service import OpenAIProvider, RuleBasedAnalyst


def test_rule_based_analyst_empty_evidence():
    res = RuleBasedAnalyst().summarize_results("test?", {}, "pandas_analysis")
    assert "No data evidence" in res["answer"]


def test_openai_provider_falls_back_gracefully_on_error():
    provider = OpenAIProvider(api_key="sk-test-invalid-key", model="gpt-4o-mini")
    with patch("httpx.Client.post", side_effect=RuntimeError("network down")):
        res = provider.generate_json("hi", "sys")
        assert res["tool"] == "pandas_analysis"
