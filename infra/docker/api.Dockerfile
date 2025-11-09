# API Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Upgrade pip
RUN pip install --no-cache-dir --upgrade pip setuptools wheel

# Copy and install core package first
COPY packages/core /app/packages/core
RUN pip install --no-cache-dir -e /app/packages/core

# Copy API requirements and install
COPY apps/api/requirements.txt /app/apps/api/
RUN pip install --no-cache-dir -r /app/apps/api/requirements.txt

# Copy API application
COPY apps/api /app/apps/api
COPY alembic.ini /app/
COPY migrations /app/migrations

# Set Python path
ENV PYTHONPATH=/app

# Expose port
EXPOSE 8000

# Run the API
CMD ["uvicorn", "apps.api.main:app", "--host", "0.0.0.0", "--port", "8000"]

