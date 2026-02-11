# Todo AI Chatbot

## Project Overview

This project implements a stateless AI chatbot for managing todo tasks through natural language. It leverages a FastAPI backend, OpenAI Agents SDK, and custom MCP (Micro-Capability Protocol) tools to provide a conversational interface for CRUD operations on todo items. The data is persisted in a Neon Serverless PostgreSQL database using SQLModel as the ORM. The frontend is built with Next.js and integrates with OpenAI ChatKit for a rich chat user interface.

## Features

-   **Natural Language Task Management**: Create, list, complete, update, and delete todo tasks using conversational commands.
-   **Stateless Backend**: Ensures scalability and resilience by persisting all conversation and task data to the database.
-   **Micro-Capability Protocol (MCP) Tools**: Custom Python tools for database interactions, exposed to the AI agent.
-   **FastAPI Backend**: High-performance Python web framework for API endpoints.
-   **OpenAI Agents SDK**: Integrates with advanced AI models for agentic behavior and natural language understanding.
-   **Neon PostgreSQL**: Serverless PostgreSQL for scalable and reliable data storage.
-   **SQLModel ORM**: Type-safe ORM for Python models, integrating Pydantic and SQLAlchemy.
-   **Better Auth**: Secure authentication and authorization for API access.
-   **Next.js Frontend**: Modern React framework for building the user interface.
-   **OpenAI ChatKit**: Provides a robust and customizable chat UI.
-   **Comprehensive Testing**: Unit, integration, and end-to-end tests for both backend and frontend.
-   **Containerization**: Docker support for backend deployment.
-   **Deployment Ready**: Configurations for Vercel (frontend) and Railway/Render (backend).

## Project Structure

```
├── .env                  # Environment variables for backend
├── .gitignore            # Git ignore rules
├── pyproject.toml        # Python project configuration and dependencies (uv)
├── uv.lock               # uv lock file for Python dependencies
├── backend/
│   ├── Dockerfile        # Dockerfile for backend deployment
│   ├── alembic/          # Alembic migrations directory
│   │   ├── versions/     # Migration scripts
│   │   └── env.py        # Alembic environment script
│   ├── alembic.ini       # Alembic configuration
│   └── src/
│       ├── api/          # FastAPI API endpoints (health, chat)
│       ├── auth/         # Better Auth configuration and routes
│       ├── config/       # Agent prompts and other configurations
│       ├── database.py   # Database engine and session management
│       ├── models/       # SQLModel definitions (User, Task, Conversation, Message)
│       ├── middleware/   # Custom FastAPI middleware (e.g., logging)
│       ├── services/     # Business logic, MCP tools, OpenAI agent integration, Conversation Manager
│       └── utils/        # Utility functions (e.g., password hashing, error handling)
├── frontend/
│   ├── .env.local        # Environment variables for frontend
│   ├── next.config.ts    # Next.js configuration
│   ├── package.json      # Frontend dependencies
│   ├── public/           # Static assets
│   ├── src/              # Frontend source code
│   │   ├── app/          # Next.js App Router root layout
│   │   ├── auth/         # Client-side authentication logic
│   │   ├── components/   # Reusable React components (chat UI)
│   │   ├── services/     # Frontend API integration
│   │   └── ...           # Other Next.js specific files
├── e2e/                  # End-to-end tests (natural language, production)
├── specs/                # Project specifications, plans, and tasks
└── README.md             # This file
```

## Setup Instructions

### Prerequisites

-   **Python 3.11+**: Ensure you have Python installed.
-   **Node.js & npm**: For frontend development.
-   **uv**: Python package manager (`pip install uv`).
-   **Git**: For version control.
-   **Neon PostgreSQL Account**: Create a free account at [neon.tech](https://neon.tech/).
-   **OpenAI API Key**: Obtain one from [OpenAI](https://platform.openai.com/).
-   **OpenAI ChatKit Agent ID**: Create and configure an agent in OpenAI's Agent Builder and obtain its ID.
-   **Docker** (Optional, for local backend development/testing with PostgreSQL).

### 1. Clone the Repository

```bash
git clone https://github.com/your-repo/todo-ai-chatbot.git # Replace with actual repo URL
cd todo-ai-chatbot
```

### 2. Backend Setup

#### a. Environment Variables

Create a `.env` file in the project root with the following:

```env
# Database Configuration (replace with your Neon PostgreSQL connection string)
DATABASE_URL="postgresql+asyncpg://user:password@host:port/dbname"

# OpenAI Configuration
OPENAI_API_KEY="sk-your-openai-api-key-here"

# Better Auth Secret (generate a strong random string)
BETTER_AUTH_SECRET="your-super-secret-key-for-auth"

# Optional: FastAPI App Settings
APP_HOST="0.0.0.0"
APP_PORT="8000"
APP_ENV="development"
```
**Important**: Ensure your `DATABASE_URL` uses `postgresql+asyncpg://` as the driver. For Alembic migrations to work, you will also need to have `psycopg2-binary` installed (`uv sync` will handle this).

#### b. Install Dependencies

```bash
uv sync
```

#### c. Database Migrations

**Note**: You need a running PostgreSQL instance accessible via `DATABASE_URL` for migrations.

1.  **Initialize Alembic** (already done during project setup, if `backend/alembic/` exists):
    If `backend/alembic.ini` and `backend/alembic/env.py` are not configured or are in the wrong place, refer to the `specs/001-api-mcp/tasks.md` `T007` for setup steps.

2.  **Generate Initial Migration** (if not already generated):
    Navigate to the `backend/` directory and run:
    ```bash
    uv run alembic revision --autogenerate -m "Initial schema"
    ```
    This command requires a connection to your PostgreSQL database to compare models with the current schema. If you encounter connection errors, ensure your PostgreSQL server is running and `DATABASE_URL` is correct and accessible.

3.  **Apply Migrations**:
    ```bash
    uv run alembic upgrade head
    ```

### 3. Frontend Setup

#### a. Environment Variables

Create a `frontend/.env.local` file with the following:

```env
# Your OpenAI ChatKit Agent ID
NEXT_PUBLIC_CHATKIT_AGENT_ID="ag_your_chatkit_agent_id_here"

# Backend API URL (if different from default localhost)
NEXT_PUBLIC_API_BASE_URL="http://localhost:8000" # Or your deployed backend URL
```

#### b. Install Dependencies

Navigate to the `frontend/` directory and run:

```bash
npm install
```

### 4. Running Development Servers

#### a. Run Backend

From the project root:

```bash
uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload
```
This will start the FastAPI server on `http://localhost:8000`.

#### b. Run Frontend

From the `frontend/` directory:

```bash
npm run dev
```
This will start the Next.js development server on `http://localhost:3000`.

## Testing

### Backend Tests

Navigate to the project root and run:

```bash
uv run pytest backend/tests/unit/
uv run pytest backend/tests/integration/
```

### Frontend Tests

Navigate to the `frontend/` directory and run:

```bash
npm test # Assuming Jest/React Testing Library setup
```

### End-to-End (E2E) Tests

**Natural Language E2E Tests**:
From the project root:
```bash
uv run pytest e2e/natural_language_tests.py
```

**Production E2E Tests** (Requires deployed backend and frontend, and configured `PROD_BACKEND_URL`, `PROD_FRONTEND_URL` environment variables):
From the project root:
```bash
uv run pytest e2e/production_tests.py
```
This will use Playwright. You might need to install Playwright browsers first: `uv run playwright install`.

## Deployment

### Backend (FastAPI to Railway/Render)

Refer to `backend/Dockerfile` for containerization. You can use platforms like Railway or Render to deploy this Docker image.
-   **Railway**: Connect your GitHub repository, configure `Dockerfile` build, and set environment variables.
-   **Render**: Similar process, linking GitHub repo and setting environment variables.

### Frontend (Next.js to Vercel)

Refer to `frontend/vercel.json` for Vercel-specific configurations.
-   **Vercel**: Connect your GitHub repository. Vercel automatically detects Next.js projects. Configure environment variables like `NEXT_PUBLIC_API_BASE_URL` and `NEXT_PUBLIC_CHATKIT_AGENT_ID` in Vercel project settings.

## API Documentation

The FastAPI backend automatically generates OpenAPI documentation. Once the backend is running, access it at:
-   **Swagger UI**: `http://localhost:8000/docs`
-   **ReDoc**: `http://localhost:8000/redoc`

## Troubleshooting

-   **Database Connection Refused**: Ensure your PostgreSQL server is running and accessible from your development machine or deployment environment. Check `DATABASE_URL` in `.env`.
-   **`psycopg2.OperationalError`**: Make sure `psycopg2-binary` is correctly installed (handled by `uv sync`) and the PostgreSQL server is running.
-   **`AttributeError: text_type`**: This was fixed by using `sqlalchemy.sql.sqltypes.Text`. Ensure your models are updated.
-   **Frontend API Calls Fail**: Verify `NEXT_PUBLIC_API_BASE_URL` in `frontend/.env.local` or Vercel environment variables points to the correct backend URL. Check browser console for CORS errors.
-   **OpenAI Agent Errors**: Ensure `OPENAI_API_KEY` and `NEXT_PUBLIC_CHATKIT_AGENT_ID` are correctly set.
-   **`alembic` command not found**: Ensure your Python virtual environment is active or use `uv run alembic ...`.

## Contribution Guidelines

1.  Fork the repository.
2.  Create a new branch (`git checkout -b feature/your-feature-name`).
3.  Make your changes.
4.  Write tests for your changes.
5.  Ensure all tests pass (`uv run pytest` for backend, `npm test` for frontend).
6.  Submit a Pull Request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details (if applicable).
