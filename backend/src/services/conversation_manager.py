# backend/src/services/conversation_manager.py
from typing import List, Optional
from uuid import UUID, uuid4

from sqlmodel import Session, select
from backend.src.models.conversation import Conversation, ConversationStatus
from backend.src.models.message import Message
from datetime import datetime

class ConversationManager:
    def __init__(self, session: Session):
        self.session = session

    async def get_or_create_conversation(self, user_id: UUID, conversation_id: Optional[UUID] = None) -> Conversation:
        if conversation_id:
            conversation = self.session.get(Conversation, conversation_id)
            if conversation and conversation.user_id == user_id:
                return conversation
        
        # If no conversation_id, or not found/not owned by user, create a new one
        new_conversation = Conversation(user_id=user_id)
        self.session.add(new_conversation)
        self.session.commit()
        self.session.refresh(new_conversation)
        return new_conversation

    async def add_message_to_conversation(
        self,
        conversation_id: UUID,
        user_id: UUID,
        content: str,
        is_assistant: bool,
        tool_usage: Optional[dict] = None
    ) -> Message:
        # Determine sequence number
        last_message = self.session.exec(
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.sequence.desc())
        ).first()
        sequence = (last_message.sequence + 1) if last_message else 1

        new_message = Message(
            conversation_id=conversation_id,
            user_id=user_id,
            content=content,
            is_assistant=is_assistant,
            tool_usage=tool_usage,
            sequence=sequence
        )
        self.session.add(new_message)
        
        # Update conversation's last_message_at
        conversation = self.session.get(Conversation, conversation_id)
        if conversation:
            conversation.last_message_at = datetime.utcnow()
            self.session.add(conversation)

        self.session.commit()
        self.session.refresh(new_message)
        if conversation:
            self.session.refresh(conversation) # Refresh to get updated last_message_at
        return new_message

    async def get_conversation_history(self, conversation_id: UUID, limit: int = 100) -> List[Message]:
        messages = self.session.exec(
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at)
            .limit(limit)
        ).all()
        return messages

    # Helper to format messages for OpenAI agent (LangChain format)
    def format_messages_for_agent(self, messages: List[Message]) -> List[dict]:
        formatted = []
        for msg in messages:
            if msg.is_assistant:
                formatted.append({"role": "assistant", "content": msg.content})
            else:
                formatted.append({"role": "user", "content": msg.content})
        return formatted
