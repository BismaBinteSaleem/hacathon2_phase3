// frontend/src/services/api.ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

interface ChatRequest {
  conversation_id?: string; // Use string for UUID
  message: string;
}

interface MessageResponse {
  content: string;
  is_assistant: boolean;
  created_at: string; // ISO string
  tool_usage?: object;
}

interface ChatResponse {
  conversation_id: string; // Use string for UUID
  response: string;
  tool_calls: object[];
  messages: MessageResponse[];
}

interface Task {
  id: string; // Use string for UUID
  title: string;
  description?: string;
  status: string;
  priority: string;
  due_date?: string; // ISO string
  created_at: string;
  updated_at: string;
}

interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: {
    code: string;
    message: string;
    details?: object;
  };
}

const handleResponse = async <T>(response: Response): Promise<ApiResponse<T>> => {
  if (!response.ok) {
    const errorData = await response.json();
    return { success: false, error: errorData.error || { code: 'HTTP_ERROR', message: response.statusText } };
  }
  const data = await response.json();
  return { success: true, data };
};

export const chatWithBot = async (
  token: string,
  request: ChatRequest
): Promise<ApiResponse<ChatResponse>> => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`,
      },
      body: JSON.stringify(request),
    });
    return handleResponse<ChatResponse>(response);
  } catch (e: any) {
    return { success: false, error: { code: 'NETWORK_ERROR', message: e.message } };
  }
};

export const getTasks = async (
  token: string,
  status?: string,
  priority?: string
): Promise<ApiResponse<{ tasks: Task[]; total: number }>> => {
  try {
    const params = new URLSearchParams();
    if (status) params.append('status', status);
    if (priority) params.append('priority', priority);

    const response = await fetch(`${API_BASE_URL}/api/tasks?${params.toString()}`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
    return handleResponse<{ tasks: Task[]; total: number }>(response);
  } catch (e: any) {
    return { success: false, error: { code: 'NETWORK_ERROR', message: e.message } };
  }
};

// Placeholder for other task management functions (create, update, delete)
// These will be implemented in future tasks if necessary, or handled by the chat interface.
