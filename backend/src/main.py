# backend/src/main.py
from fastapi import FastAPI
from contextlib import asynccontextmanager
import uvicorn

# Import database engine and models to ensure they are loaded and registered with SQLModel
from backend.src.database import create_db_and_tables, engine
from backend.src.models.task import Task
from backend.src.models.conversation import Conversation
from backend.src.models.message import Message

# Import API routers
from backend.src.api import health
from backend.src.api import chat # Import chat routes
from backend.src.auth import routes as auth_routes # Import auth routes

@asynccontextmanager
async def lifespan(app: FastAPI):
    # This will create tables if they don't exist.
    # In a real app, you would use Alembic migrations (handled by T007)
    # create_db_and_tables() # Commented out, as Alembic will handle this.
    print("Starting up...")
    yield
    print("Shutting down...")

# Import middleware
from backend.src.middleware.logging import LoggingMiddleware

app = FastAPI(lifespan=lifespan, title="Todo AI Chatbot API")

# Add middleware
app.add_middleware(LoggingMiddleware)

# Include API routers
app.include_router(health.router)
app.include_router(auth_routes.router) # Include auth routes
app.include_router(chat.router) # Include chat routes


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
