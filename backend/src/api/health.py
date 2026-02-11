# backend/src/api/health.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from backend.src.database import get_session
from datetime import datetime

router = APIRouter()

@router.get("/health", summary="Health check endpoint", tags=["Monitoring"])
async def health_check(session: Session = Depends(get_session)):
    try:
        # Try to connect to the database
        session.execute("SELECT 1")
        db_connected = True
    except Exception:
        db_connected = False

    # Placeholder for MCP tools check (will be implemented later)
    mcp_tools_status = {
        "CreateTaskTool": "not_implemented",
        "ListTasksTool": "not_implemented",
        "UpdateTaskTool": "not_implemented",
        "DeleteTaskTool": "not_implemented",
        "SearchTaskTool": "not_implemented" # Search tool is implicit, not explicitly defined yet
    }

    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "0.1.0",
        "database": {
            "connected": db_connected,
            "name": session.bind.url.database if session.bind else "N/A"
        },
        "mcp_tools": mcp_tools_status
    }
