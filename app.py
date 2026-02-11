# app.py
from fastapi import FastAPI

app = FastAPI(
    title="Todo AI Chatbot - Phase 3 Hacathon",
    description="Stateless MCP-based Todo Chatbot",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {"message": "Welcome to Todo AI Chatbot API! 🚀"}

@app.get("/health")
async def health():
    return {"status": "healthy", "mcp_server": "running"}

