from app.services.report_service import ReportService


def test_html_report_escapes_xss_payloads():
    payload = "<script>alert('xss')</script>"
    html = ReportService.generate_html_report(
        dataset_filename=f"{payload}.csv",
        query=payload,
        response_dict={
            "answer": payload,
            "insights": [payload],
            "tool_used": f"<b>{payload}</b>",
            "execution_time_ms": 12.5,
            "generated_code": f"print('{payload}')",
        },
    )
    assert "<script>" not in html
    assert "&lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;" in html
