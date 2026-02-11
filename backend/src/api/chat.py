# backend/src/api/chat.py
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from uuid import UUID
from typing import Optional, List
from datetime import datetime

from sqlmodel import Session
from backend.src.database import get_session
from backend.src.auth.routes import get_current_active_user # For authenticated user
from better_auth import AuthUser # To get current user details

router = APIRouter(prefix="/api", tags=["Chat"])

class ChatRequest(BaseModel):
    conversation_id: Optional[UUID] = None
    message: str

class ChatMessageResponse(BaseModel):
    content: str
    is_assistant: bool
    created_at: datetime
    tool_usage: Optional[dict] = None # Assuming tool_usage might be returned

class ChatResponse(BaseModel):
    conversation_id: UUID
    response: str
    tool_calls: List[dict] # Placeholder for tool calls information
    messages: List[ChatMessageResponse] # History of messages in this turn


@router.post("/chat", response_model=ChatResponse, summary="Send a message to the AI chatbot")
async def chat_endpoint(
    request: ChatRequest,
    current_user: AuthUser = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    # This is a skeleton. Logic to:
    # 1. Fetch conversation history
    # 2. Store user message
    # 3. Run AI agent
    # 4. Agent invokes MCP tools
    # 5. Store assistant response
    # 6. Return response
    # will be implemented in subsequent tasks.

    # Placeholder for actual chat logic
    print(f"User {current_user.id} sent message: {request.message} in conversation {request.conversation_id}")

    # Dummy response for now
    dummy_conversation_id = request.conversation_id if request.conversation_id else UUID("00000000-0000-0000-0000-000000000001")
    dummy_response = f"Echo: {request.message}"
    dummy_messages = [
        ChatMessageResponse(content=request.message, is_assistant=False, created_at=datetime.utcnow()),
        ChatMessageResponse(content=dummy_response, is_assistant=True, created_at=datetime.utcnow())
    ]

    return ChatResponse(
        conversation_id=dummy_conversation_id,
        response=dummy_response,
        tool_calls=[],
        messages=dummy_messages
    )
