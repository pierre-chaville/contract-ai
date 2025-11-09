# Dependency Management

This project uses a combination of `pyproject.toml` and `requirements.txt` files for dependency management.

## Structure

```
contract-ai/
├── packages/core/pyproject.toml      # Core shared dependencies
├── apps/api/requirements.txt         # API-specific dependencies
├── apps/worker/requirements.txt      # Worker-specific dependencies
├── requirements-dev.txt              # Development tools
└── apps/api/requirements-prod.txt    # Production-specific deps (optional)
```

## Installation

### Complete Installation (Recommended for Development)

```bash
make install
```

This installs:
- Core package with all shared dependencies
- API dependencies (FastAPI, uvicorn)
- Worker dependencies (Celery)
- Development tools (pytest, ruff, mypy, etc.)
- Frontend dependencies (npm)

### Individual Components

**Core Package:**
```bash
pip install -e packages/core
```

**API:**
```bash
pip install -r apps/api/requirements.txt
```

**Worker:**
```bash
pip install -r apps/worker/requirements.txt
```

**Development Tools:**
```bash
pip install -r requirements-dev.txt
```

**Frontend:**
```bash
cd apps/frontend && npm install
```

## Core Dependencies (`packages/core/pyproject.toml`)

Shared dependencies used by both API and worker:

- **sqlmodel** - Database ORM (SQLAlchemy + Pydantic)
- **pydantic** - Data validation
- **pydantic-settings** - Settings management
- **alembic** - Database migrations
- **psycopg2-binary** - PostgreSQL adapter
- **redis** - Redis client
- **boto3** - AWS S3 SDK

## API Dependencies (`apps/api/requirements.txt`)

API-specific dependencies:

- **fastapi** - Web framework
- **uvicorn** - ASGI server
- **python-multipart** - File upload support

## Worker Dependencies (`apps/worker/requirements.txt`)

Worker-specific dependencies:

- **celery[redis]** - Distributed task queue
- **celery[beat]** - Periodic task scheduler

## Development Dependencies (`requirements-dev.txt`)

Tools for development, testing, and code quality:

- **pytest** - Testing framework
- **pytest-cov** - Code coverage
- **pytest-asyncio** - Async test support
- **pytest-mock** - Mocking support
- **httpx** - FastAPI testing client
- **ruff** - Fast Python linter
- **black** - Code formatter
- **mypy** - Static type checker

## Production Considerations

### Production API (`apps/api/requirements-prod.txt`)

Additional production dependencies:

- **gunicorn** - Production WSGI server (alternative to uvicorn)
- **sentry-sdk** - Error tracking (optional)
- **python-json-logger** - Structured logging (optional)

### Environment-Based Installation

**Development:**
```bash
pip install -r apps/api/requirements.txt
pip install -r requirements-dev.txt
```

**Production:**
```bash
pip install -r apps/api/requirements-prod.txt
```

## Updating Dependencies

### Add a New Dependency

**Core dependency (used by API and worker):**
```bash
# Edit packages/core/pyproject.toml
# Add to dependencies = [...]
pip install -e packages/core
```

**API-only dependency:**
```bash
# Edit apps/api/requirements.txt
pip install -r apps/api/requirements.txt
```

**Worker-only dependency:**
```bash
# Edit apps/worker/requirements.txt
pip install -r apps/worker/requirements.txt
```

**Development tool:**
```bash
# Edit requirements-dev.txt
pip install -r requirements-dev.txt
```

### Upgrade Dependencies

**All dependencies:**
```bash
pip install --upgrade -r apps/api/requirements.txt
pip install --upgrade -r apps/worker/requirements.txt
pip install --upgrade -r requirements-dev.txt
```

**Specific package:**
```bash
pip install --upgrade fastapi
```

### Lock Dependencies

For reproducible builds, consider using:

**pip-compile (pip-tools):**
```bash
pip install pip-tools
pip-compile apps/api/requirements.txt
pip-compile apps/worker/requirements.txt
```

**Poetry or PDM:**
- Consider migrating to Poetry or PDM for better dependency resolution
- These tools provide lock files by default

## Docker Considerations

The Dockerfiles use multi-stage builds and install dependencies in this order:

1. System dependencies (build-essential, libpq-dev)
2. Core package (`packages/core`)
3. App-specific requirements (`apps/*/requirements.txt`)
4. Application code

This order optimizes Docker layer caching - dependencies change less frequently than code.

## Troubleshooting

### Dependency Conflicts

If you encounter conflicts:

```bash
# Create a fresh virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
make install
```

### Missing Dependencies

If imports fail:

```bash
# Verify installation
pip list | grep <package-name>

# Reinstall
pip install --force-reinstall -e packages/core
```

### Development vs Production

Always use `requirements-dev.txt` in development:
- Includes testing tools
- Includes linting/formatting tools
- Not needed in production

In production, use minimal dependencies:
- Only install what's needed to run the app
- Reduces image size
- Improves security (fewer dependencies = smaller attack surface)

## Version Pinning Strategy

Current strategy:
- **Minimum versions** specified (e.g., `fastapi>=0.109.0`)
- Allows patch and minor updates
- Consider pinning exact versions for production deployments

Production recommendation:
```txt
# Pin exact versions after testing
fastapi==0.109.0
uvicorn==0.27.0
```

## Best Practices

1. **Separate concerns** - Core, API, Worker, Dev dependencies
2. **Use virtual environments** - Never install globally
3. **Document additions** - Comment why a dependency is needed
4. **Regular updates** - Keep dependencies up-to-date for security
5. **Test before updating** - Run tests after dependency updates
6. **Pin in production** - Use exact versions in production
7. **Review licenses** - Ensure dependencies have compatible licenses

