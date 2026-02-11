from datetime import datetime
from typing import List, Optional
from uuid import UUID, uuid4
from enum import Enum

from sqlmodel import Field, SQLModel, Relationship

class ConversationStatus(str, Enum):
    ACTIVE = "active"
    COMPLETED = "completed"

class ConversationBase(SQLModel):
    user_id: UUID = Field(index=True)
    title: Optional[str] = Field(default=None, max_length=255)
    status: ConversationStatus = Field(default=ConversationStatus.ACTIVE)
    last_message_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

class Conversation(ConversationBase, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    # Relationships
    user: "User" = Relationship(back_populates="conversations")
    messages: List["Message"] = Relationship(back_populates="conversation")
    # task_links: List["TaskConversationLink"] = Relationship(back_populates="conversation")

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
                "title": "Shopping List Discussion",
                "status": "active",
                "last_message_at": "2026-02-12T10:30:00Z"
            }
        }
