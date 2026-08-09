from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class ColumnInfo(BaseModel):
    name: str
    dtype: str
    non_null_count: int
    null_count: int
    null_percentage: float
    unique_count: int
    sample_values: List[Any] = []

class QualityIssue(BaseModel):
    severity: str # High, Medium, Low
    category: str
    description: str

class DatasetProfile(BaseModel):
    dataset_id: str
    filename: str
    row_count: int
    column_count: int
    memory_usage_kb: float
    data_quality_score: int
    numerical_columns: List[str]
    categorical_columns: List[str]
    datetime_columns: List[str]
    missing_value_count: int
    duplicate_rows: int
    columns: List[ColumnInfo]
    quality_issues: List[QualityIssue] = []
    correlation_matrix: Optional[Dict[str, Dict[str, float]]] = None
    summary_stats: Optional[Dict[str, Dict[str, float]]] = None

class DatasetUploadResponse(BaseModel):
    dataset_id: str
    filename: str
    message: str
    profile: DatasetProfile

class JoinSuggestion(BaseModel):
    left_dataset: str
    right_dataset: str
    left_column: str
    right_column: str
    confidence: float
    reasoning: str
