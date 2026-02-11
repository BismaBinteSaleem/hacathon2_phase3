from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
from sqlmodel import SQLModel
import sys
import os

# Add the backend/src directory to sys.path so env.py can find models
sys.path.insert(0, os.path.abspath(os.path.join(os.getcwd(), 'src')))

# Import your models here to ensure they are registered with SQLModel.metadata
from src.models.task import Task
from src.models.conversation import Conversation
from src.models.message import Message

target_metadata = SQLModel.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    # Load DATABASE_URL from environment
    from dotenv import load_dotenv
    load_dotenv()
    
    # If the above import fails due to path issues, directly create engine
    import os
    from sqlmodel import create_engine
    
    # Get the current directory of env.py
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Construct the path to the project root (assuming env.py is in backend/alembic)
    project_root = os.path.abspath(os.path.join(current_dir, '..', '..'))
    
    # Load .env from project root
    dotenv_path = os.path.join(project_root, '.env')
    if os.path.exists(dotenv_path):
        load_dotenv(dotenv_path)

    DATABASE_URL = os.getenv("DATABASE_URL")
    if not DATABASE_URL:
        raise ValueError("DATABASE_URL environment variable is not set for Alembic migrations.")
    
    # Check if the URL is asyncpg, and if so, switch to synchronous for Alembic
    # Install psycopg2-binary if not already installed for synchronous operations
    # If the application uses asyncpg, for migrations we need a synchronous driver
    sync_database_url = DATABASE_URL
    if DATABASE_URL.startswith("postgresql+asyncpg://"):
        sync_database_url = DATABASE_URL.replace("postgresql+asyncpg://", "postgresql://", 1)
        # Assuming psycopg2-binary is installed, if not, it should be added to pyproject.toml
    
    connectable = create_engine(sync_database_url) # Use synchronous driver for Alembic

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
