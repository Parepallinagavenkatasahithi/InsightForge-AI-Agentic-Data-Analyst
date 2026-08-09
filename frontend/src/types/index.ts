export interface DatasetMeta {
  dataset_id: string;
  filename: string;
  table_name: string;
  rows: number;
  columns: number;
  memory_kb: number;
}

export interface ColumnInfo {
  name: string;
  dtype: string;
  non_null_count: number;
  null_count: number;
  null_percentage: number;
  unique_count: number;
  sample_values: any[];
}

export interface QualityIssue {
  severity: 'High' | 'Medium' | 'Low';
  category: string;
  description: string;
}

export interface DatasetProfile {
  dataset_id: string;
  filename: string;
  row_count: number;
  column_count: number;
  memory_usage_kb: number;
  data_quality_score: number;
  numerical_columns: string[];
  categorical_columns: string[];
  datetime_columns: string[];
  missing_value_count: number;
  duplicate_rows: number;
  columns: ColumnInfo[];
  quality_issues: QualityIssue[];
  correlation_matrix?: Record<string, Record<string, number>>;
  summary_stats?: Record<string, Record<string, number>>;
}

export interface AnalysisResponse {
  answer: string;
  insights: string[];
  visualization?: any;
  generated_code?: string;
  data_evidence?: any;
  tool_used: string;
  execution_time_ms: number;
  sql_query?: string;
  status_steps?: string[];
}

export interface AnomalyItem {
  row_index: number;
  column_name: string;
  actual_value: any;
  expected_range_or_stat: string;
  anomaly_score: number;
  explanation: string;
}

export interface AnomalyResponse {
  dataset_id: string;
  total_anomalies: number;
  anomalies: AnomalyItem[];
}

export interface ForecastResponse {
  date_column: string;
  target_column: string;
  historical: { date: string; value: number }[];
  forecast: { date: string; value: number }[];
  visualization: any;
  insights: string[];
}
