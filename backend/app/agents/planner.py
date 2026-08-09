import re
from typing import Dict, Any, List, Optional
import pandas as pd

class AnalysisPlan:
    def __init__(
        self,
        tool_name: str,
        params: Dict[str, Any],
        intent_summary: str,
        chart_type: str = "bar"
    ):
        self.tool_name = tool_name
        self.params = params
        self.intent_summary = intent_summary
        self.chart_type = chart_type

class QueryPlanner:
    def __init__(self):
        # Conversation state memory map: conversation_id -> last_plan
        self.memory: Dict[str, Dict[str, Any]] = {}

    def plan_query(
        self,
        query: str,
        df: pd.DataFrame,
        conversation_id: str = "default"
    ) -> AnalysisPlan:
        q_lower = query.lower().strip()
        last_context = self.memory.get(conversation_id)

        # Contextual follow-up check ("now show top 3", "only top 5", etc.)
        if last_context and ("top" in q_lower or "only" in q_lower or "limit" in q_lower or "filter" in q_lower):
            limit_match = re.search(r'\b(?:top|only|limit)\s*(\d+)\b', q_lower)
            if limit_match:
                new_limit = int(limit_match.group(1))
                prev_plan = last_context["plan"]
                prev_plan.params["limit"] = new_limit
                prev_plan.intent_summary = f"Refined previous query to show top {new_limit} records."
                return prev_plan

        # Column resolution helper
        cols = [c.lower() for c in df.columns]
        col_map = {c.lower(): c for c in df.columns}

        region_col = col_map.get('region') or col_map.get('country')
        revenue_col = col_map.get('revenue') or col_map.get('sales') or col_map.get('total_amount') or col_map.get('amount')
        profit_col = col_map.get('profit')
        date_col = next((c for c in df.columns if 'date' in c.lower() or 'time' in c.lower()), None)
        product_col = col_map.get('product') or col_map.get('product_name') or col_map.get('product_id') or col_map.get('category')
        customer_col = col_map.get('customer_name') or col_map.get('customer_id') or col_map.get('customer')

        # 1. ANOMALY DETECTION INTENT
        if 'anomaly' in q_lower or 'anomalies' in q_lower or 'outlier' in q_lower or 'suspicious' in q_lower:
            plan = AnalysisPlan(
                tool_name="anomaly_detector",
                params={"method": "iqr", "column_name": revenue_col or (df.select_dtypes(include=['number']).columns[0] if len(df.select_dtypes(include=['number']).columns) > 0 else None)},
                intent_summary="Anomaly Detection Audit",
                chart_type="box"
            )

        # 2. FORECASTING INTENT
        elif 'forecast' in q_lower or 'predict' in q_lower or 'future trend' in q_lower:
            plan = AnalysisPlan(
                tool_name="forecasting_tool",
                params={
                    "target_column": revenue_col or df.select_dtypes(include=['number']).columns[0],
                    "date_column": date_col or "order_date",
                    "periods": 6
                },
                intent_summary="Time-Series Future Trend Forecasting",
                chart_type="line"
            )

        # 3. DATA QUALITY INTENT
        elif 'quality' in q_lower or 'missing' in q_lower or 'cleanliness' in q_lower:
            plan = AnalysisPlan(
                tool_name="data_quality_checker",
                params={},
                intent_summary="Data Quality & Integrity Assessment",
                chart_type="bar"
            )

        # 4. SQL INTENT
        elif 'sql' in q_lower or 'query' in q_lower and 'generate' in q_lower:
            table_name = "df_table"
            grp = region_col or product_col or "category"
            val = revenue_col or "revenue"
            generated_sql = f"SELECT {grp}, SUM({val}) AS total_{val} FROM {table_name} GROUP BY {grp} ORDER BY total_{val} DESC LIMIT 5"
            plan = AnalysisPlan(
                tool_name="sql_analysis",
                params={"sql_query": generated_sql},
                intent_summary="Safe SQL Aggregation Analysis",
                chart_type="bar"
            )

        # 5. TIME-SERIES / MONTHLY TREND INTENT
        elif 'trend' in q_lower or 'monthly' in q_lower or 'over time' in q_lower or 'date' in q_lower:
            plan = AnalysisPlan(
                tool_name="pandas_analysis",
                params={
                    "operation": "groupby",
                    "group_by": [date_col] if date_col else ["order_date"],
                    "agg_col": revenue_col or "revenue",
                    "agg_func": "sum",
                    "ascending": True,
                    "limit": 50
                },
                intent_summary="Monthly & Historical Sales Trend Analysis",
                chart_type="line"
            )

        # 6. REGION / COUNTRY HIGHEST REVENUE
        elif 'region' in q_lower or 'country' in q_lower:
            plan = AnalysisPlan(
                tool_name="pandas_analysis",
                params={
                    "operation": "groupby",
                    "group_by": [region_col] if region_col else ["region"],
                    "agg_col": revenue_col or "revenue",
                    "agg_func": "sum",
                    "ascending": False,
                    "limit": 10
                },
                intent_summary="Regional Revenue & Performance Comparison",
                chart_type="bar"
            )

        # 7. PRODUCT PERFORMANCE
        elif 'product' in q_lower or 'category' in q_lower or 'item' in q_lower:
            plan = AnalysisPlan(
                tool_name="pandas_analysis",
                params={
                    "operation": "groupby",
                    "group_by": [product_col] if product_col else ["product_id"],
                    "agg_col": profit_col if 'profit' in q_lower else (revenue_col or "revenue"),
                    "agg_func": "sum",
                    "ascending": False if 'lowest' not in q_lower and 'underperforming' not in q_lower else True,
                    "limit": 5
                },
                intent_summary="Product Breakdown & Ranking Analysis",
                chart_type="bar"
            )

        # 8. CUSTOMERS
        elif 'customer' in q_lower or 'client' in q_lower:
            plan = AnalysisPlan(
                tool_name="pandas_analysis",
                params={
                    "operation": "groupby",
                    "group_by": [customer_col] if customer_col else ["customer_id"],
                    "agg_col": revenue_col or "revenue",
                    "agg_func": "sum",
                    "ascending": False,
                    "limit": 5
                },
                intent_summary="Top Customers Ranking Analysis",
                chart_type="bar"
            )

        # DEFAULT AGGREGATION FALLBACK
        else:
            num_cols = df.select_dtypes(include=['number']).columns.tolist()
            cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
            group_by_col = cat_cols[0] if cat_cols else df.columns[0]
            agg_col_target = num_cols[0] if num_cols else df.columns[1]

            plan = AnalysisPlan(
                tool_name="pandas_analysis",
                params={
                    "operation": "groupby",
                    "group_by": [group_by_col],
                    "agg_col": agg_col_target,
                    "agg_func": "sum",
                    "ascending": False,
                    "limit": 10
                },
                intent_summary=f"Automated Aggregation of {agg_col_target} by {group_by_col}",
                chart_type="bar"
            )

        # Store in memory
        self.memory[conversation_id] = {
            "query": query,
            "plan": plan
        }
        return plan

planner = QueryPlanner()
