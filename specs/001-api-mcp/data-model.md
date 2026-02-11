# Data Model: Todo AI Chatbot

**Created**: 2026-02-10
**Status**: Design Complete
**Dependencies**: research.md (Phase 0 complete)

## Entity Definitions

### Task Entity

**Purpose**: Represents individual todo items that users need to manage

**Fields**:
- **id**: UUID (Primary Key, Auto-generated)
- **title**: String (Required, Max 255 chars)
- **description**: Optional String (Max 1000 chars)
- **status**: Enum (pending, in_progress, completed) - Default: pending
- **priority**: Enum (low, medium, high) - Default: medium
- **due_date**: Optional DateTime
- **created_at**: DateTime (Auto-set on creation)
- **updated_at**: DateTime (Auto-update on modification)
- **user_id**: UUID (Foreign Key to User)
- **conversation_ids**: List[UUID] (Many-to-many with Conversation)

**Validation Rules**:
- Title must be non-empty
- Status must be one of: pending, in_progress, completed
- Priority must be one of: low, medium, high
- Due date cannot be in the past

**State Transitions**:
- pending → in_progress (when work starts)
- in_progress → completed (when work finishes)
- pending → completed (when task is done without starting)
- completed → pending (when task needs rework - optional)

### Conversation Entity

**Purpose**: Represents complete chat sessions between users and the AI agent

**Fields**:
- **id**: UUID (Primary Key, Auto-generated)
- **user_id**: UUID (Foreign Key to User)
- **title**: Optional String (Max 255 chars)
- **created_at**: DateTime (Auto-set on creation)
- **updated_at**: DateTime (Auto-update on modification)
- **status**: Enum (active, completed) - Default: active
- **last_message_at**: DateTime (Auto-update on new message)

**Validation Rules**:
- User_id must reference valid user
- Status must be one of: active, completed

**State Transitions**:
- active → completed (when conversation ends)
- completed → active (when conversation resumes - optional)

### Message Entity

**Purpose**: Represents individual chat messages within conversations

**Fields**:
- **id**: UUID (Primary Key, Auto-generated)
- **conversation_id**: UUID (Foreign Key to Conversation)
- **user_id**: UUID (Foreign Key to User)
- **content**: String (Required, Text type)
- **tool_usage**: Optional JSON (Tool execution data)
- **is_assistant**: Boolean (True for AI responses, False for user messages)
- **created_at**: DateTime (Auto-set on creation)
- **sequence**: Integer (Message order within conversation)

**Validation Rules**:
- Content must be non-empty
- Conversation_id must reference valid conversation
- User_id must reference valid user

**Relationships**:
- Each message belongs to exactly one conversation
- Messages are ordered by sequence number
- Tool usage data is stored as JSON for flexibility

## Database Configuration

### PostgreSQL Setup

**Connection String**:
`postgresql+asyncpg://username:password@hostname/database?pool_size=10`

**Pool Configuration**:
- **pool_size**: 10 (default connections)
- **max_overflow**: 10 (maximum extra connections)
- **pool_recycle**: 300 (connection recycling interval in seconds)
- **pool_pre_ping**: True (check connection health)

**Performance Settings**:
- **work_mem**: 4MB (memory for sorting operations)
- **maintenance_work_mem**: 64MB (memory for maintenance operations)
- **effective_cache_size**: 25% of available RAM
- **shared_buffers**: 25% of available RAM

### SQLModel Configuration

**Base Configuration**:
```python
from sqlmodel import SQLModel, Field
from typing import Optional, List
import uuid
from datetime import datetime

class Base(SQLModel):
    class Config:
        # Use PostgreSQL-specific types
        json_deserializer = json.loads
        json_serializer = json.dumps
        # Enable SQLAlchemy reflection
        reflect = True
        # Use UUID primary keys
        arbitrary_types_allowed = True
```

**Model Configuration**:
- Use UUID primary keys for all entities
- Auto-generate timestamps for created_at/updated_at
- Use PostgreSQL-specific types for optimal performance
- Enable JSON fields for tool usage data

## Indexes and Performance

### Required Indexes

**Task Table**:
- **user_id**: For user-specific task queries
- **status**: For status-based filtering
- **priority**: For priority-based sorting
- **due_date**: For deadline-based queries
- **created_at**: For chronological ordering

**Conversation Table**:
- **user_id**: For user conversation history
- **status**: For active/completed conversation filtering
- **last_message_at**: For recent conversation queries

**Message Table**:
- **conversation_id**: For conversation message retrieval
- **created_at**: For chronological ordering
- **user_id**: For user message history
- **is_assistant**: For AI vs user message filtering

### Performance Considerations

**Query Optimization**:
- Use proper JOINs for relationship queries
- Implement pagination for large result sets
- Use database-level filtering before application-level processing
- Cache frequently accessed data when appropriate

**Connection Management**:
- Use connection pooling for performance
- Implement proper connection cleanup
- Use async database operations for scalability
- Monitor connection usage and performance

## Migration Strategy

### Initial Migration

**Tables to Create**:
1. **users**: User authentication and profile data
2. **tasks**: Todo items with CRUD operations
3. **conversations**: Chat sessions with metadata
4. **messages**: Individual chat messages
5. **task_conversation**: Many-to-many relationship table

**Migration Order**:
1. Create users table (if not using external auth)
2. Create tasks table
3. Create conversations table
4. Create messages table
5. Create task_conversation junction table
6. Create indexes

### Future Migration Considerations

**Schema Evolution**:
- Use Alembic for version-controlled migrations
- Implement backward-compatible changes when possible
- Test migrations on staging environments first
- Monitor migration performance on production

**Data Migration**:
- Plan for zero-downtime migrations
- Implement data validation during migration
- Create rollback procedures for failed migrations
- Monitor data integrity after migration

## API Contracts

### Data Transfer Objects

**TaskResponse**:
```python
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

**ConversationResponse**:
```python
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
```

**MessageResponse**:
```python
{
  "id": "uuid",
  "conversation_id": "uuid",
  "user_id": "uuid",
  "content": "string",
  "tool_usage": "json",
  "is_assistant": "boolean",
  "created_at": "datetime"
}
```

## Security Considerations

### Data Protection

**Encryption**:
- Encrypt sensitive data at rest
- Use SSL/TLS for data in transit
- Implement proper access controls

**Access Control**:
- User can only access their own data
- Role-based access for different user types
- Audit logging for data access

### Validation

**Input Validation**:
- Validate all user inputs
- Sanitize data before storage
- Use parameterized queries to prevent SQL injection

**Output Validation**:
- Validate data before sending to clients
- Use proper data serialization
- Implement rate limiting and abuse prevention