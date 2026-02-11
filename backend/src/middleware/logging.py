# backend/src/middleware/logging.py
import time
import json
import logging
from uuid import uuid4

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response, JSONResponse
from starlette.types import ASGIApp

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LoggingMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):
        correlation_id = str(uuid4())
        request.state.correlation_id = correlation_id

        # Log request
        log_data = {
            "correlation_id": correlation_id,
            "event": "request",
            "method": request.method,
            "url": str(request.url),
            "headers": {k: v for k, v in request.headers.items() if k.lower() not in ["authorization", "cookie"]}, # Exclude sensitive headers
            "client_ip": request.client.host if request.client else "N/A",
            "start_time": time.time()
        }
        logger.info(json.dumps(log_data))

        try:
            response = await call_next(request)
        except Exception as e:
            logger.exception(f"Request failed: {e}")
            response = JSONResponse(
                status_code=500,
                content={"message": "Internal Server Error", "correlation_id": correlation_id}
            )

        # Log response
        process_time = time.time() - log_data["start_time"]
        response.headers["X-Correlation-ID"] = correlation_id
        
        response_log_data = {
            "correlation_id": correlation_id,
            "event": "response",
            "status_code": response.status_code,
            "process_time": f"{process_time:.4f}s",
            "headers": {k: v for k, v in response.headers.items() if k.lower() not in ["set-cookie"]}, # Exclude sensitive headers
            "end_time": time.time()
        }
        logger.info(json.dumps(response_log_data))

        return response
