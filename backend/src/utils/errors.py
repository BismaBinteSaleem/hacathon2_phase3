# backend/src/utils/errors.py
from typing import Optional, Dict, Any

class ToolError(Exception):
    def __init__(self, code: str, message: str, details: Optional[Dict[str, Any]] = None):
        self.code = code
        self.message = message
        self.details = details
        super().__init__(message)

def create_error_response(code: str, message: str, details: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return {
        "success": False,
        "error": {
            "code": code,
            "message": message,
            "details": details
        }
    }

# Common Error Codes
ERROR_TASK_NOT_FOUND = "TASK_NOT_FOUND"
ERROR_INVALID_INPUT = "INVALID_INPUT"
ERROR_DATABASE_ERROR = "DATABASE_ERROR"
ERROR_UNAUTHORIZED = "UNAUTHORIZED" # For user_id mismatch
