// frontend/src/auth/index.ts

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

interface LoginResponse {
  access_token: string;
  token_type: string;
}

interface User {
  id: string;
  email: string;
  username: string;
}

// Function to handle login
export const login = async (username: string, password: string): Promise<LoginResponse> => {
  const response = await fetch(`${API_BASE_URL}/auth/login`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ username, password }),
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.detail || 'Login failed');
  }

  return response.json();
};

// Function to handle logout
export const logout = async (): Promise<any> => {
  const response = await fetch(`${API_BASE_URL}/auth/logout`, {
    method: 'POST',
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.detail || 'Logout failed');
  }

  return response.json();
};

// Function to get current user info
export const getCurrentUser = async (token: string): Promise<User> => {
  const response = await fetch(`${API_BASE_URL}/auth/me`, {
    method: 'GET',
    headers: {
      'Authorization': `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.detail || 'Failed to fetch user info');
  }

  return response.json();
};

// Helper to get token (e.g., from cookie or localStorage)
// This will depend on how Better Auth sets up the client-side token.
// Assuming it's in an httpOnly cookie, it might be automatically sent with requests.
// For client-side access, it might require a separate endpoint to get the token,
// or a specific cookie parsing library.
export const getToken = (): string | null => {
  // Implement logic to retrieve token from cookies or local storage
  // For httpOnly cookies, this usually means the browser manages it automatically.
  // For client-side access, Better Auth might provide a way to get a non-httpOnly token
  // or a mechanism to refresh/retrieve.
  // Placeholder: In a real app, you might parse document.cookie or use a library.
  return null; // For now, assume token is handled by browser for httpOnly cookies
};
