.PHONY: help install dev test lint format clean run-api run-worker run-frontend migrate docker-up docker-down

help:  ## Show this help message
	@echo "Usage: make [target]"
	@echo ""
	@echo "Available targets:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-20s %s\n", $$1, $$2}'

install:  ## Install all dependencies
	pip install --upgrade pip setuptools wheel
	pip install -r apps/api/requirements.txt
	pip install -r apps/worker/requirements.txt
	pip install -r requirements-dev.txt
	cd apps/frontend && npm install

dev:  ## Install development dependencies only
	pip install -r requirements-dev.txt

test:  ## Run all tests
	pytest tests/ -v --cov

test-unit:  ## Run unit tests only
	pytest tests/unit/ -v

test-integration:  ## Run integration tests only
	pytest tests/integration/ -v

lint:  ## Run linters
	ruff check .
	mypy packages/core apps/api apps/worker

format:  ## Format code
	ruff format .
	black packages/core apps/api apps/worker
	cd apps/frontend && npm run format

clean:  ## Clean up generated files
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".ruff_cache" -exec rm -rf {} +
	find . -type d -name "htmlcov" -exec rm -rf {} +
	find . -type f -name ".coverage" -delete

run-api:  ## Run FastAPI server
	uvicorn apps.api.main:app --reload --host 0.0.0.0 --port 8000

run-worker:  ## Run Celery worker
	celery -A apps.worker.run.celery_app worker --loglevel=info

run-frontend:  ## Run Vue.js frontend
	cd apps/frontend && npm run dev

migrate:  ## Run database migrations
	alembic upgrade head

migrate-create:  ## Create a new migration
	@read -p "Enter migration message: " msg; \
	alembic revision --autogenerate -m "$$msg"

migrate-rollback:  ## Rollback last migration
	alembic downgrade -1

docker-up:  ## Start all services with Docker Compose
	docker-compose -f infra/compose.yml up -d

docker-down:  ## Stop all services
	docker-compose -f infra/compose.yml down

docker-logs:  ## View Docker logs
	docker-compose -f infra/compose.yml logs -f

docker-build:  ## Build Docker images
	docker-compose -f infra/compose.yml build

db-shell:  ## Open PostgreSQL shell
	docker-compose -f infra/compose.yml exec db psql -U postgres -d contract_ai

redis-shell:  ## Open Redis CLI
	docker-compose -f infra/compose.yml exec redis redis-cli

init-s3:  ## Initialize S3 bucket and folders
	python scripts/init_s3.py

