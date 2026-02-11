// frontend/src/components/chat/MessageBubble.tsx
import React from 'react';

interface MessageBubbleProps {
  content: string;
  isAssistant: boolean;
  timestamp: string; // ISO string for now
  toolUsage?: object; // Add toolUsage prop
}

const MessageBubble: React.FC<MessageBubbleProps> = ({ content, isAssistant, timestamp, toolUsage }) => {
  const bubbleClass = isAssistant
    ? 'bg-blue-500 text-white self-start rounded-br-lg'
    : 'bg-gray-200 text-gray-800 self-end rounded-bl-lg';

  return (
    <div className={`flex flex-col max-w-xs p-3 m-2 ${bubbleClass} rounded-lg shadow-md`}>
      <p className="text-sm">{content}</p>
      {toolUsage && (
        <div className="mt-2 p-2 bg-gray-100 dark:bg-gray-700 rounded-md text-xs text-gray-700 dark:text-gray-300">
          <strong>Tool Used:</strong> {JSON.stringify(toolUsage)}
        </div>
      )}
      <span className="text-xs opacity-75 mt-1">
        {new Date(timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
      </span>
    </div>
  );
};

export default MessageBubble;
