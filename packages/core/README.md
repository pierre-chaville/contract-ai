# Contract AI Core

Shared Python package used by both the API and worker applications.

## Installation

```bash
pip install -e packages/core
```

## Structure

- `core/settings.py` - Configuration management via Pydantic settings
- `core/db/` - Database engine and session management
- `core/models/` - SQLModel database models
- `core/schemas/` - Pydantic schemas for I/O
- `core/repositories/` - Data access layer
- `core/services/` - Business logic
- `core/storage/` - S3/object storage service
- `core/tasks/` - Background task functions
- `core/events/` - Domain events (optional)

## Usage Examples

### Database

```python
from core.db.session import get_session
from core.models.user import User

# Get a database session
with next(get_session()) as session:
    user = session.get(User, 1)
```

### Repositories

```python
from core.repositories.user_repo import UserRepository

repo = UserRepository(session)
user = repo.get_by_email("user@example.com")
```

### Services

```python
from core.services.user_service import UserService
from core.schemas.user import UserCreate

service = UserService(user_repo)
new_user = service.create_user(UserCreate(
    email="user@example.com",
    full_name="John Doe",
    password="secret"
))
```

### Storage (S3)

```python
from core.storage.s3_service import S3Service

s3 = S3Service()

# Upload a file
with open("document.pdf", "rb") as f:
    s3.upload_file(f, "contracts/doc.pdf")

# Download a file
data = s3.download_file("contracts/doc.pdf")

# Get temporary public URL
url = s3.get_presigned_url("contracts/doc.pdf", expiration=3600)
```

### Settings

```python
from core.settings import get_settings

settings = get_settings()
print(settings.DATABASE_URL)
print(settings.S3_BUCKET_NAME)
```

## Configuration

All configuration is managed through environment variables. See `.env.example` at the project root.

### Key Settings

- `DATABASE_URL` - PostgreSQL connection string
- `REDIS_URL` - Redis connection string
- `S3_ENDPOINT_URL` - S3 endpoint (MinIO for local dev)
- `S3_ACCESS_KEY_ID` - S3 access key
- `S3_SECRET_ACCESS_KEY` - S3 secret key
- `S3_BUCKET_NAME` - S3 bucket name

## Testing

```bash
pytest tests/unit/core/
```
