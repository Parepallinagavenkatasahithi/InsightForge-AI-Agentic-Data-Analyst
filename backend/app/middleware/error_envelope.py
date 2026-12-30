from typing import Dict, Any


def error_envelope(message: str, status_code: int, code: str = "ERROR") -> Dict[str, Any]:
    return {"error": {"code": code, "message": message, "status_code": status_code}}
