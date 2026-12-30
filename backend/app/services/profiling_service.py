import numpy as np
import pandas as pd
from typing import Dict, Optional
from app.schemas.dataset import DatasetProfile, ColumnInfo, QualityIssue


def _safe_float(val: float, digits: int = 2) -> float:
    if val is None or np.isnan(val) or np.isinf(val):
        return 0.0
    return round(float(val), digits)


class ProfilingService:
    def __init__(self):
        self._cache: Dict[str, DatasetProfile] = {}

    def invalidate(self, dataset_id: str) -> None:
        self._cache.pop(dataset_id, None)

    def profile_dataset(
        self,
        dataset_id: str,
        filename: str,
        df: pd.DataFrame,
        refresh: bool = False,
    ) -> DatasetProfile:
        if not refresh and dataset_id in self._cache:
            return self._cache[dataset_id]

        row_count = len(df)
        col_count = len(df.columns)
        memory_kb = round(df.memory_usage(deep=True).sum() / 1024, 2)
        duplicate_rows = int(df.duplicated().sum()) if row_count > 0 else 0

        numerical_cols = []
        categorical_cols = []
        datetime_cols = []
        columns_info = []
        total_missing = 0
        quality_issues = []

        for col in df.columns:
            series = df[col]
            dtype_str = str(series.dtype)
            null_cnt = int(series.isnull().sum())
            total_missing += null_cnt
            null_pct = round((null_cnt / row_count) * 100, 2) if row_count > 0 else 0.0
            unique_cnt = int(series.nunique())

            if pd.api.types.is_numeric_dtype(series):
                numerical_cols.append(col)
            elif pd.api.types.is_datetime64_any_dtype(series):
                datetime_cols.append(col)
            else:
                try:
                    non_null = series.dropna()
                    if unique_cnt > 0 and non_null.astype(str).str.match(r"^\d{4}-\d{2}-\d{2}").all():
                        datetime_cols.append(col)
                    else:
                        categorical_cols.append(col)
                except Exception:
                    categorical_cols.append(col)

            sample_vals = series.dropna().head(3).tolist()
            sample_vals = [str(v) if isinstance(v, (pd.Timestamp, np.datetime64)) else v for v in sample_vals]

            columns_info.append(
                ColumnInfo(
                    name=col,
                    dtype=dtype_str,
                    non_null_count=row_count - null_cnt,
                    null_count=null_cnt,
                    null_percentage=null_pct,
                    unique_count=unique_cnt,
                    sample_values=sample_vals,
                )
            )

            if null_cnt == row_count and row_count > 0:
                quality_issues.append(
                    QualityIssue(
                        severity="High",
                        category="All-Null Column",
                        description=f"Column '{col}' contains only missing values.",
                    )
                )
            elif null_pct > 30:
                quality_issues.append(
                    QualityIssue(
                        severity="High",
                        category="Missing Data",
                        description=f"Column '{col}' has {null_pct}% missing values.",
                    )
                )
            elif null_pct > 10:
                quality_issues.append(
                    QualityIssue(
                        severity="Medium",
                        category="Missing Data",
                        description=f"Column '{col}' has {null_pct}% missing values.",
                    )
                )

            non_null_vals = series.dropna()
            if unique_cnt == 1 and row_count > 1 and len(non_null_vals) > 0:
                quality_issues.append(
                    QualityIssue(
                        severity="Low",
                        category="Constant Column",
                        description=f"Column '{col}' has only 1 unique value ('{non_null_vals.iloc[0]}').",
                    )
                )

        if duplicate_rows > 0:
            quality_issues.append(
                QualityIssue(
                    severity="Medium" if duplicate_rows > 5 else "Low",
                    category="Duplicate Rows",
                    description=f"Dataset contains {duplicate_rows} duplicate rows.",
                )
            )

        base_score = 100
        for issue in quality_issues:
            if issue.severity == "High":
                base_score -= 15
            elif issue.severity == "Medium":
                base_score -= 8
            elif issue.severity == "Low":
                base_score -= 3
        quality_score = max(20, min(100, base_score))

        summary_stats = {}
        if numerical_cols and row_count > 0:
            num_df = df[numerical_cols].replace([np.inf, -np.inf], np.nan)
            desc = num_df.describe().T
            for col_name, row in desc.iterrows():
                summary_stats[col_name] = {
                    "sum": _safe_float(num_df[col_name].sum()),
                    "mean": _safe_float(row["mean"]),
                    "std": _safe_float(row["std"]),
                    "min": _safe_float(row["min"]),
                    "25%": _safe_float(row["25%"]),
                    "50%": _safe_float(row["50%"]),
                    "75%": _safe_float(row["75%"]),
                    "max": _safe_float(row["max"]),
                }

        corr_matrix = None
        if len(numerical_cols) >= 2 and row_count > 1:
            try:
                corr_df = df[numerical_cols].replace([np.inf, -np.inf], np.nan).corr().fillna(0)
                corr_matrix = {
                    c1: {c2: _safe_float(corr_df.loc[c1, c2], 3) for c2 in corr_df.columns}
                    for c1 in corr_df.columns
                }
            except Exception:
                corr_matrix = None

        profile = DatasetProfile(
            dataset_id=dataset_id,
            filename=filename,
            row_count=row_count,
            column_count=col_count,
            memory_usage_kb=memory_kb,
            data_quality_score=quality_score,
            numerical_columns=numerical_cols,
            categorical_columns=categorical_cols,
            datetime_columns=datetime_cols,
            missing_value_count=total_missing,
            duplicate_rows=duplicate_rows,
            columns=columns_info,
            quality_issues=quality_issues,
            correlation_matrix=corr_matrix,
            summary_stats=summary_stats,
        )

        self._cache[dataset_id] = profile
        return profile

    def get_cached_profile(self, dataset_id: str) -> Optional[DatasetProfile]:
        return self._cache.get(dataset_id)


profiling_service = ProfilingService()
