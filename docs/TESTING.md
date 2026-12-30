# Testing Guide — InsightForge AI

## Backend Tests

```bash
cd backend
pytest -v
```

## Frontend Build & Lint

```bash
cd frontend
npm run lint
npm run build
```

## Evaluation Benchmark

```bash
cd backend
pytest tests/test_evaluation.py -v
```
