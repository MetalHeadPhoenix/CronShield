# Use official Python image
FROM python:3.12-slim

# Set working dir
WORKDIR /app

RUN pip install poetry

# Copy project
COPY poetry.lock poetry.lock
COPY pyproject.toml pyproject.toml

RUN poetry install --no-root --no-interaction

COPY . .

# Expose port for FastAPI
EXPOSE 8000

# Default command for dev
CMD ["poetry", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--reload"]