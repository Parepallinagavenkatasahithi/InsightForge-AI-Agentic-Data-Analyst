import numpy as np
import pandas as pd
from typing import List
from sklearn.ensemble import IsolationForest
from app.schemas.analysis import AnomalyItem, AnomalyResponse


class AnomalyTool:
    @classmethod
    def _most_deviant_column(cls, df: pd.DataFrame, target_cols: List[str], row: pd.Series) -> str:
        best_col, best_z = target_cols[0], -1.0
        for col in target_cols:
            std = float(df[col].std()) if df[col].std() else 0.0
            mean = float(df[col].mean())
            z = abs((float(row[col]) - mean) / std) if std > 0 else 0.0
            if z > best_z:
                best_z = z
                best_col = col
        return best_col

    @classmethod
    def detect_anomalies(cls, df: pd.DataFrame, dataset_id: str, column_name: str | None = None, method: str = "iqr") -> AnomalyResponse:
        method = method.lower()
        anomalies: List[AnomalyItem] = []
        target_cols = [column_name] if column_name and column_name in df.columns else df.select_dtypes(include=[np.number]).columns.tolist()
        if not target_cols:
            return AnomalyResponse(dataset_id=dataset_id, total_anomalies=0, anomalies=[])

        if method == "isolation_forest":
            num_df = df[target_cols].dropna()
            if len(num_df) >= 10:
                iso = IsolationForest(contamination=0.05, random_state=42)
                preds = iso.fit_predict(num_df)
                scores = iso.score_samples(num_df)
                for i, (idx, row) in enumerate(num_df.iterrows()):
                    if preds[i] == -1:
                        col = cls._most_deviant_column(num_df, target_cols, row)
                        anomalies.append(AnomalyItem(
                            row_index=int(idx), column_name=col, actual_value=float(row[col]),
                            expected_range_or_stat="ML Isolation Forest Decision Boundary",
                            anomaly_score=round(float(-scores[i]), 2),
                            explanation=f"Row {idx} isolated primarily by deviation in '{col}'.",
                        ))
        elif method == "iqr":
            for col in target_cols:
                s = df[col].dropna()
                if len(s) < 4:
                    continue
                q1, q3 = float(s.quantile(0.25)), float(s.quantile(0.75))
                iqr = q3 - q1
                lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                for idx, row in df[(df[col] < lo) | (df[col] > hi)].iterrows():
                    val = float(row[col])
                    diff = val - hi if val > hi else lo - val
                    bound_type = "above upper bound" if val > hi else "below lower bound"
                    anomalies.append(AnomalyItem(
                        row_index=int(idx), column_name=col, actual_value=val,
                        expected_range_or_stat=f"IQR Range: [{lo:,.2f}, {hi:,.2f}]",
                        anomaly_score=round(float(diff / (iqr if iqr > 0 else 1.0)), 2),
                        explanation=f"Value {val:,.2f} in column '{col}' is {bound_type} ({hi:,.2f} / {lo:,.2f}).",
                    ))
        elif method == "zscore":
            for col in target_cols:
                s = df[col].dropna()
                if len(s) < 4 or not s.std():
                    continue
                mean_v, std_v = float(s.mean()), float(s.std())
                for idx, val in s.items():
                    z = abs((float(val) - mean_v) / std_v)
                    if z > 3.0:
                        anomalies.append(AnomalyItem(
                            row_index=int(idx), column_name=col, actual_value=float(val),
                            expected_range_or_stat=f"Mean: {mean_v:,.2f}, Std: {std_v:,.2f}",
                            anomaly_score=round(z, 2),
                            explanation=f"Value {float(val):,.2f} has Z-score {z:.2f}.",
                        ))
        else:
            raise ValueError(f"Unsupported anomaly method '{method}'. Choose iqr, zscore, or isolation_forest.")

        anomalies.sort(key=lambda x: x.anomaly_score, reverse=True)
        return AnomalyResponse(dataset_id=dataset_id, total_anomalies=len(anomalies), anomalies=anomalies[:50])
