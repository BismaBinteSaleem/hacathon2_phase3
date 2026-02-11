# backend/src/services/context_builder.py
from typing import List
from uuid import UUID

from sqlmodel import Session
from backend.src.services.conversation_manager import ConversationManager
from backend.src.models.message import Message

class ContextBuilder:
    def __init__(self, session: Session, user_id: UUID):
        self.session = session
        self.user_id = user_id
        self.conversation_manager = ConversationManager(session)

    async def build_context(self, conversation_id: UUID, current_message_content: str) -> List[dict]:
        """
        Builds the context for the OpenAI agent, including conversation history.
        For now, this is a simple history retrieval. Token limits and summarization
        will be added as an enhancement if needed.
        """
        history_messages: List[Message] = await self.conversation_manager.get_conversation_history(conversation_id)
        
        # Format existing messages for the agent
        formatted_history = self.conversation_manager.format_messages_for_agent(history_messages)

        # Add the current user message to the context
        formatted_history.append({"role": "user", "content": current_message_content})

        return formatted_history
