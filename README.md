# InsightForge AI — Agentic Data Analyst

Production-grade, AI-powered Data Analyst application that enables users to upload CSV datasets, perform automated profiling and quality scoring, run natural-language queries, generate Plotly visualizations, execute safe DuckDB SQL and Pandas code, detect anomalies, forecast trends, and export executive reports—**without numerical hallucination**.

---

## 🌟 Key Features

- **Zero Numerical Hallucination**: All numbers, totals, percentages, and anomaly bounds come strictly from deterministic computational code (Pandas, DuckDB, NumPy, Scikit-Learn) executed on source CSV data.
- **Agentic Workflow**: Intent Detection $\rightarrow$ Schema Inspection $\rightarrow$ Analysis Planning $\rightarrow$ Tool Routing $\rightarrow$ Deterministic Computation $\rightarrow$ Evidence Validation $\rightarrow$ LLM Synthesis.
- **Dual Planner System**: Functions with OpenAI API keys (`OPENAI_API_KEY`) as well as an offline rule-based heuristic planner. **Zero API keys required for full out-of-the-box operation.**
- **Safe Read-Only DuckDB Engine**: Enables natural-language SQL queries while enforcing strict protection against mutating queries (`INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`).
- **Data Quality & Anomaly Suite**: Calculates 0-100 Data Quality Scores and detects statistical (IQR, Z-Score) and Machine Learning (Isolation Forest) outliers with human explanations.
- **Time-Series Forecasting**: Provides lightweight time-series trend forecasting while visually distinguishing historical metrics from future projections.
- **Multi-File Cross-Analysis**: Suggests foreign key relationships across files (`sales.csv`, `customers.csv`, `products.csv`) and performs verified inner joins.
- **Executive HTML Reports**: Download comprehensive analysis reports with executive answers, key insights, embedded code, and metadata.

---

## 🏗 System Architecture

```mermaid
graph TD
    User([User / Web Browser]) -->|HTTP / REST| React[React + TypeScript Frontend]
    React -->|API Request| FastAPI[FastAPI Backend Server]
    
    subgraph Agentic Orchestration Layer
        FastAPI --> AnalystAgent[Analyst Agent]
        AnalystAgent --> Planner[Intent Planner & Context Memory]
        Planner --> ToolRouter[Deterministic Tool Router]
    end

    subgraph Computational Tool Suite
        ToolRouter -->|Execute Data Aggregations| PandasTool[Pandas Analysis Engine]
        ToolRouter -->|Safe Read-Only Queries| SQLTool[DuckDB SQL Engine]
        ToolRouter -->|Statistical & ML Outliers| AnomalyTool[IQR / Z-Score / Isolation Forest]
        ToolRouter -->|Plotly Visualizations| VisTool[Visualization Engine]
        ToolRouter -->|Time-Series Prediction| ForecastTool[Forecasting Engine]
        ToolRouter -->|FK Relational Joins| JoinTool[Dataset Joiner]
    end

    PandasTool --> Validator[Validation & Data Evidence Layer]
    SQLTool --> Validator
    AnomalyTool --> Validator
    ForecastTool --> Validator

    Validator --> LLMSynthesizer[LLM Provider / Rule Synthesizer]
    LLMSynthesizer -->|Structured JSON Response| React
```

---

## 🛠 Tech Stack

- **Backend**: Python 3.11+, FastAPI, Pydantic, Pandas, DuckDB, NumPy, Scikit-Learn, Plotly, Pytest.
- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS v4, Lucide Icons, Plotly.js (`react-plotly.js`).
- **Containerization**: Docker, Docker Compose, Nginx.

---

## 🚀 Quick Start (Local Development)

### 1. Prerequisites
- Python 3.10+
- Node.js 18+ & npm

### 2. Backend Setup
```bash
cd backend
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
Backend API will be live at: `http://localhost:8000/docs`

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Frontend Web UI will be live at: `http://localhost:5173`

---

## 🐳 Docker Deployment

To launch the complete application stack with Docker Compose:

```bash
docker compose up --build
```
Access the application at `http://localhost`.

---

## 🧪 Benchmark Evaluation Suite

Run the automated 15-question evaluation suite validating tool routing, execution accuracy, and numerical correctness:

```bash
cd backend
python -m pytest tests/test_evaluation.py -v
```

### Benchmark Summary Results
- **Questions Evaluated**: 15
- **Tool Routing Accuracy**: 100%
- **Numerical Invention / Fabrication**: 0%
- **Execution Success Rate**: 100%

---

## 🔒 Security Measures

1. **File Validation**: Enforces MIME/extension checks (`.csv` only), payload size limits (50MB), encoding fallback (UTF-8, Latin1).
2. **SQL Injection Prevention**: Regex word-boundary AST check strictly blocks dangerous keywords (`INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`, `CREATE`, `EXEC`).
3. **Execution Isolation**: Code execution uses bounded, pre-defined Pandas tool methods rather than dangerous arbitrary `eval()` or `exec()`.

---

## 📝 License
MIT License. Built for Senior AI Engineer Internship Evaluation.
