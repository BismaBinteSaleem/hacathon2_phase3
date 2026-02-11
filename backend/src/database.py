from sqlmodel import create_engine, Session
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is not set")

engine = create_engine(DATABASE_URL, echo=True)

def get_session():
    with Session(engine) as session:
        yield session

def create_db_and_tables():
    # This function will be called by Alembic or for initial setup
    # For SQLModel, usually models are imported before calling create_all
    # But this is handled by Alembic in our case, so this might be a placeholder
    pass

if __name__ == "__main__":
    # Example usage for direct execution if needed
    print("Database engine created.")
