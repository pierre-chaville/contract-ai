"""Health check router."""
from fastapi import APIRouter

from apps.api.deps import DBSession

router = APIRouter()


@router.get("/health")
async def health_check(db: DBSession):
    """Health check endpoint with database connectivity test."""
    try:
        # Simple query to verify database connection
        db.exec("SELECT 1")
        return {
            "status": "healthy",
            "database": "connected"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }


