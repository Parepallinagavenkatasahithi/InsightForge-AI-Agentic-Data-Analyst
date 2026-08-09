# InsightForge AI — System Architecture

InsightForge AI is built using a decoupled, high-performance microservices-style architecture designed for agentic data analysis without numerical hallucination.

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

## Key Architectural Principles

1. **Deterministic Calculation Integrity**: All numerical results, groupbys, statistical sums, anomaly scores, and trends are computed directly on the uploaded CSV datasets via Pandas or DuckDB. The LLM is NEVER allowed to fabricate numerical answers.
2. **Dual-Mode Planner**: Supports both OpenAI API keys (`OPENAI_API_KEY`) and a built-in offline `RuleBasedAnalyst` engine. The system operates 100% out-of-the-box even without external API credentials.
3. **Safe Read-Only SQL**: DuckDB engine registers in-memory DataFrames as views. Strict regex word-boundary parsing blocks dangerous mutating SQL keywords (`INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`, `CREATE`).
