import numpy as np
import pandas as pd
from typing import Dict, Any, List, Optional
from sklearn.ensemble import IsolationForest
from app.schemas.analysis import AnomalyItem, AnomalyResponse

class AnomalyTool:
    @classmethod
    def detect_anomalies(
        cls,
        df: pd.DataFrame,
        dataset_id: str,
        column_name: Optional[str] = None,
        method: str = "iqr"
    ) -> AnomalyResponse:
        method = method.lower()
        anomalies: List[AnomalyItem] = []

        target_cols = [column_name] if column_name and column_name in df.columns else df.select_dtypes(include=[np.number]).columns.tolist()

        if not target_cols:
            return AnomalyResponse(dataset_id=dataset_id, total_anomalies=0, anomalies=[])

        if method == "iqr":
            for col in target_cols:
                series = df[col].dropna()
                if len(series) < 4:
                    continue
                q1 = float(series.quantile(0.25))
                q3 = float(series.quantile(0.75))
                iqr = q3 - q1
                lower_bound = q1 - 1.5 * iqr
                upper_bound = q3 + 1.5 * iqr

                outlier_rows = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
                for idx, row in outlier_rows.iterrows():
                    val = float(row[col])
                    diff = val - upper_bound if val > upper_bound else lower_bound - val
                    score = round(float(diff / (iqr if iqr > 0 else 1.0)), 2)
                    bound_type = "above upper bound" if val > upper_bound else "below lower bound"

                    anomalies.append(AnomalyItem(
                        row_index=int(idx),
                        column_name=col,
                        actual_value=val,
                        expected_range_or_stat=f"IQR Range: [{lower_bound:,.2f}, {upper_bound:,.2f}]",
                        anomaly_score=score,
                        explanation=f"Value {val:,.2f} in column '{col}' is {bound_type} ({upper_bound:,.2f} / {lower_bound:,.2f})."
                    ))

        elif method == "zscore":
            for col in target_cols:
                series = df[col].dropna()
                if len(series) < 4:
                    continue
                mean_val = float(series.mean())
                std_val = float(series.std())
                if std_val == 0:
                    continue

                for idx, row in df.iterrows():
                    val = row[col]
                    if pd.isna(val):
                        continue
                    val_float = float(val)
                    z_score = abs((val_float - mean_val) / std_val)
                    if z_score > 3.0:
                        anomalies.append(AnomalyItem(
                            row_index=int(idx),
                            column_name=col,
                            actual_value=val_float,
                            expected_range_or_stat=f"Mean: {mean_val:,.2f}, Std: {std_val:,.2f} (|Z| <= 3.0)",
                            anomaly_score=round(z_score, 2),
                            explanation=f"Value {val_float:,.2f} has a Z-score of {z_score:.2f}, deviating significantly from the mean."
                        ))

        elif method == "isolation_forest":
            num_df = df[target_cols].dropna()
            if len(num_df) >= 10:
                iso = IsolationForest(contamination=0.05, random_state=42)
                preds = iso.fit_predict(num_df)
                scores = iso.score_samples(num_df)

                for i, (idx, row) in enumerate(num_df.iterrows()):
                    if preds[i] == -1:
                        # Find the column with the highest variance/deviation
                        col = target_cols[0]
                        val = float(row[col])
                        anomalies.append(AnomalyItem(
                            row_index=int(idx),
                            column_name=col,
                            actual_value=val,
                            expected_range_or_stat="ML Isolation Forest Decision Boundary",
                            anomaly_score=round(float(-scores[i]), 2),
                            explanation=f"Row {idx} was isolated as an anomaly by Isolation Forest algorithm."
                        ))

        # Sort anomalies by score descending
        anomalies.sort(key=lambda x: x.anomaly_score, reverse=True)
        return AnomalyResponse(
            dataset_id=dataset_id,
            total_anomalies=len(anomalies),
            anomalies=anomalies[:50] # Top 50
        )
