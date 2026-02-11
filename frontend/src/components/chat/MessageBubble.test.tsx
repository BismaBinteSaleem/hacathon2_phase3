// frontend/src/components/chat/MessageBubble.test.tsx
import React from 'react';
import { render, screen } from '@testing-library/react';
import MessageBubble from './MessageBubble';

describe('MessageBubble', () => {
  it('renders assistant message correctly', () => {
    const timestamp = new Date().toISOString();
    render(<MessageBubble content="Hello, how can I help?" isAssistant={true} timestamp={timestamp} />);
    const messageElement = screen.getByText('Hello, how can I help?');
    expect(messageElement).toBeInTheDocument();
    expect(messageElement.closest('div')).toHaveClass('bg-blue-500');
  });

  it('renders user message correctly', () => {
    const timestamp = new Date().toISOString();
    render(<MessageBubble content="I need a new task." isAssistant={false} timestamp={timestamp} />);
    const messageElement = screen.getByText('I need a new task.');
    expect(messageElement).toBeInTheDocument();
    expect(messageElement.closest('div')).toHaveClass('bg-gray-200');
  });

  it('renders with tool usage when provided', () => {
    const timestamp = new Date().toISOString();
    const toolUsage = { tool: 'add_task', inputs: { title: 'Buy milk' } };
    render(<MessageBubble content="Task added." isAssistant={true} timestamp={timestamp} toolUsage={toolUsage} />);
    expect(screen.getByText('Tool Used:')).toBeInTheDocument();
    expect(screen.getByText(JSON.stringify(toolUsage))).toBeInTheDocument();
  });
});
