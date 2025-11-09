# Contract AI

Legal contract management with AI - A modern web application for managing and analyzing legal contracts using artificial intelligence.

## 🏗️ Architecture

This is a monorepo containing:

- **FastAPI Backend** (`apps/api/`) - REST API for contract management
- **Celery Workers** (`apps/worker/`) - Background task processing
- **Vue.js Frontend** (`apps/frontend/`) - Modern web interface
- **Core Package** (`packages/core/`) - Shared business logic and models
- **S3 Storage** - Object storage for files and documents (MinIO for local dev, AWS S3 for production)

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 20+
- PostgreSQL 16+
- Redis 7+
- MinIO or AWS S3 (for file storage)
- Docker & Docker Compose (optional)

### Installation

1. **Clone the repository**

```bash
git clone <repository-url>
cd contract-ai
```

2. **Set up environment variables**

```bash
cp .env.example .env
# Edit .env with your configuration
```

3. **Install dependencies**

```bash
# Install all dependencies (API, worker, dev tools, frontend)
make install

# Or install individually:
pip install -r apps/api/requirements.txt      # API dependencies
pip install -r apps/worker/requirements.txt   # Worker dependencies
pip install -r requirements-dev.txt           # Development tools
cd apps/frontend && npm install               # Frontend dependencies
```

4. **Run database migrations**

```bash
make migrate
```

5. **Initialize S3 storage**

```bash
# Start MinIO first (included in dev services)
docker-compose -f infra/compose.dev.yml up -d

# Initialize bucket and folders
make init-s3
```

### Running Locally

#### Option 1: Run each service separately

```bash
# Terminal 1 - Database and Redis (Docker)
docker-compose -f infra/compose.dev.yml up

# Terminal 2 - API
make run-api

# Terminal 3 - Worker
make run-worker

# Terminal 4 - Frontend
make run-frontend
```

#### Option 2: Use Docker Compose

```bash
make docker-up
```

Access the application:
- Frontend: http://localhost:5173
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- MinIO Console: http://localhost:9001 (credentials: minioadmin/minioadmin)

## 📁 Project Structure

```
contract-ai/
├─ apps/
│  ├─ api/                  # FastAPI application
│  │  ├─ main.py           # FastAPI app entry point
│  │  ├─ deps.py           # Dependency injection
│  │  ├─ routers/          # API route handlers
│  │  └─ requirements.txt  # API dependencies
│  ├─ worker/              # Celery workers
│  │  ├─ run.py           # Worker entry point
│  │  ├─ schedules.py     # Periodic tasks
│  │  └─ requirements.txt  # Worker dependencies
│  └─ frontend/            # Vue.js application
│     ├─ src/
│     ├─ public/
│     └─ vite.config.ts
├─ packages/
│  └─ core/                # Shared Python package
│     ├─ core/
│     │  ├─ settings.py   # Configuration
│     │  ├─ db/           # Database setup
│     │  ├─ models/       # SQLModel models
│     │  ├─ schemas/      # Pydantic schemas
│     │  ├─ repositories/ # Data access layer
│     │  ├─ services/     # Business logic
│     │  ├─ storage/      # S3/object storage
│     │  └─ tasks/        # Background tasks
│     └─ pyproject.toml
├─ migrations/             # Alembic migrations
├─ infra/
│  ├─ docker/             # Dockerfiles
│  └─ compose.yml         # Docker Compose config
├─ tests/
│  ├─ unit/
│  └─ integration/
├─ .env.example
├─ requirements-dev.txt    # Development dependencies
├─ Makefile
├─ pyproject.toml
└─ README.md
```

## 🛠️ Development

### Common Commands

```bash
make help              # Show all available commands
make install           # Install dependencies
make test              # Run tests
make lint              # Run linters
make format            # Format code
make migrate           # Run migrations
make migrate-create    # Create new migration
```

### Running Tests

```bash
make test              # Run all tests
make test-unit         # Run unit tests only
make test-integration  # Run integration tests only
```

### Code Quality

```bash
make lint              # Check code quality
make format            # Auto-format code
```

### Database Management

```bash
make migrate                    # Apply migrations
make migrate-create             # Create new migration
make migrate-rollback           # Rollback last migration
make db-shell                   # Open PostgreSQL shell
```

## 🐳 Docker

### Build and run all services

```bash
make docker-build      # Build images
make docker-up         # Start services
make docker-down       # Stop services
make docker-logs       # View logs
```

### Individual Dockerfiles

- `infra/docker/api.Dockerfile` - FastAPI service
- `infra/docker/worker.Dockerfile` - Celery worker
- `infra/docker/frontend.Dockerfile` - Vue.js frontend
- `infra/docker/base.Dockerfile` - Base image with common deps

## 📚 Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLModel** - SQL database ORM (SQLAlchemy + Pydantic)
- **Alembic** - Database migrations
- **Celery** - Distributed task queue
- **PostgreSQL** - Primary database
- **Redis** - Cache and message broker
- **Boto3** - AWS SDK for S3 object storage
- **MinIO** - S3-compatible object storage (local development)

### Frontend
- **Vue.js 3** - Progressive JavaScript framework
- **Vite** - Build tool
- **TypeScript** - Type-safe JavaScript
- **Pinia** - State management
- **Axios** - HTTP client

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration
- **Ruff** - Fast Python linter
- **Pytest** - Testing framework

## 🔒 Security

- Never commit `.env` files or secrets
- Use environment variables for sensitive configuration
- Change the `SECRET_KEY` in production
- Use strong database passwords
- Enable HTTPS in production

## 📝 License

[Add your license here]

## 👥 Contributing

[Add contributing guidelines here]

## 📞 Support

[Add support information here]

