import pandas as pd
import pytest
from app.tools.visualization_tool import VisualizationTool


def test_scatter_handles_negative_values_without_size_crash():
    df = pd.DataFrame({"x": [1, 2, 3], "y": [-10, 5, 20]})
    fig = VisualizationTool.create_chart(df, "scatter", x_axis="x", y_axis="y")
    assert fig["data"]


def test_pie_handles_missing_y_axis():
    df = pd.DataFrame({"region": ["North", "North", "South"]})
    fig = VisualizationTool.create_chart(df, "pie", x_axis="region")
    assert fig["data"]


def test_chart_rejects_unknown_column():
    df = pd.DataFrame({"a": [1, 2]})
    with pytest.raises(ValueError, match="not found"):
        VisualizationTool.create_chart(df, "bar", x_axis="missing")
