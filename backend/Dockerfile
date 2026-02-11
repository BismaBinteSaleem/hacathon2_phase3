# backend/Dockerfile
# Use the official Python image as the base image
FROM python:3.11-slim-buster

# Set the working directory in the container
WORKDIR /app/backend

# Copy the pyproject.toml and poetry.lock files first to leverage Docker cache
# If using uv for dependency management, copy pyproject.toml and uv.lock
COPY pyproject.toml uv.lock ./
COPY .env ./.env # Copy .env file

# Install project dependencies
RUN pip install uv
RUN uv sync --system --no-default-features --no-dev

# Copy the rest of the application code
COPY . /app/backend

# Set environment variables for the application
ENV PYTHONPATH=/app/backend/src

# Expose the port FastAPI will run on
EXPOSE 8000

# Command to run the application
# Assuming the main FastAPI app is in backend/src/main.py
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
