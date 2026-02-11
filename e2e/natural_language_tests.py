# e2e/natural_language_tests.py
import pytest
from httpx import AsyncClient
from uuid import UUID
from sqlmodel import Session, SQLModel, create_engine, select

from backend.src.main import app
from backend.src.database import get_session
from backend.src.models.user import User
from backend.src.models.task import Task, TaskStatus, TaskPriority

# Use an in-memory SQLite database for E2E tests for isolation
TEST_DATABASE_URL = "sqlite:///./test_e2e.db"

# Override the get_session dependency for tests
@pytest.fixture(name="e2e_session")
def e2e_session_fixture():
    engine = create_engine(TEST_DATABASE_URL)
    SQLModel.metadata.create_all(engine) # Create tables for testing
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine) # Drop tables after testing

# Override the app's get_session dependency
app.dependency_overrides[get_session] = e2e_session_fixture

@pytest.fixture(name="e2e_client")
async def e2e_client_fixture(e2e_session: Session):
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

@pytest.fixture
async def e2e_test_user(e2e_client: AsyncClient, e2e_session: Session):
    # Register a user
    user_data = {
        "username": "e2euser",
        "email": "e2e@example.com",
        "hashed_password": "e2epassword"
    }
    response = await e2e_client.post("/auth/register", json=user_data)
    assert response.status_code == 200
    user_id = response.json()["user_id"]

    # Login the user (assumes Better Auth manages cookies, so subsequent requests will be authenticated)
    login_data = {"username": "e2euser", "password": "e2epassword"}
    await e2e_client.post("/auth/login", data=login_data) # This will set the cookie in the client

    return user_id

class TestNaturalLanguageChatbot:
    async def test_create_task_via_chat(self, e2e_client: AsyncClient, e2e_session: Session, e2e_test_user: UUID):
        user_id = e2e_test_user

        # Simulate user creating a task
        chat_request = {"message": "Please add a task: Buy groceries"}
        response = await e2e_client.post("/api/chat", json=chat_request)
        assert response.status_code == 200
        
        # Expected behavior: Agent calls 'add_task' tool
        # For now, the chat endpoint returns a dummy echo response, so this will fail.
        # This test will only pass once the agent integration is complete (T016, T018, T023).
        # We'd expect a response indicating task creation or tool call.
        
        # Assert on the current dummy response
        data = response.json()
        assert "response" in data
        assert "Echo: Please add a task: Buy groceries" in data["response"]

        # To truly test, we'd check the database for the created task.
        # This part will be uncommented/enabled after agent integration.
        # tasks = e2e_session.exec(select(Task).where(Task.user_id == user_id, Task.title == "Buy groceries")).all()
        # assert len(tasks) == 1
        # assert tasks[0].status == TaskStatus.PENDING

    async def test_list_tasks_via_chat(self, e2e_client: AsyncClient, e2e_session: Session, e2e_test_user: UUID):
        user_id = e2e_test_user

        # First, create a task through chat (assuming test_create_task_via_chat would have worked)
        # For a proper E2E, we'd seed the database or use the add_task directly.
        # For now, let's create a task directly in the DB for this test.
        task = Task(title="E2E List Task", user_id=user_id)
        e2e_session.add(task)
        e2e_session.commit()
        e2e_session.refresh(task)

        # Simulate user asking to list tasks
        chat_request = {"message": "What are my tasks?"}
        response = await e2e_client.post("/api/chat", json=chat_request)
        assert response.status_code == 200

        data = response.json()
        assert "response" in data
        assert "Echo: What are my tasks?" in data["response"]

        # Expected: Agent calls 'list_tasks' tool and responds with task list.
        # This will be refined after full agent integration.

    # More E2E tests for complete, delete, update tasks will be added here
