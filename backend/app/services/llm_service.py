import json
import httpx
from typing import Dict, Any, List, Optional
from app.config import settings

class LLMProvider:
    def generate_json(self, prompt: str, system_prompt: str) -> Dict[str, Any]:
        raise NotImplementedError

    def summarize_results(self, query: str, data_evidence: Any, tool_used: str) -> Dict[str, Any]:
        raise NotImplementedError

class OpenAIProvider(LLMProvider):
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
        self.url = "https://api.openai.com/v1/chat/completions"

    def generate_json(self, prompt: str, system_prompt: str) -> Dict[str, Any]:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            "response_format": {"type": "json_object"},
            "temperature": 0.1
        }
        try:
            with httpx.Client(timeout=30.0) as client:
                response = client.post(self.url, json=payload, headers=headers)
                response.raise_for_status()
                res_data = response.json()
                content = res_data["choices"][0]["message"]["content"]
                return json.loads(content)
        except Exception as e:
            print(f"OpenAI API call failed, falling back to RuleBasedAnalyst: {e}")
            return RuleBasedAnalyst().generate_json(prompt, system_prompt)

    def summarize_results(self, query: str, data_evidence: Any, tool_used: str) -> Dict[str, Any]:
        system_prompt = (
            "You are InsightForge AI, an expert senior data analyst. "
            "Examine the user query and computed data evidence from code execution. "
            "Synthesize a clear, concise natural language answer and 2-3 key business insights. "
            "NEVER invent or fabricate numbers. Base every number strictly on the provided evidence. "
            "Return JSON format with keys: 'answer' (string) and 'insights' (list of strings)."
        )
        prompt = f"Query: {query}\nTool Used: {tool_used}\nComputed Data Evidence: {json.dumps(data_evidence, default=str)}"
        return self.generate_json(prompt, system_prompt)

class RuleBasedAnalyst(LLMProvider):
    """Fallback planner & synthesizer that functions without external API keys."""

    def generate_json(self, prompt: str, system_prompt: str) -> Dict[str, Any]:
        # Fallback heuristic parser
        return {
            "plan": "Rule-based analysis execution",
            "tool": "pandas_analysis"
        }

    def summarize_results(self, query: str, data_evidence: Any, tool_used: str) -> Dict[str, Any]:
        if not data_evidence:
            return {
                "answer": "No data evidence found for the query.",
                "insights": ["Ensure column names and filter parameters match the dataset."]
            }

        table = data_evidence.get("result_table", [])
        explanation = data_evidence.get("explanation", "")

        if table and len(table) > 0:
            first_row = table[0]
            col_keys = list(first_row.keys())
            if len(col_keys) >= 2:
                label_col, val_col = col_keys[0], col_keys[1]
                val = first_row[val_col]
                label = first_row[label_col]
                formatted_val = f"${val:,.2f}" if isinstance(val, (int, float)) and val > 100 else f"{val}"
                answer = f"Based on computed data, '{label}' yielded the highest result for {val_col} ({formatted_val})."
            else:
                answer = explanation or f"Successfully computed results for query '{query}'."

            insights = [
                f"Top record: {first_row}",
                f"Total returned rows in result: {len(table)}.",
                f"Executed via {tool_used} engine."
            ]
        else:
            answer = explanation or f"Executed analysis for '{query}' successfully."
            insights = ["Data query executed clean with 0 issues."]

        return {
            "answer": answer,
            "insights": insights
        }

def get_llm_provider() -> LLMProvider:
    if settings.OPENAI_API_KEY and len(settings.OPENAI_API_KEY) > 10:
        return OpenAIProvider(settings.OPENAI_API_KEY, settings.OPENAI_MODEL)
    return RuleBasedAnalyst()
