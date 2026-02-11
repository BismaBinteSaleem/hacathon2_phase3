// frontend/src/components/chat/ConversationList.test.tsx
import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import ConversationList from './ConversationList';
import { v4 as uuidv4 } from 'uuid'; // Use uuid for test IDs

// Mocking uuid for consistent test IDs
jest.mock('uuid', () => ({
  v4: () => 'mock-uuid-123',
}));

describe('ConversationList', () => {
  const mockConversations = [
    { id: uuidv4(), title: 'Shopping List', lastMessage: 'Don't forget milk', isActive: true },
    { id: uuidv4(), title: 'Work Tasks', lastMessage: 'Meeting at 10 AM', isActive: false },
  ];
  const mockOnSelectConversation = jest.fn();

  it('renders conversation list correctly', () => {
    render(
      <ConversationList
        conversations={mockConversations}
        onSelectConversation={mockOnSelectConversation}
        currentConversationId={mockConversations[0].id}
      />
    );

    expect(screen.getByText('Shopping List')).toBeInTheDocument();
    expect(screen.getByText('Don't forget milk')).toBeInTheDocument();
    expect(screen.getByText('Work Tasks')).toBeInTheDocument();
    expect(screen.getByText('Meeting at 10 AM')).toBeInTheDocument();
  });

  it('highlights the current active conversation', () => {
    render(
      <ConversationList
        conversations={mockConversations}
        onSelectConversation={mockOnSelectConversation}
        currentConversationId={mockConversations[0].id}
      />
    );
    const activeConversationButton = screen.getByRole('button', { name: /Shopping List/i });
    expect(activeConversationButton).toHaveClass('bg-blue-100');
  });

  it('calls onSelectConversation when a conversation is clicked', () => {
    render(
      <ConversationList
        conversations={mockConversations}
        onSelectConversation={mockOnSelectConversation}
        currentConversationId={null}
      />
    );
    fireEvent.click(screen.getByRole('button', { name: /Work Tasks/i }));
    expect(mockOnSelectConversation).toHaveBeenCalledWith(mockConversations[1].id);
  });

  it('renders "No conversations yet" message if list is empty', () => {
    render(
      <ConversationList
        conversations={[]}
        onSelectConversation={mockOnSelectConversation}
        currentConversationId={null}
      />
    );
    expect(screen.getByText('No conversations yet.')).toBeInTheDocument();
  });
});
