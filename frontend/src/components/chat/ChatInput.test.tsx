// frontend/src/components/chat/ChatInput.test.tsx
import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import ChatInput from './ChatInput';

describe('ChatInput', () => {
  it('renders input and send button', () => {
    render(<ChatInput onSendMessage={jest.fn()} isLoading={false} />);
    expect(screen.getByPlaceholderText('Type your message...')).toBeInTheDocument();
    expect(screen.getByText('Send')).toBeInTheDocument();
  });

  it('calls onSendMessage with message content on submit', () => {
    const mockOnSendMessage = jest.fn();
    render(<ChatInput onSendMessage={mockOnSendMessage} isLoading={false} />);
    const input = screen.getByPlaceholderText('Type your message...');
    fireEvent.change(input, { target: { value: 'Test message' } });
    fireEvent.click(screen.getByText('Send'));
    expect(mockOnSendMessage).toHaveBeenCalledWith('Test message');
    expect(input).toHaveValue(''); // Input should be cleared
  });

  it('does not send empty message', () => {
    const mockOnSendMessage = jest.fn();
    render(<ChatInput onSendMessage={mockOnSendMessage} isLoading={false} />);
    fireEvent.click(screen.getByText('Send'));
    expect(mockOnSendMessage).not.toHaveBeenCalled();
  });

  it('disables input and button when loading', () => {
    render(<ChatInput onSendMessage={jest.fn()} isLoading={true} />);
    expect(screen.getByPlaceholderText('Type your message...')).toBeDisabled();
    expect(screen.getByText('Sending...')).toBeDisabled();
  });
});
