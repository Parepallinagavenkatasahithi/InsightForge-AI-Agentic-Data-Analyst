import time
import pandas as pd
from typing import Dict, Any, List
from app.schemas.analysis import AnalysisResponse
from app.services.dataset_service import dataset_service
from app.services.llm_service import get_llm_provider
from app.agents.planner import planner
from app.agents.tool_router import ToolRouter

class AnalystAgent:
    @classmethod
    def run_agentic_workflow(
        cls,
        query: str,
        dataset_ids: List[str],
        conversation_id: str = "default"
    ) -> AnalysisResponse:
        start_time = time.time()
        status_steps = []

        status_steps.append("Analyzing dataset schema and user intent...")
        if not dataset_ids:
            raise ValueError("No dataset specified for analysis.")

        # Primary dataset
        main_dataset_id = dataset_ids[0]
        df = dataset_service.get_dataset(main_dataset_id)
        meta = dataset_service.get_metadata(main_dataset_id)
        if df is None or meta is None:
            raise ValueError(f"Dataset ID '{main_dataset_id}' not found.")

        # Multi-dataset check / auto-join
        if len(dataset_ids) > 1:
            status_steps.append("Multi-file context detected: checking relationships...")
            second_dataset_id = dataset_ids[1]
            suggestions = dataset_service.infer_joins()
            if suggestions:
                sug = suggestions[0]
                status_steps.append(f"Auto-joining {sug.left_dataset} and {sug.right_dataset} on key '{sug.left_column}'...")
                try:
                    df = dataset_service.join_datasets(main_dataset_id, second_dataset_id, sug.left_column)
                except Exception as e:
                    print(f"Join warning: {e}")

        # 1. Intent Detection & Planning
        status_steps.append("Selecting optimal analysis tool and plan...")
        plan = planner.plan_query(query, df, conversation_id=conversation_id)

        # 2. Tool Execution
        status_steps.append(f"Running deterministic computation via tool '{plan.tool_name}'...")
        tool_result = ToolRouter.execute_plan(
            plan=plan,
            df=df,
            dataset_id=main_dataset_id,
            filename=meta["filename"]
        )

        # 3. LLM Explanation Synthesis (Strictly based on computed evidence)
        status_steps.append("Generating visualization and business insights...")
        llm = get_llm_provider()
        summary = llm.summarize_results(
            query=query,
            data_evidence=tool_result["data_evidence"],
            tool_used=tool_result["tool_used"]
        )

        exec_time_ms = round((time.time() - start_time) * 1000, 2)
        status_steps.append(f"Completed analysis in {exec_time_ms} ms.")

        return AnalysisResponse(
            answer=summary.get("answer", "Analysis completed."),
            insights=summary.get("insights", []),
            visualization=tool_result.get("visualization"),
            generated_code=tool_result.get("generated_code"),
            data_evidence=tool_result.get("data_evidence"),
            tool_used=tool_result.get("tool_used"),
            execution_time_ms=exec_time_ms,
            sql_query=tool_result.get("sql_query"),
            status_steps=status_steps
        )
