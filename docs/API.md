# API Reference — InsightForge AI

## Core Endpoints

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/api/health` | Liveness check returning version & app name |
| `POST` | `/api/datasets/upload` | Upload, validate, profile, and register a CSV dataset |
| `GET` | `/api/datasets` | List loaded datasets |
| `GET` | `/api/datasets/{dataset_id}` | Dataset metadata |
| `GET` | `/api/datasets/{dataset_id}/profile` | Column stats, quality score, correlation matrix |
| `GET` | `/api/datasets/joins/suggestions` | Suggested foreign-key join pairs |
| `POST` | `/api/analyze` | Run agentic natural-language analysis workflow |
| `POST` | `/api/anomalies` | Detect IQR, Z-score, or Isolation Forest anomalies |
| `POST` | `/api/chart` | Generate Plotly chart specification |
| `POST` | `/api/forecast` | Monthly time-series Ridge trend forecast |
| `POST` | `/api/report` | Export HTML executive analysis report |
