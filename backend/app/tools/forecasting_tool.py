import pandas as pd
import numpy as np
import plotly.graph_objects as go
from typing import Dict, Any, List, Optional
from sklearn.linear_model import Ridge

class ForecastingTool:
    @classmethod
    def forecast(
        cls,
        df: pd.DataFrame,
        target_column: str,
        date_column: str,
        periods: int = 6
    ) -> Dict[str, Any]:
        work_df = df.copy()

        # Parse date column
        work_df[date_column] = pd.to_datetime(work_df[date_column], errors='coerce')
        work_df = work_df.dropna(subset=[date_column, target_column])
        work_df = work_df.sort_values(by=date_column)

        # Aggregate monthly
        monthly_df = work_df.set_index(date_column).resample('MS')[target_column].sum().reset_index()

        if len(monthly_df) < 3:
            raise ValueError("Insufficient time-series data points (at least 3 date intervals required for forecasting).")

        monthly_df['time_idx'] = np.arange(len(monthly_df))
        X = monthly_df[['time_idx']].values
        y = monthly_df[target_column].values

        # Simple Trend Fit using Ridge Regression
        model = Ridge(alpha=1.0)
        model.fit(X, y)

        # Forecast future points
        last_date = monthly_df[date_column].max()
        future_dates = [last_date + pd.DateOffset(months=i) for i in range(1, periods + 1)]
        future_indices = np.arange(len(monthly_df), len(monthly_df) + periods).reshape(-1, 1)
        future_preds = model.predict(future_indices)
        # Ensure positive forecasts if target is positive
        future_preds = [max(0.0, float(p)) for p in future_preds]

        historical_records = [
            {"date": d.strftime("%Y-%m-%d"), "value": round(float(v), 2)}
            for d, v in zip(monthly_df[date_column], y)
        ]

        forecast_records = [
            {"date": d.strftime("%Y-%m-%d"), "value": round(float(v), 2)}
            for d, v in zip(future_dates, future_preds)
        ]

        # Build Plotly visual
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=[r["date"] for r in historical_records],
            y=[r["value"] for r in historical_records],
            mode='lines+markers',
            name='Historical Data',
            line=dict(color='#6366f1', width=3)
        ))
        # Connect last historical to first forecast
        conn_x = [historical_records[-1]["date"]] + [r["date"] for r in forecast_records]
        conn_y = [historical_records[-1]["value"]] + [r["value"] for r in forecast_records]
        fig.add_trace(go.Scatter(
            x=conn_x,
            y=conn_y,
            mode='lines+markers',
            name='Projected Forecast',
            line=dict(color='#10b981', width=3, dash='dash')
        ))

        fig.update_layout(
            title={"text": f"Time-Series Forecast: {target_column} ({periods} Months)", "font": {"size": 16}},
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={"color": "#94a3b8"},
            xaxis={"gridcolor": "#334155", "title": "Date"},
            yaxis={"gridcolor": "#334155", "title": target_column},
            legend=dict(orientation="h", y=1.1)
        )

        tot_projected = sum(r["value"] for r in forecast_records)
        avg_projected = tot_projected / len(forecast_records)
        insights = [
            f"Projected total {target_column} for the next {periods} months is ${tot_projected:,.2f}.",
            f"Average projected monthly {target_column} is ${avg_projected:,.2f}.",
            "Note: Linear regression trend model assumed. Real market factors may cause variance."
        ]

        return {
            "date_column": date_column,
            "target_column": target_column,
            "historical": historical_records,
            "forecast": forecast_records,
            "visualization": fig.to_dict(),
            "insights": insights
        }
