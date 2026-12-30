import re
from copy import deepcopy
from typing import Dict, Any, Optional
import pandas as pd


class AnalysisPlan:
    def __init__(
        self,
        tool_name: str,
        params: Dict[str, Any],
        intent_summary: str,
        chart_type: str = "bar",
    ):
        self.tool_name = tool_name
        self.params = params
        self.intent_summary = intent_summary
        self.chart_type = chart_type


class QueryPlanner:
    def __init__(self):
        self.memory: Dict[str, Dict[str, Any]] = {}

    def plan_query(
        self,
        query: str,
        df: pd.DataFrame,
        conversation_id: str = "default",
    ) -> AnalysisPlan:
        q_lower = query.lower().strip()
        last_context = self.memory.get(conversation_id)

        if last_context and any(k in q_lower for k in ("top", "only", "limit", "filter")):
            limit_match = re.search(r"\b(?:top|only|limit)\s*(\d+)\b", q_lower)
            if limit_match:
                new_limit = max(1, int(limit_match.group(1)))
                prev_plan: AnalysisPlan = deepcopy(last_context["plan"])
                prev_plan.params["limit"] = new_limit
                prev_plan.intent_summary = f"Refined previous query to show top {new_limit} records."
                self.memory[conversation_id] = {"query": query, "plan": prev_plan}
                return prev_plan

        col_map = {c.lower(): c for c in df.columns}
        num_cols = df.select_dtypes(include=["number"]).columns.tolist()
        cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

        region_col = col_map.get("region") or col_map.get("country")
        revenue_col = (
            col_map.get("revenue")
            or col_map.get("sales")
            or col_map.get("total_amount")
            or col_map.get("amount")
        )
        profit_col = col_map.get("profit")
        date_col = next((c for c in df.columns if "date" in c.lower() or "time" in c.lower()), None)
        product_col = (
            col_map.get("product")
            or col_map.get("product_name")
            or col_map.get("product_id")
            or col_map.get("category")
        )
        customer_col = col_map.get("customer_name") or col_map.get("customer_id") or col_map.get("customer")
        first_num: Optional[str] = num_cols[0] if num_cols else None
        first_cat: Optional[str] = cat_cols[0] if cat_cols else (df.columns[0] if len(df.columns) > 0 else None)

        if any(k in q_lower for k in ("anomaly", "anomalies", "outlier", "suspicious")):
            plan = AnalysisPlan(
                tool_name="anomaly_detector",
                params={"method": "iqr", "column_name": revenue_col or first_num},
                intent_summary="Anomaly Detection Audit",
                chart_type="box",
            )
        elif any(k in q_lower for k in ("forecast", "predict", "future trend")):
            if not (revenue_col or first_num) or not date_col:
                plan = AnalysisPlan(
                    tool_name="data_quality_checker",
                    params={},
                    intent_summary="Dataset missing numeric or date columns required for forecasting",
                    chart_type="bar",
                )
            else:
                plan = AnalysisPlan(
                    tool_name="forecasting_tool",
                    params={
                        "target_column": revenue_col or first_num,
                        "date_column": date_col,
                        "periods": 6,
                    },
                    intent_summary="Time-Series Future Trend Forecasting",
                    chart_type="line",
                )
        elif any(k in q_lower for k in ("quality", "missing", "cleanliness")):
            plan = AnalysisPlan(
                tool_name="data_quality_checker",
                params={},
                intent_summary="Data Quality & Integrity Assessment",
                chart_type="bar",
            )
        elif "sql" in q_lower or ("query" in q_lower and "generate" in q_lower):
            grp = region_col or product_col or first_cat or "category"
            val = revenue_col or first_num or "revenue"
            generated_sql = (
                f"SELECT {grp}, SUM({val}) AS total_{val} FROM df_table "
                f"GROUP BY {grp} ORDER BY total_{val} DESC LIMIT 5"
            )
            plan = AnalysisPlan(
                tool_name="sql_analysis",
                params={"sql_query": generated_sql},
                intent_summary="Safe SQL Aggregation Analysis",
                chart_type="bar",
            )
        elif any(k in q_lower for k in ("trend", "monthly", "over time", "date")):
            plan = AnalysisPlan(
                tool_name="pandas_analysis",
                params={
                    "operation": "groupby",
                    "group_by": [date_col] if date_col else ([first_cat] if first_cat else []),
                    "agg_col": revenue_col or first_num or "revenue",
                    "agg_func": "sum",
                    "ascending": True,
                    "limit": 50,
                },
                intent_summary="Monthly & Historical Sales Trend Analysis",
                chart_type="line",
            )
        elif "region" in q_lower or "country" in q_lower:
            plan = AnalysisPlan(
                tool_name="pandas_analysis",
                params={
                    "operation": "groupby",
                    "group_by": [region_col] if region_col else ([first_cat] if first_cat else []),
                    "agg_col": revenue_col or first_num or "revenue",
                    "agg_func": "sum",
                    "ascending": False,
                    "limit": 10,
                },
                intent_summary="Regional Revenue & Performance Comparison",
                chart_type="bar",
            )
        elif any(k in q_lower for k in ("product", "category", "item")):
            plan = AnalysisPlan(
                tool_name="pandas_analysis",
                params={
                    "operation": "groupby",
                    "group_by": [product_col] if product_col else ([first_cat] if first_cat else []),
                    "agg_col": profit_col if "profit" in q_lower else (revenue_col or first_num or "revenue"),
                    "agg_func": "sum",
                    "ascending": "lowest" in q_lower or "underperforming" in q_lower,
                    "limit": 5,
                },
                intent_summary="Product Breakdown & Ranking Analysis",
                chart_type="bar",
            )
        elif "customer" in q_lower or "client" in q_lower:
            plan = AnalysisPlan(
                tool_name="pandas_analysis",
                params={
                    "operation": "groupby",
                    "group_by": [customer_col] if customer_col else ([first_cat] if first_cat else []),
                    "agg_col": revenue_col or first_num or "revenue",
                    "agg_func": "sum",
                    "ascending": False,
                    "limit": 5,
                },
                intent_summary="Top Customers Ranking Analysis",
                chart_type="bar",
            )
        else:
            group_by_col = first_cat
            agg_col_target = first_num or (df.columns[1] if len(df.columns) > 1 else first_cat)
            plan = AnalysisPlan(
                tool_name="pandas_analysis",
                params={
                    "operation": "groupby" if group_by_col and agg_col_target else "summary_stats",
                    "group_by": [group_by_col] if group_by_col else [],
                    "agg_col": agg_col_target,
                    "agg_func": "sum",
                    "ascending": False,
                    "limit": 10,
                },
                intent_summary=f"Automated Aggregation of {agg_col_target} by {group_by_col}",
                chart_type="bar",
            )

        self.memory[conversation_id] = {"query": query, "plan": plan}
        return deepcopy(plan)


planner = QueryPlanner()
