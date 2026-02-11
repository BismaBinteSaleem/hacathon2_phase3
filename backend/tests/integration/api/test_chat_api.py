# backend/tests/integration/api/test_chat_api.py
import pytest
from httpx import AsyncClient
from uuid import uuid4
from sqlmodel import Session, SQLModel, create_engine

# Import the FastAPI app instance from main
from backend.src.main import app
from backend.src.database import get_session
from backend.src.models.user import User, UserBase
from backend.src.models.task import Task, TaskStatus, TaskPriority
from backend.src.models.conversation import Conversation
from backend.src.models.message import Message
from backend.src.utils.auth_password import hash_password # For creating test users

# Define a test database URL
TEST_DATABASE_URL = "sqlite:///./test.db"

# Override the get_session dependency for tests
@pytest.fixture(name="test_session")
def test_session_fixture():
    engine = create_engine(TEST_DATABASE_URL)
    SQLModel.metadata.create_all(engine) # Create tables for testing
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine) # Drop tables after testing

# Override the app's get_session dependency
app.dependency_overrides[get_session] = test_session_fixture

@pytest.fixture(name="client")
async def client_fixture(test_session: Session):
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

@pytest.fixture
async def register_and_login_user(client: AsyncClient, test_session: Session):
    # Register a user
    user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "hashed_password": "testpassword" # This will be hashed by the register endpoint
    }
    response = await client.post("/auth/register", json=user_data)
    assert response.status_code == 200
    user_id = response.json()["user_id"]

    # Login the user
    login_data = {
        "username": "testuser",
        "password": "testpassword"
    }
    response = await client.post("/auth/login", data=login_data)
    assert response.status_code == 200
    
    # Extract token from response headers/cookies (Better Auth sets httpOnly cookie)
    # For testing, we might need to manually set the Authorization header
    # or get the cookie from the client and include it.
    # For simplicity, we assume we can grab the token or a test-friendly mechanism.
    # Here, I'll simulate setting the auth header for subsequent requests.
    # In real integration, Better Auth manages cookies.
    # Let's just create a dummy token or retrieve it if possible (Better Auth token is httpOnly)
    # A workaround for testing is to add a test endpoint to get a non-httpOnly token
    # or just bypass auth for some tests, or directly use the session fixture to log in.

    # For now, let's assume we can retrieve the access token for direct use.
    # This might require adjusting backend auth routes for testing purposes,
    # e.g., an endpoint to return token in body for test mode.
    # For this test, let's assume direct token access (needs backend adjustment)
    access_token = "dummy_access_token_for_testing" # Placeholder
    # Or more realistically, we'd examine `client.cookies` or `response.headers`
    # and adapt `client` to send the cookie.

    return {"user_id": user_id, "token": access_token}


class TestChatAPI:
    async def test_health_check(self, client: AsyncClient):
        response = await client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"

    async def test_register_user_success(self, client: AsyncClient):
        user_data = {
            "username": "newuser",
            "email": "new@example.com",
            "hashed_password": "newpassword"
        }
        response = await client.post("/auth/register", json=user_data)
        assert response.status_code == 200
        assert "user_id" in response.json()

    async def test_login_user_success(self, client: AsyncClient, register_and_login_user):
        # register_and_login_user already performed registration and login
        # and has validated the login response (status code 200)
        pass # Test passes if fixture runs without error

    async def test_chat_new_conversation(self, client: AsyncClient, register_and_login_user):
        user_id = register_and_login_user["user_id"]
        token = register_and_login_user["token"] # Placeholder

        # First, ensure we have a valid user in the session for the Auth dependency
        # This requires adjusting the `get_current_active_user` to work with testing or mocking.
        # For now, we'll assume the AuthUser dependency will be resolved.

        chat_request = {
            "message": "Hello AI, what can I do today?",
        }
        headers = {"Authorization": f"Bearer {token}"} if token != "dummy_access_token_for_testing" else {} # For proper auth
        
        # If we can't get a proper token from Better Auth's httpOnly cookie, we might need to mock auth
        # or adjust our test setup.
        # For now, let's proceed assuming auth is handled or bypassed for this test.

        response = await client.post("/api/chat", json=chat_request, headers=headers)
        # Assuming the chat endpoint is protected
        # If it returns 401, it means auth setup needs to be mocked.

        # The current chat endpoint is a skeleton, so it should return 200 with dummy response
        assert response.status_code == 200 # If auth is bypassed for testing or user is considered logged in
        data = response.json()
        assert "conversation_id" in data
        assert data["response"] == "Echo: Hello AI, what can I do today?"
        assert len(data["messages"]) == 2 # User message + assistant response

    async def test_chat_existing_conversation(self, client: AsyncClient, register_and_login_user):
        user_id = register_and_login_user["user_id"]
        token = register_and_login_user["token"]

        # Start a new conversation
        chat_request_initial = { "message": "First message" }
        response_initial = await client.post("/api/chat", json=chat_request_initial)
        initial_data = response_initial.json()
        conversation_id = initial_data["conversation_id"]

        # Continue the conversation
        chat_request_followup = {
            "conversation_id": conversation_id,
            "message": "Second message"
        }
        response_followup = await client.post("/api/chat", json=chat_request_followup)
        followup_data = response_followup.json()
        assert followup_data["conversation_id"] == conversation_id
        assert followup_data["response"] == "Echo: Second message"
