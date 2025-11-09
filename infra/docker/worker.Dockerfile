# Worker Dockerfile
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

# Copy worker requirements and install
COPY apps/worker/requirements.txt /app/apps/worker/
RUN pip install --no-cache-dir -r /app/apps/worker/requirements.txt

# Copy worker application
COPY apps/worker /app/apps/worker

# Set Python path
ENV PYTHONPATH=/app

# Run the worker
CMD ["celery", "-A", "apps.worker.run.celery_app", "worker", "--loglevel=info"]

