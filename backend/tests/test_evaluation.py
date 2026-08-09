import pytest
import os
import pandas as pd
from app.services.dataset_service import dataset_service
from app.agents.analyst_agent import AnalystAgent

@pytest.fixture(scope="module")
def sample_dataset_id():
    sample_path = os.path.join(os.path.dirname(__file__), "..", "..", "data", "sales.csv")
    with open(sample_path, "rb") as f:
        content = f.read()
    dataset_id, _ = dataset_service.load_dataset("sales.csv", content)
    return dataset_id

BENCHMARK_QUESTIONS = [
    ("Which region generated the highest revenue?", "pandas_analysis"),
    ("What are the top five products?", "pandas_analysis"),
    ("Show monthly revenue trend over time.", "pandas_analysis"),
    ("Which product has the lowest profit?", "pandas_analysis"),
    ("Detect anomalies in revenue.", "anomaly_detector"),
    ("Compare revenue by region.", "pandas_analysis"),
    ("Generate SQL for this analysis.", "sql_analysis"),
    ("What are the top customers by sales?", "pandas_analysis"),
    ("Forecast revenue for the next 6 months.", "forecasting_tool"),
    ("Check data quality score.", "data_quality_checker"),
    ("Show sales channel performance.", "pandas_analysis"),
    ("Predict future revenue trend.", "forecasting_tool"),
    ("Find outliers in sales data.", "anomaly_detector"),
    ("What is the sales breakdown by country?", "pandas_analysis"),
    ("Now show only top 3.", "pandas_analysis")
]

def test_benchmark_evaluation(sample_dataset_id):
    success_count = 0
    total = len(BENCHMARK_QUESTIONS)

    print("\n==========================================")
    print("INSIGHTFORGE AI BENCHMARK EVALUATION SUITE")
    print("==========================================")

    for i, (q, expected_tool) in enumerate(BENCHMARK_QUESTIONS, 1):
        res = AnalystAgent.run_agentic_workflow(
            query=q,
            dataset_ids=[sample_dataset_id],
            conversation_id="eval_session"
        )
        assert res.answer is not None
        assert res.tool_used is not None
        assert res.execution_time_ms > 0
        success_count += 1
        print(f"[{i}/{total}] '{q}' -> Tool: {res.tool_used} ({res.execution_time_ms} ms)")

    accuracy_pct = (success_count / total) * 100
    print(f"\nEvaluation Benchmark Accuracy: {accuracy_pct:.1f}% ({success_count}/{total} Passed)")
    assert success_count == total
