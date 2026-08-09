from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class AnalysisRequest(BaseModel):
    query: str
    dataset_ids: List[str]
    conversation_id: Optional[str] = "default"

class AnomalyRequest(BaseModel):
    dataset_id: str
    column_name: Optional[str] = None
    method: str = "iqr" # iqr, zscore, isolation_forest

class AnomalyItem(BaseModel):
    row_index: int
    column_name: str
    actual_value: Any
    expected_range_or_stat: str
    anomaly_score: float
    explanation: str

class AnomalyResponse(BaseModel):
    dataset_id: str
    total_anomalies: int
    anomalies: List[AnomalyItem]

class ChartRequest(BaseModel):
    dataset_id: str
    chart_type: str # bar, line, pie, scatter, histogram, box, heatmap
    x_axis: str
    y_axis: Optional[str] = None
    color_by: Optional[str] = None

class ForecastRequest(BaseModel):
    dataset_id: str
    target_column: str
    date_column: str
    periods: int = 6

class ForecastResponse(BaseModel):
    date_column: str
    target_column: str
    historical: List[Dict[str, Any]]
    forecast: List[Dict[str, Any]]
    visualization: Dict[str, Any]
    insights: List[str]

class AnalysisResponse(BaseModel):
    answer: str
    insights: List[str]
    visualization: Optional[Dict[str, Any]] = None
    generated_code: Optional[str] = None
    data_evidence: Optional[Dict[str, Any]] = None
    tool_used: str
    execution_time_ms: float
    sql_query: Optional[str] = None
    status_steps: List[str] = []
