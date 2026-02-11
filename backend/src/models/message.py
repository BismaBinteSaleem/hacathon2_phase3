from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from sqlmodel import Field, SQLModel, Relationship, JSON, Column

from sqlalchemy.sql.sqltypes import Text # Import Text from SQLAlchemy
class MessageBase(SQLModel):
    conversation_id: UUID = Field(foreign_key="conversation.id", index=True)
    user_id: UUID = Field(index=True)
    content: str = Field(sa_column=Column(Text, nullable=False)) # Use Text from SQLAlchemy for potentially long text
    tool_usage: Optional[dict] = Field(default=None, sa_column=Column(JSON))
    is_assistant: bool = Field(default=False)
    sequence: int = Field(default=0, index=True) # Order of message in conversation

class Message(MessageBase, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    # Relationships
    conversation: "Conversation" = Relationship(back_populates="messages")
    user: "User" = Relationship(back_populates="messages")

    class Config:
        json_schema_extra = {
            "example": {
                "conversation_id": "1a2b3c4d-5e6f-7890-1234-567890abcdef",
                "user_id": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
                "content": "Hello, can you add a task to buy milk?",
                "is_assistant": False,
                "sequence": 1
            }
        }
