# backend/src/services/mcp_tools.py
from abc import ABC, abstractmethod
from typing import Type
from uuid import UUID
from datetime import datetime

from sqlmodel import Session, SQLModel
from backend.src.models.task import Task, TaskBase, TaskStatus, TaskPriority
from backend.src.utils.errors import create_error_response, ERROR_TASK_NOT_FOUND, ERROR_INVALID_INPUT, ERROR_DATABASE_ERROR, ERROR_UNAUTHORIZED

class MCPTool(ABC):
    """Abstract base class for all MCP tools."""

    name: str
    description: str
    args_schema: Type[SQLModel] # Pydantic model for input validation

    @abstractmethod
    def run(self, db_session: Session, user_id: UUID, **kwargs) -> dict:
        """Executes the tool's logic."""
        pass

class AddTaskTool(MCPTool):
    name = "add_task"
    description = "Adds a new task to the user's todo list. Requires title and user_id."
    args_schema = TaskBase # Use TaskBase for validation of input fields

    def run(self, db_session: Session, user_id: UUID, **kwargs) -> dict:
        title = kwargs.get("title")
        description = kwargs.get("description")
        status = kwargs.get("status")
        priority = kwargs.get("priority")
        due_date = kwargs.get("due_date")

        if not title:
            return create_error_response(ERROR_INVALID_INPUT, "Title is required for adding a task.", {"field": "title"})

        try:
            new_task = Task(
                title=title,
                description=description,
                status=status,
                priority=priority,
                due_date=due_date,
                user_id=user_id # Assign user_id from the context
            )
            db_session.add(new_task)
            db_session.commit()
            db_session.refresh(new_task)
            return {"success": True, "task": new_task.model_dump_json()}
        except Exception as e:
            db_session.rollback()
            return create_error_response(ERROR_DATABASE_ERROR, f"Failed to add task: {e}")

from typing import List, Optional

from sqlmodel import select
from pydantic import BaseModel # For input validation, since SQLModel isn't for filter
from backend.src.models.task import Task, TaskStatus, TaskPriority

class ListTasksArgs(BaseModel):
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    limit: int = 10
    offset: int = 0

class ListTasksTool(MCPTool):
    name = "list_tasks"
    description = "Lists tasks for the user, with optional filtering by status and priority. Can paginate results."
    args_schema = ListTasksArgs

    def run(self, db_session: Session, user_id: UUID, **kwargs) -> dict:
        status = kwargs.get("status")
        priority = kwargs.get("priority")
        limit = kwargs.get("limit", 10)
        offset = kwargs.get("offset", 0)

        statement = select(Task).where(Task.user_id == user_id)

        if status:
            statement = statement.where(Task.status == status)
        if priority:
            statement = statement.where(Task.priority == priority)

        statement = statement.offset(offset).limit(limit)

        try:
            tasks = db_session.exec(statement).all()
            total_tasks = db_session.exec(select(Task).where(Task.user_id == user_id)).count()
            return {
                "success": True,
                "tasks": [task.model_dump_json() for task in tasks],
                "total": total_tasks
            }
        except Exception as e:
            db_session.rollback()
            return create_error_response(ERROR_DATABASE_ERROR, f"Failed to list tasks: {e}")
from sqlmodel import select

class CompleteTaskArgs(BaseModel):
    task_id: UUID

class CompleteTaskTool(MCPTool):
    name = "complete_task"
    description = "Marks a specific task as completed. Requires the task's ID."
    args_schema = CompleteTaskArgs

    def run(self, db_session: Session, user_id: UUID, **kwargs) -> dict:
        task_id = kwargs.get("task_id")

        if not task_id:
            return create_error_response(ERROR_INVALID_INPUT, "Task ID is required to complete a task.", {"field": "task_id"})

        task = db_session.exec(select(Task).where(Task.id == task_id, Task.user_id == user_id)).first()

        if not task:
            return create_error_response(ERROR_TASK_NOT_FOUND, f"Task with ID {task_id} not found for this user.")

        try:
            task.status = TaskStatus.COMPLETED
            task.updated_at = datetime.utcnow()
            db_session.add(task)
            db_session.commit()
            db_session.refresh(task)
            return {"success": True, "task": task.model_dump_json()}
        except Exception as e:
            db_session.rollback()
            return create_error_response(ERROR_DATABASE_ERROR, f"Failed to complete task: {e}")
class DeleteTaskArgs(BaseModel):
    task_id: UUID

class DeleteTaskTool(MCPTool):
    name = "delete_task"
    description = "Deletes a specific task from the user's todo list. Requires the task's ID."
    args_schema = DeleteTaskArgs

    def run(self, db_session: Session, user_id: UUID, **kwargs) -> dict:
        task_id = kwargs.get("task_id")

        if not task_id:
            return create_error_response(ERROR_INVALID_INPUT, "Task ID is required to delete a task.", {"field": "task_id"})

        task = db_session.exec(select(Task).where(Task.id == task_id, Task.user_id == user_id)).first()

        if not task:
            return create_error_response(ERROR_TASK_NOT_FOUND, f"Task with ID {task_id} not found for this user.")

        try:
            db_session.delete(task)
            db_session.commit()
            return {"success": True, "deleted_task_id": str(task_id)}
        except Exception as e:
            db_session.rollback()
            return create_error_response(ERROR_DATABASE_ERROR, f"Failed to delete task: {e}")
class UpdateTaskArgs(BaseModel):
    task_id: UUID
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    due_date: Optional[datetime] = None

class UpdateTaskTool(MCPTool):
    name = "update_task"
    description = "Updates an existing task with new information. Requires task ID and fields to update."
    args_schema = UpdateTaskArgs

    def run(self, db_session: Session, user_id: UUID, **kwargs) -> dict:
        task_id = kwargs.get("task_id")

        if not task_id:
            return create_error_response(ERROR_INVALID_INPUT, "Task ID is required to update a task.", {"field": "task_id"})

        task = db_session.exec(select(Task).where(Task.id == task_id, Task.user_id == user_id)).first()

        if not task:
            return create_error_response(ERROR_TASK_NOT_FOUND, f"Task with ID {task_id} not found for this user.")

        try:
            update_data = {k: v for k, v in kwargs.items() if k != "task_id" and v is not None}
            if not update_data:
                return create_error_response(ERROR_INVALID_INPUT, "No fields provided for update.")

            for key, value in update_data.items():
                setattr(task, key, value)
            
            task.updated_at = datetime.utcnow() # Update timestamp
            db_session.add(task)
            db_session.commit()
            db_session.refresh(task)
            return {"success": True, "task": task.model_dump_json()}
        except Exception as e:
            db_session.rollback()
            return create_error_response(ERROR_DATABASE_ERROR, f"Failed to update task: {e}")

# We might also need a search_tasks tool for the agent to find tasks before
# updating/deleting/completing. The prompt specified 5 tools:
# add_task, list_tasks, complete_task, delete_task, update_task.
# A search functionality would be implicit for the agent to use the other tools effectively.
