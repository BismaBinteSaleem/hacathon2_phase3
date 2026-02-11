# Tasks: Todo AI Chatbot (Phase 3)

**Branch**: `001-api-mcp` | **Date**: 2026-02-11 | **Plan**: [specs/001-api-mcp/plan.md](specs/001-api-mcp/plan.md)
**Feature**: Todo AI Chatbot (Phase 3) - Backend: FastAPI + OpenAI Agents SDK + MCP tools - Frontend: Next.js + ChatKit + Better Auth - Database: Neon PostgreSQL + SQLModel - 5 MCP Tools: add_task, list_tasks, complete_task, delete_task, update_task

## Summary

This document outlines the detailed, dependency-ordered tasks required to implement the Todo AI Chatbot, based on the approved design artifacts. Tasks are organized into phases, with clear descriptions, acceptance criteria, and file paths to guide implementation.

## Project Structure

Refer to `specs/001-api-mcp/plan.md` for the comprehensive project structure.

## Implementation Strategy

The implementation will follow a phased approach, prioritizing foundational elements before building out user-facing features. An MVP (Minimum Viable Product) will focus on core database and MCP tool functionality, followed by backend API integration, and finally frontend development.

- **MVP First**: Establish core backend functionality before complex UI.
- **Incremental Delivery**: Each phase aims to deliver a testable and functional increment of the system.
- **Test-Driven Development**: Where applicable, tests will be written before or alongside implementation.

## Task Dependencies and Execution Order

Tasks are ordered sequentially within phases. Dependencies between user stories are indicated. Parallel execution opportunities are marked with `[P]`.

### Overall Flow

1.  **Phase 1: Setup**
2.  **Phase 2: Foundational**
3.  **Phase 3: Database & Data Models (US1)**
4.  **Phase 4: MCP Server Implementation (US2)**
5.  **Phase 5: FastAPI Backend (US3)**
6.  **Phase 6: OpenAI Agent Configuration (US4)**
7.  **Phase 7: Frontend Implementation (US5)**
8.  **Phase 8: Testing (US6)**
9.  **Phase 9: Deployment (US7)**
10. **Phase 10: Documentation (US8)**

## Phase 1: Setup

**Goal**: Initialize project environments and basic infrastructure.

-   [X] T001 Create Neon database
    -   **Description**: Create a new project and database instance on Neon PostgreSQL. This involves configuring basic connection settings.
    -   **Acceptance Criteria**:
        -   Neon project is created successfully.
        -   A dedicated database for the chatbot exists.
        -   Connection string is available for development.
        -   Initial access roles are configured.
        -   The database is accessible from the development environment.
    -   **Dependencies**: None
    -   **Complexity**: S
    -   **Files to create/modify**: `N/A` (external setup)
-   [X] T002 [P] Next.js project init in `frontend/`
    -   **Description**: Initialize a new Next.js project within the `frontend/` directory. This sets up the basic structure for the user interface.
    -   **Acceptance Criteria**:
        -   A new Next.js project is scaffolded in `frontend/`.
        -   Basic Next.js development server can be started.
        -   `package.json` and other config files are present.
        -   Frontend directory structure is established.
        -   Initial dependencies are installed.
    -   **Dependencies**: None
    -   **Complexity**: S
    -   **Files to create/modify**: `frontend/package.json`, `frontend/next.config.js`, `frontend/src/...`

## Phase 2: Foundational

**Goal**: Set up core backend services and MCP server initialization, establishing prerequisites for user stories.

-   [X] T003 SQLModel setup in `backend/`
    -   **Description**: Configure SQLModel in the `backend/` application for ORM functionalities. This includes setting up the engine and session management.
    -   **Acceptance Criteria**:
        -   SQLModel engine is initialized.
        -   Database session management is functional.
        -   Basic connection test passes.
        -   Configuration aligns with `data-model.md`.
        -   SQLModel dependencies are added to `pyproject.toml`.
    -   **Dependencies**: T001
    -   **Complexity**: S
    -   **Files to create/modify**: `backend/pyproject.toml`, `backend/src/database.py`, `backend/src/__init__.py`
-   [X] T004 [P] Initialize MCP server in `backend/`
    -   **Description**: Set up the initial structure for the MCP server. This involves configuring the MCP SDK and preparing for tool registration.
    -   **Acceptance Criteria**:
        -   MCP SDK is integrated into the backend project.
        -   Basic MCP server instance can be initialized.
        -   Logging and configuration for MCP are set up.
        -   No tools are registered yet, but the framework is ready.
        -   Dependencies are added to `pyproject.toml`.
    -   **Dependencies**: None
    -   **Complexity**: S
    -   **Files to create/modify**: `backend/pyproject.toml`, `backend/src/mcp_server.py`, `backend/src/__init__.py`

## Phase 3: Database & Data Models (US1)

**Goal**: Implement the core data models for Task, Conversation, and Message, along with Alembic migrations.

-   [X] T005 [P] [US1] Create Task model in `backend/src/models/task.py`
    -   **Description**: Define the SQLModel `Task` entity with all specified fields, validation rules, and relationships as per `data-model.md`.
    -   **Acceptance Criteria**:
        -   `Task` model class is defined with `id`, `title`, `description`, `status`, `priority`, `due_date`, `created_at`, `updated_at`, `user_id`.
        -   Enums for `TaskStatus` and `TaskPriority` are implemented.
        -   Relationships (e.g., `user_id`) are correctly defined.
        -   Model aligns with `data-model.md` specification.
        -   Basic Pydantic validation is working.
    -   **Dependencies**: T003
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/models/task.py`
-   [X] T006 [P] [US1] Create Conversation & Message models in `backend/src/models/conversation.py`, `backend/src/models/message.py`
    -   **Description**: Define the SQLModel `Conversation` and `Message` entities, including their fields, relationships, and validation rules from `data-model.md`.
    -   **Acceptance Criteria**:
        -   `Conversation` model class defined with `id`, `user_id`, `title`, `created_at`, `updated_at`, `status`, `last_message_at`.
        -   `Message` model class defined with `id`, `conversation_id`, `user_id`, `content`, `tool_usage`, `is_assistant`, `created_at`, `sequence`.
        -   Relationships between `Conversation` and `Message` are correctly set up.
        -   Models align with `data-model.md` specification.
        -   UUID primary keys are configured.
    -   **Dependencies**: T003
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/models/conversation.py`, `backend/src/models/message.py`
-   [X] T007 [US1] Alembic migrations setup in `backend/alembic/` (Note: Requires a running PostgreSQL database to auto-generate migrations.)
    -   **Description**: Initialize Alembic for database migrations and generate the first migration script based on the defined SQLModel models.
    -   **Acceptance Criteria**:
        -   Alembic is initialized and configured.
        -   An initial migration script is generated with all current models.
        -   Migration can be successfully applied to the database.
        -   Database schema reflects the `Task`, `Conversation`, `Message` tables.
        -   Alembic commands are added to `pyproject.toml` or a `Makefile`.
    -   **Dependencies**: T005, T006
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/alembic.ini`, `backend/alembic/env.py`, `backend/alembic/versions/initial_schema.py`

## Phase 4: MCP Server Implementation (US2)

**Goal**: Develop and integrate the five required MCP tools (`add_task`, `list_tasks`, `complete_task`, `delete_task`, `update_task`) with database operations.

-   [X] T008 [P] [US2] Implement `add_task` tool in `backend/src/services/mcp_tools.py`
    -   **Description**: Create the MCP tool to add new todo tasks, interacting with the `Task` model and ensuring proper validation and database insertion.
    -   **Acceptance Criteria**:
        -   `add_task` tool class is defined, implementing MCP tool interface.
        -   Tool successfully creates a new `Task` entry in the database.
        -   Input validation (e.g., `title` not empty) is enforced.
        -   Returns a standardized success response.
        -   Error handling for database failures is present.
    -   **Dependencies**: T004, T007
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/services/mcp_tools.py`
-   [X] T009 [P] [US2] Implement `list_tasks` tool in `backend/src/services/mcp_tools.py`
    -   **Description**: Develop the MCP tool to retrieve a list of tasks, supporting filtering by status or priority.
    -   **Acceptance Criteria**:
        -   `list_tasks` tool class is defined.
        -   Tool retrieves tasks from the database.
        -   Supports filtering by `status` and `priority`.
        -   Returns a list of `Task` objects.
        -   Handles cases where no tasks are found.
    -   **Dependencies**: T004, T007
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/services/mcp_tools.py`
-   [X] T010 [P] [US2] Implement `complete_task` tool in `backend/src/services/mcp_tools.py`
    -   **Description**: Create the MCP tool to mark a task as completed, updating its status in the database.
    -   **Acceptance Criteria**:
        -   `complete_task` tool class is defined.
        -   Tool updates the status of a specified task to 'completed'.
        -   Handles cases where the task ID is not found.
        -   Returns success upon update, or an error if not found.
        -   Database transaction ensures atomicity.
    -   **Dependencies**: T004, T007
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/services/mcp_tools.py`
-   [X] T011 [P] [US2] Implement `delete_task` tool in `backend/src/services/mcp_tools.py`
    -   **Description**: Develop the MCP tool to permanently remove a task from the database.
    -   **Acceptance Criteria**:
        -   `delete_task` tool class is defined.
        -   Tool removes the specified task from the database.
        -   Handles cases where the task ID is not found.
        -   Returns confirmation of deletion, or error if not found.
        -   Ensures related entries (e.g., in junction tables) are handled.
    -   **Dependencies**: T004, T007
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/services/mcp_tools.py`
-   [X] T012 [P] [US2] Implement `update_task` tool in `backend/src/services/mcp_tools.py`
    -   **Description**: Implement the MCP tool to modify various fields of an existing task (e.g., title, description, priority).
    -   **Acceptance Criteria**:
        -   `update_task` tool class is defined.
        -   Tool updates the specified fields of a task in the database.
        -   Input validation for updated fields is applied.
        -   Handles cases where the task ID is not found.
        -   `updated_at` timestamp is correctly updated.
    -   **Dependencies**: T004, T007
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/services/mcp_tools.py`
-   [X] T013 [US2] MCP tool error handling in `backend/src/services/mcp_tools.py`
    -   **Description**: Implement robust error handling for all MCP tools, ensuring consistent error responses and logging.
    -   **Acceptance Criteria**:
        -   Tools return consistent error formats as defined in `contracts/api-contracts.md`.
        -   Specific error codes are used for common failure scenarios (e.g., `NOT_FOUND`, `INVALID_INPUT`).
        -   Errors are logged with appropriate severity.
        -   Tool execution failures do not crash the MCP server.
        -   User-friendly error messages are generated where appropriate.
    -   **Dependencies**: T008, T009, T010, T011, T012
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/services/mcp_tools.py`, `backend/src/utils/errors.py`

## Phase 5: FastAPI Backend (US3)

**Goal**: Build the FastAPI application with authentication, the main chat endpoint, and integration with OpenAI Agents SDK and MCP tools.

-   [X] T014 [P] [US3] FastAPI app structure in `backend/src/main.py`, `backend/src/api/`
    -   **Description**: Set up the basic FastAPI application, including routing, middleware, and dependency injection.
    -   **Acceptance Criteria**:
        -   FastAPI app instance is created in `backend/src/main.py`.
        -   Basic routing (e.g., `/health`) is functional.
        -   Middleware for logging and error handling is configured.
        -   Project structure for API endpoints is established in `backend/src/api/`.
        -   Dependencies are added to `pyproject.toml`.
    -   **Dependencies**: T003
    -   **Complexity**: S
    -   **Files to create/modify**: `backend/src/main.py`, `backend/src/api/__init__.py`, `backend/src/api/health.py`
-   [X] T015 [US3] Better Auth integration in `backend/src/auth/`
    -   **Description**: Integrate Better Auth for secure user authentication and authorization, configuring it with the PostgreSQL backend.
    -   **Acceptance Criteria**:
        -   Better Auth is configured and integrated with FastAPI.
        -   User registration and login endpoints are functional.
        -   JWT token generation and validation are working.
        -   Authentication middleware protects API endpoints.
        -   User data is stored and retrieved from PostgreSQL.
    -   **Dependencies**: T014, T007
    -   **Complexity**: L
    -   **Files to create/modify**: `backend/src/auth/__init__.py`, `backend/src/auth/config.py`, `backend/src/auth/routes.py`, `backend/src/models/user.py`
-   [X] T016 [US3] Chat endpoint skeleton in `backend/src/api/chat.py`
    -   **Description**: Create the basic `/api/chat` endpoint, ready to receive user messages and return responses. This will handle message parsing and initial response structure.
    -   **Acceptance Criteria**:
        -   `/api/chat` endpoint is defined and accessible.
        -   Accepts `user_id`, `conversation_id`, `message` as input.
        -   Returns a basic placeholder response.
        -   Input validation for chat requests is applied.
        -   CORS headers are configured.
    -   **Dependencies**: T014, T015
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/api/chat.py`
-   [X] T017 [US3] OpenAI Agents SDK integration in `backend/src/services/openai_agent.py`
    -   **Description**: Integrate the OpenAI Agents SDK into the FastAPI application, setting up the client and preparing for agent configuration.
    -   **Acceptance Criteria**:
        -   OpenAI Agents SDK is imported and configured.
        -   OpenAI API key is securely loaded.
        -   A basic agent instance can be created.
        -   Placeholder for system prompt and tool definitions is present.
        -   Dependencies are added to `pyproject.toml`.
    -   **Dependencies**: T014
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/services/openai_agent.py`, `backend/pyproject.toml`
-   [X] T018 [US3] Connect MCP tools to agent in `backend/src/services/openai_agent.py`
    -   **Description**: Connect the previously implemented MCP tools (add_task, list_tasks, etc.) to the OpenAI agent, making them available for agent use.
    -   **Acceptance Criteria**:
        -   All 5 MCP tools are registered with the OpenAI agent.
        -   Agent can recognize and call these tools based on input.
        -   Tool schemas are correctly provided to the agent.
        -   Basic test call to an MCP tool via the agent succeeds.
        -   Error handling for tool calls through the agent is implemented.
    -   **Dependencies**: T013, T017
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/services/openai_agent.py`
-   [X] T019 [US3] Conversation history loading in `backend/src/services/conversation_manager.py`
    -   **Description**: Implement logic to load and manage conversation history from the database for the agent to maintain context.
    -   **Acceptance Criteria**:
        -   Functionality to retrieve messages for a given `conversation_id` is implemented.
        -   Conversation history is formatted for the OpenAI agent.
        -   Handles large conversation histories efficiently (e.g., pagination or summarization).
        -   Integrates with the `Conversation` and `Message` models.
        -   New messages are persisted to the database.
    -   **Dependencies**: T006, T016
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/services/conversation_manager.py`, `backend/src/api/chat.py`
-   [X] T020 [US3] Request/response logging in `backend/src/middleware/logging.py`
    -   **Description**: Implement comprehensive logging for all incoming requests and outgoing responses in the FastAPI application.
    -   **Acceptance Criteria**:
        -   Custom logging middleware is created.
        -   Every API request is logged (e.g., method, path, client IP).
        -   Every API response is logged (e.g., status code, response time).
        -   Sensitive information (e.g., API keys, passwords) is not logged.
        -   Logs are formatted consistently and include correlation IDs.
    -   **Dependencies**: T014
    -   **Complexity**: S
    -   **Files to create/modify**: `backend/src/middleware/logging.py`, `backend/src/main.py`

## Phase 6: OpenAI Agent Configuration (US4)

**Goal**: Fine-tune the OpenAI agent's behavior, system prompt, and context-building capabilities for optimal performance in todo management.

-   [X] T021 [US4] System prompt in `backend/src/config/agent_prompts.py`
    -   **Description**: Craft a detailed system prompt for the OpenAI agent, defining its role, personality, and instructions for using the available MCP tools.
    -   **Acceptance Criteria**:
        -   System prompt is defined in a dedicated configuration file.
        -   Clearly instructs the agent on its role as a todo assistant.
        -   Provides guidelines for when and how to use `add_task`, `list_tasks`, `complete_task`, `delete_task`, `update_task`.
        -   Includes instructions for handling ambiguities and clarifying user intent.
        -   Defines the agent's desired tone and response style.
    -   **Dependencies**: T018
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/config/agent_prompts.py`, `backend/src/services/openai_agent.py`
-   [X] T022 [US4] Tool usage instructions in `backend/src/config/agent_prompts.py`
    -   **Description**: Provide explicit instructions within the system prompt or agent configuration on how the OpenAI agent should interpret user requests to invoke specific MCP tools.
    -   **Acceptance Criteria**:
        -   Instructions guide the agent on parameter extraction for each tool.
        -   Agent correctly identifies user intent for each CRUD operation.
        -   Agent can ask clarifying questions if tool parameters are ambiguous or missing.
        -   Prioritization rules for tool usage (if any) are defined.
        -   Handles scenarios where no tool is appropriate.
    -   **Dependencies**: T021
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/config/agent_prompts.py`, `backend/src/services/openai_agent.py`
-   [X] T023 [US4] Context builder in `backend/src/services/context_builder.py`
    -   **Description**: Implement a component responsible for building the full conversation context for the OpenAI agent, including messages, retrieved tasks, and user preferences.
    -   **Acceptance Criteria**:
        -   `context_builder` module is created.
        -   Combines current message, historical messages, and relevant tasks into a single context.
        -   Handles token limits by summarizing older parts of the conversation if necessary.
        -   Integrates with `conversation_manager.py` to fetch history.
        -   Provides a structured input to the OpenAI agent.
    -   **Dependencies**: T019, T022
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/src/services/context_builder.py`, `backend/src/api/chat.py`, `backend/src/services/openai_agent.py`

## Phase 7: Frontend Implementation (US5)

**Goal**: Develop the Next.js frontend with ChatKit, UI components for chat, and integration with the backend API.

-   [X] T024 [P] [US5] ChatKit setup in `frontend/src/app/layout.tsx`
    -   **Description**: Integrate ChatKit into the Next.js project to provide a robust and extensible chat interface foundation.
    -   **Acceptance Criteria**:
        -   ChatKit library is installed and configured.
        -   Basic ChatKit component is rendered in the application.
        -   Chat window is visible and interactive.
        -   ChatKit dependencies are added to `package.json`.
        -   Initial ChatKit provider is set up.
    -   **Dependencies**: T002
    -   **Complexity**: S
    -   **Files to create/modify**: `frontend/package.json`, `frontend/src/app/layout.tsx`, `frontend/src/components/chat_ui.tsx`
-   [X] T025 [P] [US5] OpenAI domain allowlist in `frontend/next.config.js`
    -   **Description**: Configure Next.js to allow images and resources from OpenAI domains to be displayed in the frontend, preventing security errors.
    -   **Acceptance Criteria**:
        -   `images.domains` in `next.config.js` includes necessary OpenAI domains.
        -   No domain-related image loading errors occur for OpenAI content.
        -   Configuration is correctly applied after recompiling.
        -   Other necessary security configurations related to external domains are considered.
        -   The change is documented.
    -   **Dependencies**: T002
    -   **Complexity**: S
    -   **Files to create/modify**: `frontend/next.config.js`
-   [X] T026 [US5] Chat UI components in `frontend/src/components/chat/`
    -   **Description**: Develop the essential UI components for the chat interface, including message display, input field, and conversation list.
    -   **Acceptance Criteria**:
        -   `MessageBubble` component for displaying individual messages (user/assistant) is created.
        -   `ChatInput` component for typing and sending messages is functional.
        -   `ConversationList` component for displaying active conversations is implemented.
        -   Components are styled consistently.
        -   Basic interactivity (e.g., sending a message) is present.
    -   **Dependencies**: T024
    -   **Complexity**: M
    -   **Files to create/modify**: `frontend/src/components/chat/MessageBubble.tsx`, `frontend/src/components/chat/ChatInput.tsx`, `frontend/src/components/chat/ConversationList.tsx`
-   [X] T027 [US5] API integration in `frontend/src/services/api.ts`
    -   **Description**: Implement service layer in the frontend to interact with the FastAPI backend API for sending chat messages and managing tasks.
    -   **Acceptance Criteria**:
        -   API client (e.g., `axios` or `fetch`) is configured.
        -   Functions for sending messages to `/api/chat` are implemented.
        -   Functions for task management endpoints (create, list, update, delete) are created.
        -   Handles API responses and errors.
        -   Authentication tokens are sent with requests.
    -   **Dependencies**: T026, T016
    -   **Complexity**: M
    -   **Files to create/modify**: `frontend/src/services/api.ts`, `frontend/src/hooks/useChat.ts`
-   [X] T028 [US5] Error handling UI in `frontend/src/components/ErrorDisplay.tsx`
    -   **Description**: Develop UI components and logic to gracefully display API errors, network issues, and other application-level errors to the user.
    -   **Acceptance Criteria**:
        -   An `ErrorDisplay` component is created.
        -   User-friendly error messages are shown for common API errors (e.g., network down, invalid input).
        -   Error states are visually distinct (e.g., red banners).
        -   Error details are logged to the console for debugging.
        -   Retrying mechanism or user guidance is provided where appropriate.
    -   **Dependencies**: T027
    -   **Complexity**: M
    -   **Files to create/modify**: `frontend/src/components/ErrorDisplay.tsx`, `frontend/src/services/api.ts`
-   [X] T029 [US5] Better Auth client in `frontend/src/auth/`
    -   **Description**: Implement the client-side authentication logic for Better Auth, handling user login, logout, and token management.
    -   **Acceptance Criteria**:
        -   Client-side authentication library or custom logic is implemented.
        -   User can log in and out successfully.
        -   Authentication tokens are securely stored (e.g., http-only cookies, local storage).
        -   Token refresh mechanism (if applicable) is implemented.
        -   Protected routes are only accessible to authenticated users.
    -   **Dependencies**: T027, T015
    -   **Complexity**: M
    -   **Files to create/modify**: `frontend/src/auth/index.ts`, `frontend/src/auth/context.tsx`, `frontend/src/pages/login.tsx`
-   [X] T030 [US5] Tool call indicators in `frontend/src/components/chat/MessageBubble.tsx`
    -   **Description**: Implement visual indicators within the chat UI to show when the AI agent is making a tool call and its outcome.
    -   **Acceptance Criteria**:
        -   A loading indicator appears when a tool call is in progress.
        -   Success/failure of tool calls is clearly indicated (e.g., subtle icons, text).
        -   Output of tool calls is displayed if relevant to the user.
        -   Integrates with `MessageResponse` to parse `tool_usage` data.
        -   Does not clutter the chat interface.
    -   **Dependencies**: T026, T016
    -   **Complexity**: M
    -   **Files to create/modify**: `frontend/src/components/chat/MessageBubble.tsx`

## Phase 8: Testing (US6)

**Goal**: Ensure the quality and reliability of the application through comprehensive unit, integration, and end-to-end tests.

-   [X] T031 [P] [US6] MCP tools unit tests in `backend/tests/unit/mcp_tools/`
    -   **Description**: Write unit tests for each of the five MCP tools, verifying their individual logic and interaction with mocked database operations.
    -   **Acceptance Criteria**:
        -   Dedicated test files for each MCP tool are created.
        -   All major functionalities of `add_task`, `list_tasks`, `complete_task`, `delete_task`, `update_task` are covered.
        -   Mocks are used for database interactions to isolate tool logic.
        -   Edge cases and error scenarios for each tool are tested.
        -   Tests run successfully and achieve high code coverage for the tools.
    -   **Dependencies**: T013
    -   **Complexity**: M
    -   **Files to create/modify**: `backend/tests/unit/mcp_tools/test_add_task.py`, `backend/tests/unit/mcp_tools/test_list_tasks.py`, `backend/tests/unit/mcp_tools/test_update_task.py`, `backend/tests/unit/mcp_tools/test_delete_task.py`, `backend/tests/unit/mcp_tools/test_complete_task.py`
-   [X] T032 [P] [US6] Chat API integration tests in `backend/tests/integration/api/`
    -   **Description**: Develop integration tests for the FastAPI chat endpoint and task management endpoints, ensuring they correctly interact with the database and MCP tools.
    -   **Acceptance Criteria**:
        -   Integration test suite for `/api/chat` is created.
        -   Tests cover sending messages and receiving agent responses.
        -   Verifies persistence of conversations and messages in the database.
        -   Tests for task management endpoints (create, list, update, delete) are included.
        -   Uses a test database (e.g., `testcontainers`) to ensure isolation.
    -   **Dependencies**: T020
    -   **Complexity**: L
    -   **Files to create/modify**: `backend/tests/integration/api/test_chat_api.py`, `backend/tests/integration/api/test_task_api.py`
-   [X] T033 [US6] Natural language E2E tests in `e2e/natural_language_tests.py`
    -   **Description**: Create end-to-end tests that simulate natural language interactions with the chatbot, verifying the AI's ability to interpret commands and execute tools.
    -   **Acceptance Criteria**:
        -   E2E test suite uses a natural language input mechanism (e.g., directly to the chat API).
        -   Tests scenarios like "create a task", "list my tasks", "complete task X".
        -   Verifies the final state of the database after complex interactions.
        -   Asserts the correctness of agent responses.
        -   Covers various user intents and edge cases.
    -   **Dependencies**: T023, T032
    -   **Complexity**: L
    -   **Files to create/modify**: `e2e/natural_language_tests.py`
-   [X] T034 [P] [US6] Frontend component tests in `frontend/src/components/**/*.test.tsx`
    -   **Description**: Write unit and integration tests for key frontend UI components (e.g., `MessageBubble`, `ChatInput`, `ConversationList`) using a suitable framework (e.g., Jest, React Testing Library).
    -   **Acceptance Criteria**:
        -   Test files are created for core chat UI components.
        -   Components render correctly with various props.
        -   User interactions (e.g., typing, clicking) are simulated and verified.
        -   Accessibility checks are included.
        -   Tests ensure components display correct data from mocked API responses.
    -   **Dependencies**: T030
    -   **Complexity**: M
    -   **Files to create/modify**: `frontend/src/components/chat/MessageBubble.test.tsx`, `frontend/src/components/chat/ChatInput.test.tsx`, `frontend/src/components/chat/ConversationList.test.tsx`

## Phase 9: Deployment (US7)

**Goal**: Deploy the backend and frontend applications to their respective cloud platforms and establish production-level end-to-end testing.

-   [X] T035 [US7] Backend to Railway/Render in `backend/`
    -   **Description**: Configure and deploy the FastAPI backend application to a cloud platform like Railway or Render, ensuring it's accessible and scalable.
    -   **Acceptance Criteria**:
        -   Backend application is successfully deployed.
        -   Environment variables (e.g., `DATABASE_URL`, `OPENAI_API_KEY`) are securely configured.
        -   Application scales appropriately under load.
        -   Health check endpoint (`/health`) returns healthy.
        -   A custom domain (if applicable) is configured.
    -   **Dependencies**: T032
    -   **Complexity**: L
    -   **Files to create/modify**: `backend/Dockerfile`, `backend/railway.json` (or similar for Render)
-   [X] T036 [US7] Frontend to Vercel in `frontend/`
    -   **Description**: Deploy the Next.js frontend application to Vercel, ensuring it can connect to the deployed backend.
    -   **Acceptance Criteria**:
        -   Frontend application is successfully deployed to Vercel.
        -   Connects to the deployed backend API.
        -   All frontend features are functional in the production environment.
        -   Custom domain (if applicable) is configured.
        -   Build process on Vercel completes without errors.
    -   **Dependencies**: T034, T035
    -   **Complexity**: M
    -   **Files to create/modify**: `frontend/vercel.json` (or similar)
-   [X] T037 [US7] Production E2E testing in `e2e/production_tests.py`
    -   **Description**: Create end-to-end tests specifically for the deployed production environment, verifying full system functionality from the user's perspective.
    -   **Acceptance Criteria**:
        -   E2E tests target the deployed backend and frontend.
        -   Covers critical user flows (e.g., login, create task via chat, view tasks).
        -   Automated tests run against the production URL.
        -   Alerting is configured for production E2E test failures.
        -   Ensures overall system health and responsiveness.
    -   **Dependencies**: T036, T033
    -   **Complexity**: L
    -   **Files to create/modify**: `e2e/production_tests.py`

## Phase 10: Documentation (US8)

**Goal**: Create a comprehensive `README.md` that guides developers and users through setup, usage, and deployment.

-   [X] T038 [US8] Comprehensive README in `README.md`
    -   **Description**: Update the main `README.md` file with detailed instructions for setting up the project, running the backend and frontend, deployment, and API usage.
    -   **Acceptance Criteria**:
        -   `README.md` includes project overview and motivation.
        -   Clear setup instructions for both backend and frontend.
        -   Detailed guide for running the development servers.
        -   Instructions for running tests.
        -   Deployment guides for Railway/Render (backend) and Vercel (frontend).
        -   API documentation links and basic usage examples.
        -   Troubleshooting section is included.
        -   Includes contribution guidelines and license information.
    -   **Dependencies**: All prior phases
    -   **Complexity**: M
    **Files to create/modify**: `README.md`

## Dependencies

-   **US1 (Database & Data Models)** depends on **Phase 2 (Foundational)**
-   **US2 (MCP Server Implementation)** depends on **US1 (Database & Data Models)**
-   **US3 (FastAPI Backend)** depends on **US2 (MCP Server Implementation)**
-   **US4 (OpenAI Agent Configuration)** depends on **US3 (FastAPI Backend)**
-   **US5 (Frontend Implementation)** depends on **US3 (FastAPI Backend)**
-   **US6 (Testing)** depends on **US5 (Frontend Implementation)**, **US4 (OpenAI Agent Configuration)**
-   **US7 (Deployment)** depends on **US6 (Testing)**
-   **US8 (Documentation)** depends on **All prior phases**

## Parallel Execution Examples

-   **Backend & Frontend Setup**: T001 (Neon DB) and T002 (Next.js init) can run in parallel.
-   **Database Models**: T005 (Task Model) and T006 (Conversation & Message Models) can be developed in parallel after T003 (SQLModel setup).
-   **MCP Tools**: T008-T012 (Individual MCP tools) can be developed in parallel after T007 (Alembic setup).
-   **Backend API Endpoints**: T014 (FastAPI structure) and T015 (Better Auth) can be started in parallel.
-   **Frontend Components & API Integration**: T026 (Chat UI components), T027 (API integration), and T029 (Better Auth client) can be developed concurrently after T025 (OpenAI domain allowlist).
-   **Unit Tests**: T031 (MCP tools unit tests) and T034 (Frontend component tests) can be executed in parallel after their respective components are implemented.

## Independent Test Criteria for Each User Story

-   **US1 (Database & Data Models)**: Verify database schema integrity, model relationships, and successful application of migrations.
-   **US2 (MCP Server Implementation)**: All 5 MCP tools function correctly with mocked and real database interactions, returning expected outputs and handling errors gracefully.
-   **US3 (FastAPI Backend)**: The `/api/chat` endpoint accepts messages, authenticates users, integrates with the agent, and persists conversation data. Task management endpoints are fully functional.
-   **US4 (OpenAI Agent Configuration)**: The agent correctly interprets natural language, invokes appropriate MCP tools, and provides relevant responses, maintaining conversation context.
-   **US5 (Frontend Implementation)**: The chat UI is responsive, displays messages correctly, allows user input, integrates with the backend API, and handles authentication.
-   **US6 (Testing)**: All unit, integration, and E2E tests pass, demonstrating high code quality and system functionality.
-   **US7 (Deployment)**: Both backend and frontend are successfully deployed and accessible in production, and production E2E tests pass.
-   **US8 (Documentation)**: The `README.md` is comprehensive, accurate, and enables a new developer to set up, run, and deploy the project.

## Suggested MVP Scope

The suggested MVP scope would include **Phase 1 (Setup)**, **Phase 2 (Foundational)**, **Phase 3 (Database & Data Models)**, and **Phase 4 (MCP Server Implementation)**. This establishes the core backend logic and data persistence, allowing for a functional (though headless) system to manage todo tasks via direct MCP tool calls or a command-line interface.
