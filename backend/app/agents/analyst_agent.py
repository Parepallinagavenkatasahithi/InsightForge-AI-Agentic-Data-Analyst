import time
from typing import List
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
        conversation_id: str = "default",
    ) -> AnalysisResponse:
        start_time = time.time()
        status_steps = ["Analyzing dataset schema and user intent..."]

        if not dataset_ids:
            raise ValueError("No dataset specified for analysis.")

        main_dataset_id = dataset_ids[0]
        df = dataset_service.get_dataset(main_dataset_id)
        meta = dataset_service.get_metadata(main_dataset_id)
        if df is None or meta is None:
            raise ValueError(f"Dataset ID '{main_dataset_id}' not found.")

        if len(dataset_ids) > 1:
            status_steps.append("Multi-file context detected: checking relationships...")
            second_dataset_id = dataset_ids[1]
            second_meta = dataset_service.get_metadata(second_dataset_id)
            if second_meta is not None:
                pair = {meta["filename"], second_meta["filename"]}
                matching = [
                    s for s in dataset_service.infer_joins()
                    if {s.left_dataset, s.right_dataset} == pair
                ]
                if matching:
                    sug = matching[0]
                    status_steps.append(
                        f"Auto-joining {sug.left_dataset} and {sug.right_dataset} on key '{sug.left_column}'..."
                    )
                    try:
                        df = dataset_service.join_datasets(main_dataset_id, second_dataset_id, sug.left_column)
                    except Exception as e:
                        status_steps.append(f"Join skipped: {e}")
                else:
                    status_steps.append("No matching join key found for the selected dataset pair.")

        status_steps.append("Selecting optimal analysis tool and plan...")
        plan = planner.plan_query(query, df, conversation_id=conversation_id)

        status_steps.append(f"Running deterministic computation via tool '{plan.tool_name}'...")
        tool_result = ToolRouter.execute_plan(
            plan=plan,
            df=df,
            dataset_id=main_dataset_id,
            filename=meta["filename"],
        )

        status_steps.append("Generating visualization and business insights...")
        llm = get_llm_provider()
        summary = llm.summarize_results(
            query=query,
            data_evidence=tool_result["data_evidence"],
            tool_used=tool_result["tool_used"],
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
            status_steps=status_steps,
        )
