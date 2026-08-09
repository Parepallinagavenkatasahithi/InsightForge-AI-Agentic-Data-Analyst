import time
import pandas as pd
import numpy as np
from typing import Dict, Any, List, Optional, Tuple

class PandasTool:
    @staticmethod
    def run_analysis(
        df: pd.DataFrame,
        operation: str,
        group_by: Optional[List[str]] = None,
        agg_col: Optional[str] = None,
        agg_func: str = "sum",
        filter_expr: Optional[str] = None,
        sort_by: Optional[str] = None,
        ascending: bool = False,
        limit: int = 10
    ) -> Dict[str, Any]:
        start_time = time.time()
        work_df = df.copy()
        generated_code_lines = ["import pandas as pd", "# work_df is loaded dataset"]

        # Apply filter if any
        if filter_expr:
            try:
                work_df = work_df.query(filter_expr)
                generated_code_lines.append(f"work_df = work_df.query('{filter_expr}')")
            except Exception as e:
                print(f"Filter expression warning: {e}")

        result_df = work_df
        explanation = ""

        if operation == "groupby" and group_by and agg_col:
            group_cols = [g for g in group_by if g in work_df.columns]
            if agg_col in work_df.columns and group_cols:
                if agg_func == "sum":
                    res = work_df.groupby(group_cols)[agg_col].sum().reset_index()
                elif agg_func == "mean":
                    res = work_df.groupby(group_cols)[agg_col].mean().reset_index()
                elif agg_func == "count":
                    res = work_df.groupby(group_cols)[agg_col].count().reset_index()
                elif agg_func == "max":
                    res = work_df.groupby(group_cols)[agg_col].max().reset_index()
                elif agg_func == "min":
                    res = work_df.groupby(group_cols)[agg_col].min().reset_index()
                else:
                    res = work_df.groupby(group_cols)[agg_col].sum().reset_index()

                sort_target = agg_col
                res = res.sort_values(by=sort_target, ascending=ascending)
                if limit and limit > 0:
                    res = res.head(limit)

                result_df = res
                code_str = f"res = work_df.groupby({group_cols})['{agg_col}'].{agg_func}().reset_index()\nres = res.sort_values(by='{agg_col}', ascending={ascending}).head({limit})"
                generated_code_lines.append(code_str)

                top_row = result_df.iloc[0] if len(result_df) > 0 else None
                if top_row is not None:
                    top_label = " / ".join([str(top_row[g]) for g in group_cols])
                    top_val = top_row[agg_col]
                    explanation = f"Grouped by {', '.join(group_cols)}. Highest {agg_func} of {agg_col} is '{top_label}' with {top_val:,.2f}."
                else:
                    explanation = f"Grouped by {', '.join(group_cols)}."

        elif operation == "top_n":
            if sort_by and sort_by in work_df.columns:
                result_df = work_df.sort_values(by=sort_by, ascending=ascending).head(limit)
                generated_code_lines.append(f"res = work_df.sort_values(by='{sort_by}', ascending={ascending}).head({limit})")
                explanation = f"Top {limit} records sorted by {sort_by} ({'ascending' if ascending else 'descending'})."

        elif operation == "summary_stats":
            result_df = work_df.describe().T.reset_index().rename(columns={"index": "column"})
            generated_code_lines.append("res = work_df.describe().T.reset_index()")
            explanation = "Calculated descriptive statistics for all numerical columns."

        elif operation == "correlation":
            num_cols = work_df.select_dtypes(include=[np.number]).columns.tolist()
            if len(num_cols) >= 2:
                result_df = work_df[num_cols].corr().reset_index().rename(columns={"index": "column"})
                generated_code_lines.append("res = work_df.select_dtypes(include=[np.number]).corr().reset_index()")
                explanation = "Computed Pearson correlation matrix for numerical attributes."

        exec_time_ms = round((time.time() - start_time) * 1000, 2)

        # Convert result_df to json-serializable dict
        records = result_df.to_dict(orient="records")
        # Sanitize floats / timestamps
        clean_records = []
        for r in records:
            clean_r = {}
            for k, v in r.items():
                if isinstance(v, (pd.Timestamp, np.datetime64)):
                    clean_r[k] = str(v)
                elif isinstance(v, float):
                    clean_r[k] = round(v, 2) if not np.isnan(v) else 0.0
                else:
                    clean_r[k] = v
            clean_records.append(clean_r)

        return {
            "result_table": clean_records,
            "columns": list(result_df.columns),
            "explanation": explanation,
            "generated_code": "\n".join(generated_code_lines),
            "execution_time_ms": exec_time_ms
        }
