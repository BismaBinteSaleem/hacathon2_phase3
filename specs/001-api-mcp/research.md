# Research: Todo AI Chatbot Implementation

**Created**: 2026-02-10
**Status**: Research Complete
**Target**: Resolve all technical unknowns before implementation

## Decision Log

### Database Schema Design

**Decision**: Use SQLModel with PostgreSQL for all data persistence
**Rationale**: SQLModel provides type-safe database models with Pydantic validation, perfect for our type-hinted FastAPI backend. PostgreSQL offers the reliability and features needed for production chat applications.
**Alternatives Considered**:
- **SQLite**: Insufficient for production scale and concurrent users
- **MongoDB**: Lacks the relational integrity needed for conversation threading
- **Django ORM**: Too heavy for this focused application

### MCP Tool Architecture

**Decision**: Implement 5 core MCP tools with comprehensive error handling
**Rationale**: The 5 tools (Create, List, Update, Delete, Search) cover all necessary CRUD operations while maintaining the MCP-centric architecture mandated by the constitution.
**Alternatives Considered**:
- **Custom API endpoints**: Violates MCP-centric architecture
- **Direct database access**: Violates single source of truth principle
- **Fewer tools**: Insufficient for complete todo management

### FastAPI Integration Patterns

**Decision**: Use standard FastAPI with Better Auth and middleware
**Rationale**: FastAPI provides excellent async support, automatic OpenAPI documentation, and integrates well with SQLAlchemy/SQLModel. Better Auth provides production-ready authentication.
**Alternatives Considered**:
- **Flask**: Less modern async support
- **Django**: Too heavy for this focused application
- **Custom auth**: Insufficient for security and maintenance

### OpenAI Agents SDK Configuration

**Decision**: Use official OpenAI Agents SDK with custom system prompt
**Rationale**: The official SDK provides the most reliable integration with OpenAI models and tool usage patterns. Custom system prompts allow us to tailor the agent behavior for todo management.
**Alternatives Considered**:
- **Custom agent logic**: Violates constitution requirement for official SDK
- **Alternative AI providers**: Insufficient for the required capabilities
- **Simpler approaches**: Insufficient for the required functionality

## Research Findings

### SQLModel Best Practices

**Entity Relationships**:
- **Task ↔ Conversation**: Many-to-many (tasks can belong to multiple conversations, conversations can contain multiple tasks)
- **Message ↔ Conversation**: One-to-many (messages belong to one conversation)
- **Message ↔ Task**: Optional many-to-one (messages can reference tasks)

**Field Types and Constraints**:
- **Task**: id (UUID), title (str, required), description (Optional[str]), status (Enum: pending, in_progress, completed), created_at (datetime), updated_at (datetime), user_id (UUID)
- **Conversation**: id (UUID), user_id (UUID), title (Optional[str]), created_at (datetime), updated_at (datetime), status (Enum: active, completed)
- **Message**: id (UUID), conversation_id (UUID), user_id (UUID), content (str), tool_usage (Optional[JSON]), created_at (datetime)

**Indexing Strategies**:
- **user_id** on all tables for user-specific queries
- **status** on Task table for status-based queries
- **created_at** on all tables for chronological queries
- **conversation_id** on Message table for conversation retrieval

### MCP SDK Patterns

**Tool Implementation Patterns**:
- Each tool should be a separate class implementing a common interface
- Tools should handle their own validation and error reporting
- Tools should use database transactions for data consistency
- Tools should return standardized response formats

**Error Handling Patterns**:
- Use specific error codes for different failure scenarios
- Include user-friendly error messages
- Provide detailed error information for debugging
- Implement retry logic for transient failures

### FastAPI Best Practices

**Middleware Configuration**:
- **Logging middleware**: Capture request/response for debugging
- **CORS middleware**: Configure proper cross-origin requests
- **Error handling middleware**: Centralize error responses
- **Authentication middleware**: Validate JWT tokens

**Async Patterns**:
- Use async/await for all database operations
- Implement proper connection pooling
- Use background tasks for long-running operations
- Handle timeouts and cancellation properly

### OpenAI Agents SDK Configuration

**System Prompt Design**:
- Define clear agent personality and tone
- Specify tool usage guidelines and constraints
- Include error handling and fallback instructions
- Add performance and response formatting requirements

**Tool Selection Logic**:
- Prioritize tools based on user intent
- Implement fallback tools for ambiguous requests
- Add tool usage limits and monitoring
- Configure tool execution order and dependencies

## Implementation Decisions

### Database Configuration
- **PostgreSQL**: Production-ready with excellent ACID compliance
- **SQLModel**: Type-safe models with Pydantic validation
- **UUID primary keys**: Better for distributed systems and security
- **Timestamps**: Automatic created_at/updated_at tracking

### Tool Design
- **5 core tools**: Complete CRUD coverage
- **Standardized responses**: Consistent error handling
- **Database transactions**: Data consistency
- **Comprehensive testing**: Full coverage

### Backend Architecture
- **FastAPI**: Modern async framework
- **Better Auth**: Production-ready authentication
- **Middleware stack**: Comprehensive request handling
- **Error handling**: User-friendly and detailed

### Agent Configuration
- **Custom system prompt**: Tailored for todo management
- **Tool selection logic**: Intelligent tool usage
- **Context management**: Conversation continuity
- **Response formatting**: Consistent user experience

## Open Questions Resolved

1. **Database choice**: PostgreSQL with SQLModel selected over alternatives
2. **Tool architecture**: 5 MCP tools with standardized patterns
3. **Backend framework**: FastAPI with Better Auth selected
4. **Agent integration**: Official OpenAI Agents SDK with custom configuration
5. **Authentication**: Better Auth with JWT tokens selected

## Next Steps

All research complete. Ready to proceed with Phase 1: Database & Data Models implementation.