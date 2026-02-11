// frontend/src/components/chat/ConversationList.tsx
import React from 'react';

interface ConversationListItem {
  id: string; // Use string for UUID
  title: string;
  lastMessage: string;
  isActive: boolean;
}

interface ConversationListProps {
  conversations: ConversationListItem[];
  onSelectConversation: (id: string) => void;
  currentConversationId: string | null;
}

const ConversationList: React.FC<ConversationListProps> = ({
  conversations,
  onSelectConversation,
  currentConversationId,
}) => {
  return (
    <div className="w-64 bg-gray-50 border-r border-gray-200 flex-shrink-0 p-4">
      <h2 className="text-xl font-semibold mb-4">Conversations</h2>
      <ul className="space-y-2">
        {conversations.map((conv) => (
          <li key={conv.id}>
            <button
              onClick={() => onSelectConversation(conv.id)}
              className={`block w-full text-left p-3 rounded-lg hover:bg-gray-100 transition-colors
                ${conv.id === currentConversationId ? 'bg-blue-100 text-blue-800 font-medium' : 'bg-white'}`}
            >
              <h3 className="text-sm font-semibold truncate">{conv.title || `Conversation ${conv.id.substring(0, 8)}`}</h3>
              <p className="text-xs text-gray-500 truncate">{conv.lastMessage}</p>
            </button>
          </li>
        ))}
        {conversations.length === 0 && (
          <p className="text-sm text-gray-500">No conversations yet.</p>
        )}
      </ul>
    </div>
  );
};

export default ConversationList;
