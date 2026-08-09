import time
import pandas as pd
from typing import Dict, Any, Optional
from app.agents.planner import AnalysisPlan
from app.tools.pandas_tool import PandasTool
from app.tools.sql_tool import SQLTool
from app.tools.visualization_tool import VisualizationTool
from app.tools.anomaly_tool import AnomalyTool
from app.tools.forecasting_tool import ForecastingTool
from app.services.profiling_service import profiling_service

class ToolRouter:
    @classmethod
    def execute_plan(
        cls,
        plan: AnalysisPlan,
        df: pd.DataFrame,
        dataset_id: str,
        filename: str
    ) -> Dict[str, Any]:
        tool_name = plan.tool_name
        params = plan.params
        data_evidence = {}
        visualization = None
        generated_code = None
        sql_query = None

        if tool_name == "pandas_analysis":
            res = PandasTool.run_analysis(df, **params)
            data_evidence = res
            generated_code = res.get("generated_code")

            # Create Chart
            table = res.get("result_table", [])
            if table and len(table) > 0:
                res_df = pd.DataFrame(table)
                x_col = res_df.columns[0]
                y_col = res_df.columns[1] if len(res_df.columns) > 1 else x_col
                visualization = VisualizationTool.create_chart(
                    res_df,
                    chart_type=plan.chart_type,
                    x_axis=x_col,
                    y_axis=y_col,
                    title=f"{plan.intent_summary}: {y_col} by {x_col}"
                )

        elif tool_name == "sql_analysis":
            raw_sql = params.get("sql_query")
            # Replace placeholder table name with registered duckdb table name
            safe_table_name = filename.rsplit('.', 1)[0].replace(' ', '_').replace('-', '_').lower()
            sql_query = raw_sql.replace("df_table", safe_table_name)
            res = SQLTool.execute_sql(sql_query)
            data_evidence = res

            table = res.get("result_table", [])
            if table and len(table) > 0:
                res_df = pd.DataFrame(table)
                x_col = res_df.columns[0]
                y_col = res_df.columns[1] if len(res_df.columns) > 1 else x_col
                visualization = VisualizationTool.create_chart(
                    res_df,
                    chart_type=plan.chart_type,
                    x_axis=x_col,
                    y_axis=y_col,
                    title=f"SQL Query Result: {y_col} by {x_col}"
                )

        elif tool_name == "anomaly_detector":
            res = AnomalyTool.detect_anomalies(df, dataset_id, **params)
            anom_dict = res.model_dump()
            data_evidence = {
                "total_anomalies": res.total_anomalies,
                "anomalies": anom_dict["anomalies"]
            }
            # Visual box plot
            col = params.get("column_name") or df.select_dtypes(include=['number']).columns[0]
            visualization = VisualizationTool.create_chart(
                df,
                chart_type="box",
                x_axis=col,
                title=f"Anomaly Box Plot Distribution: {col}"
            )

        elif tool_name == "forecasting_tool":
            res = ForecastingTool.forecast(df, **params)
            data_evidence = {
                "historical_summary": res["historical"][-5:],
                "forecast_summary": res["forecast"],
                "insights": res["insights"]
            }
            visualization = res["visualization"]

        elif tool_name == "data_quality_checker":
            profile = profiling_service.profile_dataset(dataset_id, filename, df)
            data_evidence = profile.model_dump()
            # Quality issue breakdown chart
            issues_df = pd.DataFrame([
                {"severity": issue.severity, "count": 1}
                for issue in profile.quality_issues
            ])
            if not issues_df.empty:
                agg_issues = issues_df.groupby("severity")["count"].sum().reset_index()
                visualization = VisualizationTool.create_chart(
                    agg_issues,
                    chart_type="bar",
                    x_axis="severity",
                    y_axis="count",
                    title="Data Quality Issues by Severity"
                )

        return {
            "tool_used": tool_name,
            "data_evidence": data_evidence,
            "visualization": visualization,
            "generated_code": generated_code,
            "sql_query": sql_query
        }
