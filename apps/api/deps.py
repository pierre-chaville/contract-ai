"""Dependency injection for FastAPI routes."""
from typing import Annotated, Generator

from fastapi import Depends
from sqlmodel import Session

from core.db.session import get_session
from core.repositories.user_repo import UserRepository
from core.services.user_service import UserService


# Database session dependency
def get_db() -> Generator[Session, None, None]:
    """Get database session."""
    yield from get_session()


DBSession = Annotated[Session, Depends(get_db)]


# Repository dependencies
def get_user_repository(db: DBSession) -> UserRepository:
    """Get user repository."""
    return UserRepository(db)


UserRepo = Annotated[UserRepository, Depends(get_user_repository)]


# Service dependencies
def get_user_service(user_repo: UserRepo) -> UserService:
    """Get user service."""
    return UserService(user_repo)


UserSvc = Annotated[UserService, Depends(get_user_service)]


