# API Contracts: Todo AI Chatbot

**Created**: 2026-02-10
**Purpose**: Define API contracts and data structures

## OpenAPI Specification

### Base URL

**Development**: `http://localhost:8000`
**Production**: `https://api.yourdomain.com`

### Authentication

**Method**: Bearer Token (JWT)
**Header**: `Authorization: Bearer {token}`
**Provider**: Better Auth with PostgreSQL backend

### Error Response Format

```json
{
  "error": {
    "code": "string",
    "message": "string",
    "details": {
      "field": "string",
      "value": "string"
    }
  }
}
```

**Common Error Codes**:
- `INVALID_AUTH`: Invalid or expired token
- `INVALID_INPUT`: Invalid request data
- `NOT_FOUND`: Resource not found
- `CONFLICT`: Resource conflict
- `RATE_LIMITED`: Too many requests
- `INTERNAL_ERROR`: Server error

## Endpoints

### 1. Health Check

**Purpose**: Verify service availability

**Method**: GET
**Path**: `/health`

**Response**:
```json
{
  "status": "healthy",
  "timestamp": "2026-02-10T10:00:00Z",
  "version": "1.0.0",
  "database": {
    "connected": true,
    "name": "todo_chatbot"
  },
  "mcp_tools": [
    "CreateTaskTool",
    "ListTasksTool",
    "UpdateTaskTool",
    "DeleteTaskTool",
    "SearchTasksTool"
  ]
}
```

### 2. Chat Endpoint

**Purpose**: Main chat interface for natural language interaction

**Method**: POST
**Path**: `/api/chat`

**Request**:
```json
{
  "user_id": "uuid",
  "conversation_id": "uuid",
  "message": "string",
  "context": {
    "previous_messages": [
      {
        "content": "string",
        "is_assistant": "boolean",
        "created_at": "datetime"
      }
    ],
    "tasks": [
      {
        "id": "uuid",
        "title": "string",
        "status": "string"
      }
    ]
  }
}
```

**Response**:
```json
{
  "conversation_id": "uuid",
  "message": {
    "content": "string",
    "is_assistant": true,
    "created_at": "datetime",
    "tool_usage": {
      "tool": "string",
      "inputs": "json",
      "outputs": "json",
      "success": "boolean",
      "error": "optional string"
    }
  },
  "tasks": [
    {
      "id": "uuid",
      "title": "string",
      "status": "string",
      "priority": "string"
    }
  ],
  "suggestions": [
    "Next action suggestions"
  ]
}
```

### 3. Task Management Endpoints

#### Create Task

**Method**: POST
**Path**: `/api/tasks`

**Request**:
```json
{
  "title": "string",
  "description": "optional string",
  "priority": "low|medium|high",
  "due_date": "optional datetime"
}
```

**Response**:
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "status": "pending",
  "priority": "string",
  "due_date": "datetime",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### List Tasks

**Method**: GET
**Path**: `/api/tasks`

**Query Parameters**:
- `status`: `pending|in_progress|completed` (optional)
- `priority`: `low|medium|high` (optional)
- `limit`: integer (default: 20, max: 100)
- `offset`: integer (default: 0)

**Response**:
```json
{
  "tasks": [
    {
      "id": "uuid",
      "title": "string",
      "description": "string",
      "status": "string",
      "priority": "string",
      "due_date": "datetime",
      "created_at": "datetime",
      "updated_at": "datetime"
    }
  ],
  "total": "integer",
  "limit": "integer",
  "offset": "integer"
}
```

#### Update Task

**Method**: PUT
**Path**: `/api/tasks/{id}`

**Request**:
```json
{
  "title": "optional string",
  "description": "optional string",
  "status": "optional string",
  "priority": "optional string",
  "due_date": "optional datetime"
}
```

**Response**:
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "status": "string",
  "priority": "string",
  "due_date": "datetime",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### Delete Task

**Method**: DELETE
**Path**: `/api/tasks/{id}`

**Response**:
```json
{
  "deleted": true,
  "id": "uuid"
}
```

### 4. Conversation Management Endpoints

#### Create Conversation

**Method**: POST
**Path**: `/api/conversations`

**Request**:
```json
{
  "title": "optional string",
  "user_id": "uuid"
}
```

**Response**:
```json
{
  "id": "uuid",
  "user_id": "uuid",
  "title": "string",
  "created_at": "datetime",
  "updated_at": "datetime",
  "status": "active",
  "message_count": 0
}
```

#### List Conversations

**Method**: GET
**Path**: `/api/conversations`

**Query Parameters**:
- `status`: `active|completed` (optional)
- `limit`: integer (default: 20, max: 100)
- `offset`: integer (default: 0)

**Response**:
```json
{
  "conversations": [
    {
      "id": "uuid",
      "user_id": "uuid",
      "title": "string",
      "created_at": "datetime",
      "updated_at": "datetime",
      "status": "string",
      "last_message_at": "datetime",
      "message_count": "integer"
    }
  ],
  "total": "integer",
  "limit": "integer",
  "offset": "integer"
}
```

## Data Models

### Task Model

```python
from datetime import datetime
from typing import Optional
from enum import Enum

class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

class TaskPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Task:
    id: str  # UUID
    title: str
    description: Optional[str]
    status: TaskStatus
    priority: TaskPriority
    due_date: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    user_id: str  # UUID
```

### Conversation Model

```python
class ConversationStatus(str, Enum):
    ACTIVE = "active"
    COMPLETED = "completed"

class Conversation:
    id: str  # UUID
    user_id: str  # UUID
    title: Optional[str]
    created_at: datetime
    updated_at: datetime
    status: ConversationStatus
    last_message_at: datetime
    message_count: int
```

### Message Model

```python
class Message:
    id: str  # UUID
    conversation_id: str  # UUID
    user_id: str  # UUID
    content: str
    tool_usage: Optional[dict]  # JSON
    is_assistant: bool
    created_at: datetime
    sequence: int
```

## Tool Contracts

### MCP Tool Specifications

#### CreateTaskTool

**Input**:
```json
{
  "title": "string",
  "description": "optional string",
  "priority": "low|medium|high",
  "due_date": "optional datetime"
}
```

**Output**:
```json
{
  "success": "boolean",
  "task": {
    "id": "uuid",
    "title": "string",
    "description": "string",
    "status": "pending",
    "priority": "string",
    "due_date": "datetime",
    "created_at": "datetime"
  },
  "error": "optional string"
}
```

#### ListTasksTool

**Input**:
```json
{
  "status": "optional string",
  "priority": "optional string",
  "limit": "optional integer",
  "offset": "optional integer"
}
```

**Output**:
```json
{
  "success": "boolean",
  "tasks": [
    {
      "id": "uuid",
      "title": "string",
      "description": "string",
      "status": "string",
      "priority": "string",
      "due_date": "datetime",
      "created_at": "datetime"
    }
  ],
  "total": "integer",
  "error": "optional string"
}
```

## Response Formats

### Success Response

```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "message": "Operation successful",
    "timestamp": "2026-02-10T10:00:00Z"
  }
}
```

### Error Response

```json
{
  "success": false,
  "error": {
    "code": "INVALID_INPUT",
    "message": "Invalid request data",
    "details": {
      "field": "title",
      "value": "",
      "reason": "Title cannot be empty"
    }
  },
  "timestamp": "2026-02-10T10:00:00Z"
}
```

## Rate Limiting

### Limits

- **Authenticated users**: 100 requests/minute
- **Unauthenticated users**: 10 requests/minute
- **Burst capacity**: 20 requests

### Headers

**Rate Limit Headers**:
- `X-RateLimit-Limit`: Maximum requests allowed
- `X-RateLimit-Remaining`: Remaining requests
- `X-RateLimit-Reset`: Time until reset (UTC timestamp)

## Versioning

### API Versioning Strategy

**Version Format**: `v{number}` (e.g., `/v1/api/chat`)
**Backward Compatibility**: Maintained within major versions
**Deprecation**: 6 months notice for breaking changes

### Current Version

**Version**: `v1`
**Status**: Active
**Last Updated**: 2026-02-10

## Testing

### Contract Testing

**Tools**: Postman, pytest-httpx, OpenAPI validator
**Coverage**: 100% endpoint coverage
**Scenarios**: Success, error, edge cases

### Integration Testing

**Tools**: Docker, testcontainers, pytest
**Coverage**: End-to-end user workflows
**Scenarios**: Complete user journeys