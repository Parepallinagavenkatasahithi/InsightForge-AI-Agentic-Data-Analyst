import html
from typing import Dict, Any


class ReportService:
    @staticmethod
    def generate_html_report(
        dataset_filename: str,
        query: str,
        response_dict: Dict[str, Any],
    ) -> str:
        safe_filename = html.escape(str(dataset_filename), quote=True)
        safe_query = html.escape(str(query), quote=True)
        safe_answer = html.escape(str(response_dict.get("answer", "")), quote=True)
        insights = response_dict.get("insights", []) or []
        safe_tool = html.escape(str(response_dict.get("tool_used", "")), quote=True)
        exec_time = html.escape(str(response_dict.get("execution_time_ms", 0)), quote=True)
        raw_code = response_dict.get("generated_code") or response_dict.get("sql_query") or "# N/A"
        safe_code = html.escape(str(raw_code), quote=True)

        insights_html = "".join([f"<li>{html.escape(str(ins), quote=True)}</li>" for ins in insights])

        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>InsightForge AI — Executive Analysis Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            background-color: #0f172a;
            color: #f8fafc;
            margin: 0;
            padding: 40px;
            line-height: 1.6;
        }}
        .container {{
            max-width: 900px;
            margin: 0 auto;
            background: #1e293b;
            padding: 40px;
            border-radius: 16px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.5);
            border: 1px solid #334155;
        }}
        .header {{
            border-bottom: 2px solid #3b82f6;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        .header h1 {{
            color: #60a5fa;
            margin: 0 0 10px 0;
            font-size: 28px;
        }}
        .meta-badge {{
            display: inline-block;
            background: #334155;
            color: #94a3b8;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 14px;
            margin-right: 8px;
        }}
        .section {{
            margin-bottom: 30px;
        }}
        .section h2 {{
            color: #38bdf8;
            font-size: 20px;
            border-left: 4px solid #38bdf8;
            padding-left: 12px;
            margin-bottom: 15px;
        }}
        .answer-box {{
            background: #0f172a;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #10b981;
            font-size: 16px;
            font-weight: 500;
        }}
        ul.insights-list {{
            background: #0f172a;
            padding: 20px 20px 20px 40px;
            border-radius: 8px;
            margin: 0;
        }}
        ul.insights-list li {{
            margin-bottom: 10px;
            color: #e2e8f0;
        }}
        pre {{
            background: #090d16;
            padding: 16px;
            border-radius: 8px;
            overflow-x: auto;
            color: #a7f3d0;
            font-family: 'Consolas', monospace;
            border: 1px solid #1e293b;
        }}
        .footer {{
            margin-top: 40px;
            text-align: center;
            font-size: 12px;
            color: #64748b;
            border-top: 1px solid #334155;
            padding-top: 20px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>InsightForge AI — Executive Analysis Report</h1>
            <div>
                <span class="meta-badge">Dataset: {safe_filename}</span>
                <span class="meta-badge">Tool: {safe_tool}</span>
                <span class="meta-badge">Execution: {exec_time} ms</span>
            </div>
        </div>

        <div class="section">
            <h2>User Analytical Query</h2>
            <div class="answer-box" style="border-left-color: #60a5fa;">"{safe_query}"</div>
        </div>

        <div class="section">
            <h2>Executive Answer</h2>
            <div class="answer-box">{safe_answer}</div>
        </div>

        <div class="section">
            <h2>Key Business Insights</h2>
            <ul class="insights-list">
                {insights_html}
            </ul>
        </div>

        <div class="section">
            <h2>Generated Analytical Code</h2>
            <pre><code>{safe_code}</code></pre>
        </div>

        <div class="footer">
            Generated automatically by InsightForge AI — Agentic Data Analyst Engine. All numerical computations performed directly on source CSV dataset.
        </div>
    </div>
</body>
</html>"""
        return html_content
