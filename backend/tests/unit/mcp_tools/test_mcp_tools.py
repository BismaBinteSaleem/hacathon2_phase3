# backend/tests/unit/mcp_tools/test_mcp_tools.py
import pytest
from unittest.mock import MagicMock
from uuid import UUID, uuid4
from datetime import datetime

from sqlmodel import Session, SQLModel, create_engine
from backend.src.models.task import Task, TaskStatus, TaskPriority
from backend.src.services.mcp_tools import AddTaskTool, ListTasksTool, CompleteTaskTool, DeleteTaskTool, UpdateTaskTool
from backend.src.utils.errors import ERROR_INVALID_INPUT, ERROR_TASK_NOT_FOUND, ERROR_DATABASE_ERROR

# Setup a mock database for testing
@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine("sqlite:///:memory:")
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine)

@pytest.fixture
def test_user_id():
    return uuid4()

@pytest.fixture
def add_task_tool():
    return AddTaskTool()

@pytest.fixture
def list_tasks_tool():
    return ListTasksTool()

@pytest.fixture
def complete_task_tool():
    return CompleteTaskTool()

@pytest.fixture
def delete_task_tool():
    return DeleteTaskTool()

@pytest.fixture
def update_task_tool():
    return UpdateTaskTool()

class TestAddTaskTool:
    async def test_add_task_success(self, add_task_tool, session: Session, test_user_id):
        result = add_task_tool.run(session, test_user_id, title="Test Task", description="Description")
        assert result["success"] is True
        assert "task" in result
        task = Task.model_validate_json(result["task"])
        assert task.title == "Test Task"
        assert task.user_id == test_user_id
        assert session.get(Task, task.id) is not None

    async def test_add_task_no_title(self, add_task_tool, session: Session, test_user_id):
        result = add_task_tool.run(session, test_user_id, description="Description")
        assert result["success"] is False
        assert result["error"]["code"] == ERROR_INVALID_INPUT

    async def test_add_task_database_error(self, add_task_tool, test_user_id):
        mock_session = MagicMock(spec=Session)
        mock_session.add.side_effect = Exception("DB error")
        result = add_task_tool.run(mock_session, test_user_id, title="Fail Task")
        assert result["success"] is False
        assert result["error"]["code"] == ERROR_DATABASE_ERROR
        mock_session.rollback.assert_called_once()

class TestListTasksTool:
    async def test_list_tasks_empty(self, list_tasks_tool, session: Session, test_user_id):
        result = list_tasks_tool.run(session, test_user_id)
        assert result["success"] is True
        assert result["tasks"] == []
        assert result["total"] == 0

    async def test_list_tasks_success(self, list_tasks_tool, add_task_tool, session: Session, test_user_id):
        add_task_tool.run(session, test_user_id, title="Task 1", priority=TaskPriority.HIGH)
        add_task_tool.run(session, test_user_id, title="Task 2", status=TaskStatus.COMPLETED)
        result = list_tasks_tool.run(session, test_user_id)
        assert result["success"] is True
        assert len(result["tasks"]) == 2
        assert result["total"] == 2

    async def test_list_tasks_filter_status(self, list_tasks_tool, add_task_tool, session: Session, test_user_id):
        add_task_tool.run(session, test_user_id, title="Task 1", status=TaskStatus.PENDING)
        add_task_tool.run(session, test_user_id, title="Task 2", status=TaskStatus.COMPLETED)
        result = list_tasks_tool.run(session, test_user_id, status=TaskStatus.PENDING)
        assert result["success"] is True
        assert len(result["tasks"]) == 1
        task = Task.model_validate_json(result["tasks"][0])
        assert task.title == "Task 1"
        assert task.status == TaskStatus.PENDING

class TestCompleteTaskTool:
    async def test_complete_task_success(self, complete_task_tool, add_task_tool, session: Session, test_user_id):
        add_task_result = add_task_tool.run(session, test_user_id, title="Task to Complete")
        task_id = Task.model_validate_json(add_task_result["task"]).id
        result = complete_task_tool.run(session, test_user_id, task_id=task_id)
        assert result["success"] is True
        updated_task = Task.model_validate_json(result["task"])
        assert updated_task.status == TaskStatus.COMPLETED

    async def test_complete_task_not_found(self, complete_task_tool, session: Session, test_user_id):
        result = complete_task_tool.run(session, test_user_id, task_id=uuid4())
        assert result["success"] is False
        assert result["error"]["code"] == ERROR_TASK_NOT_FOUND

    async def test_complete_task_no_task_id(self, complete_task_tool, session: Session, test_user_id):
        result = complete_task_tool.run(session, test_user_id)
        assert result["success"] is False
        assert result["error"]["code"] == ERROR_INVALID_INPUT

class TestDeleteTaskTool:
    async def test_delete_task_success(self, delete_task_tool, add_task_tool, session: Session, test_user_id):
        add_task_result = add_task_tool.run(session, test_user_id, title="Task to Delete")
        task_id = Task.model_validate_json(add_task_result["task"]).id
        result = delete_task_tool.run(session, test_user_id, task_id=task_id)
        assert result["success"] is True
        assert result["deleted_task_id"] == str(task_id)
        assert session.get(Task, task_id) is None

    async def test_delete_task_not_found(self, delete_task_tool, session: Session, test_user_id):
        result = delete_task_tool.run(session, test_user_id, task_id=uuid4())
        assert result["success"] is False
        assert result["error"]["code"] == ERROR_TASK_NOT_FOUND

    async def test_delete_task_no_task_id(self, delete_task_tool, session: Session, test_user_id):
        result = delete_task_tool.run(session, test_user_id)
        assert result["success"] is False
        assert result["error"]["code"] == ERROR_INVALID_INPUT

class TestUpdateTaskTool:
    async def test_update_task_success(self, update_task_tool, add_task_tool, session: Session, test_user_id):
        add_task_result = add_task_tool.run(session, test_user_id, title="Task to Update", status=TaskStatus.PENDING)
        task_id = Task.model_validate_json(add_task_result["task"]).id
        result = update_task_tool.run(session, test_user_id, task_id=task_id, title="Updated Title", status=TaskStatus.IN_PROGRESS)
        assert result["success"] is True
        updated_task = Task.model_validate_json(result["task"])
        assert updated_task.title == "Updated Title"
        assert updated_task.status == TaskStatus.IN_PROGRESS

    async def test_update_task_no_fields(self, update_task_tool, add_task_tool, session: Session, test_user_id):
        add_task_result = add_task_tool.run(session, test_user_id, title="Task to Update")
        task_id = Task.model_validate_json(add_task_result["task"]).id
        result = update_task_tool.run(session, test_user_id, task_id=task_id) # No update fields
        assert result["success"] is False
        assert result["error"]["code"] == ERROR_INVALID_INPUT

    async def test_update_task_not_found(self, update_task_tool, session: Session, test_user_id):
        result = update_task_tool.run(session, test_user_id, task_id=uuid4(), title="Non-existent")
        assert result["success"] is False
        assert result["error"]["code"] == ERROR_TASK_NOT_FOUND

    async def test_update_task_no_task_id(self, update_task_tool, session: Session, test_user_id):
        result = update_task_tool.run(session, test_user_id, title="No ID")
        assert result["success"] is False
        assert result["error"]["code"] == ERROR_INVALID_INPUT
