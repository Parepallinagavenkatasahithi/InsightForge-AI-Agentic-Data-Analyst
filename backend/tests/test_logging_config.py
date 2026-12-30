import json
import logging
from app.logging_config import JsonLogFormatter


def test_json_log_formatter():
    fmt = JsonLogFormatter()
    rec = logging.LogRecord("app", logging.INFO, "f.py", 1, "hello", (), None)
    data = json.loads(fmt.format(rec))
    assert data["level"] == "INFO"
    assert data["message"] == "hello"
