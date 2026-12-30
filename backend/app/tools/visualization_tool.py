import plotly.express as px
import pandas as pd
import numpy as np
from typing import Dict, Any, Optional


class VisualizationTool:
    THEME_COLORS = ['#6366f1', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#06b6d4', '#ec4899']

    @classmethod
    def auto_select_chart_type(
        cls,
        df: pd.DataFrame,
        x_axis: Optional[str] = None,
        y_axis: Optional[str] = None,
        intent: Optional[str] = None,
    ) -> str:
        if intent:
            intent_lower = intent.lower()
            if any(k in intent_lower for k in ('trend', 'time', 'over time', 'monthly')):
                return 'line'
            if 'distribution' in intent_lower:
                return 'histogram'
            if 'outlier' in intent_lower or 'spread' in intent_lower:
                return 'box'
            if any(k in intent_lower for k in ('proportion', 'share', 'breakdown', 'pie')):
                return 'pie'
            if 'correlation' in intent_lower or 'heatmap' in intent_lower:
                return 'heatmap'

        if x_axis and y_axis and x_axis in df.columns and y_axis in df.columns:
            if pd.api.types.is_datetime64_any_dtype(df[x_axis]) or 'date' in x_axis.lower():
                return 'line'
            if pd.api.types.is_numeric_dtype(df[x_axis]) and pd.api.types.is_numeric_dtype(df[y_axis]):
                return 'scatter'
            return 'bar'

        if x_axis and not y_axis and x_axis in df.columns:
            if pd.api.types.is_numeric_dtype(df[x_axis]):
                return 'histogram'
            return 'pie'

        return 'bar'

    @classmethod
    def create_chart(
        cls,
        df: pd.DataFrame,
        chart_type: str,
        x_axis: str,
        y_axis: Optional[str] = None,
        color_by: Optional[str] = None,
        title: str = "Analytics Visualization",
    ) -> Dict[str, Any]:
        chart_type = chart_type.lower()

        if df.empty:
            raise ValueError("Cannot generate chart from an empty dataset.")

        if not x_axis and len(df.columns) > 0:
            x_axis = df.columns[0]
        if x_axis not in df.columns:
            raise ValueError(f"Column '{x_axis}' not found in dataset.")
        if y_axis and y_axis not in df.columns:
            raise ValueError(f"Column '{y_axis}' not found in dataset.")
        if color_by and color_by not in df.columns:
            raise ValueError(f"Column '{color_by}' not found in dataset.")

        if not y_axis and len(df.columns) > 1 and pd.api.types.is_numeric_dtype(df[df.columns[1]]):
            y_axis = df.columns[1]

        layout_kwargs = {
            "title": {"text": title, "font": {"size": 16, "family": "Inter, sans-serif"}},
            "paper_bgcolor": "rgba(0,0,0,0)",
            "plot_bgcolor": "rgba(0,0,0,0)",
            "font": {"color": "#94a3b8", "family": "Inter, sans-serif"},
            "margin": dict(l=40, r=40, t=50, b=40),
            "legend": dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        }

        if chart_type == 'bar':
            fig = px.bar(df, x=x_axis, y=y_axis, color=color_by or x_axis, color_discrete_sequence=cls.THEME_COLORS, template="plotly_dark")
        elif chart_type == 'line':
            fig = px.line(df, x=x_axis, y=y_axis, color=color_by, markers=True, color_discrete_sequence=cls.THEME_COLORS, template="plotly_dark")
        elif chart_type == 'pie':
            pie_df = df.copy()
            if y_axis and pd.api.types.is_numeric_dtype(pie_df[y_axis]):
                pie_df = pie_df[pie_df[y_axis].fillna(0) >= 0]
                fig = px.pie(pie_df, names=x_axis, values=y_axis, color_discrete_sequence=cls.THEME_COLORS, hole=0.4, template="plotly_dark")
            else:
                counts = pie_df[x_axis].value_counts().reset_index()
                counts.columns = [x_axis, "count"]
                fig = px.pie(counts, names=x_axis, values="count", color_discrete_sequence=cls.THEME_COLORS, hole=0.4, template="plotly_dark")
        elif chart_type == 'scatter':
            size_col = None
            if y_axis and pd.api.types.is_numeric_dtype(df[y_axis]):
                col_vals = df[y_axis]
                if col_vals.notna().all() and (col_vals >= 0).all():
                    size_col = y_axis
            fig = px.scatter(df, x=x_axis, y=y_axis, color=color_by, size=size_col, color_discrete_sequence=cls.THEME_COLORS, template="plotly_dark")
        elif chart_type == 'histogram':
            fig = px.histogram(df, x=x_axis, color=color_by, color_discrete_sequence=cls.THEME_COLORS, template="plotly_dark")
        elif chart_type == 'box':
            fig = px.box(df, x=x_axis, y=y_axis, color=color_by, color_discrete_sequence=cls.THEME_COLORS, template="plotly_dark")
        elif chart_type == 'heatmap':
            num_df = df.select_dtypes(include=[np.number])
            if len(num_df.columns) >= 2:
                fig = px.imshow(num_df.corr().round(2), text_auto=True, color_continuous_scale="Viridis", template="plotly_dark")
            else:
                fig = px.bar(df, x=x_axis, y=y_axis, color_discrete_sequence=cls.THEME_COLORS, template="plotly_dark")
        else:
            raise ValueError(f"Unsupported chart type: '{chart_type}'.")

        fig.update_layout(**layout_kwargs)
        fig.update_xaxes(showgrid=True, gridcolor="#334155", zerolinecolor="#475569")
        fig.update_yaxes(showgrid=True, gridcolor="#334155", zerolinecolor="#475569")
        return fig.to_dict()
