# Security Overview — InsightForge AI

- **SQL Engine Safety:** Read-only `SELECT`/`WITH` enforcement, comment/string stripping before keyword scans, blocked DuckDB file-read functions (`read_csv_auto`, `read_parquet`, `read_json`, `glob`), and single-statement validation.
- **Pandas Filter Validation:** Rejects unsafe Python escape patterns (`@`, `__`, `eval`, `exec`, `import`, `lambda`) and executes with an empty `local_dict`.
- **Report Output Escaping:** HTML-escapes dynamic fields to prevent XSS in downloadable reports.
- **Upload Hardening:** Enforces `.csv` extension, size limits, encoding fallbacks, and filename sanitization.
- **CORS:** Configure `CORS_ORIGINS` explicitly in production deployments.
