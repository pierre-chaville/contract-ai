"""User repository."""
from typing import Optional

from sqlmodel import Session, select

from core.models.user import User


class UserRepository:
    """User repository for data access."""
    
    def __init__(self, session: Session):
        """Initialize repository with database session."""
        self.session = session
    
    def get_by_id(self, user_id: int) -> Optional[User]:
        """Get user by ID."""
        return self.session.get(User, user_id)
    
    def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        statement = select(User).where(User.email == email)
        return self.session.exec(statement).first()
    
    def create(self, user: User) -> User:
        """Create a new user."""
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user
    
    def update(self, user: User) -> User:
        """Update an existing user."""
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user
    
    def delete(self, user: User) -> None:
        """Delete a user."""
        self.session.delete(user)
        self.session.commit()
    
    def list_users(self, skip: int = 0, limit: int = 100) -> list[User]:
        """List users with pagination."""
        statement = select(User).offset(skip).limit(limit)
        return list(self.session.exec(statement).all())

