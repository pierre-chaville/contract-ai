"""User service with business logic."""
from typing import Optional

from core.models.user import User
from core.repositories.user_repo import UserRepository
from core.schemas.user import UserCreate, UserUpdate


class UserService:
    """User service for business logic."""
    
    def __init__(self, user_repo: UserRepository):
        """Initialize service with repository."""
        self.user_repo = user_repo
    
    def get_user(self, user_id: int) -> Optional[User]:
        """Get user by ID."""
        return self.user_repo.get_by_id(user_id)
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        return self.user_repo.get_by_email(email)
    
    def create_user(self, user_data: UserCreate) -> User:
        """Create a new user.
        
        In production, you should hash the password here.
        """
        # TODO: Hash password using bcrypt or similar
        user = User(
            email=user_data.email,
            full_name=user_data.full_name,
            hashed_password=f"hashed_{user_data.password}",  # Replace with actual hashing
        )
        return self.user_repo.create(user)
    
    def update_user(self, user_id: int, user_data: UserUpdate) -> Optional[User]:
        """Update user."""
        user = self.user_repo.get_by_id(user_id)
        if not user:
            return None
        
        # Update fields
        if user_data.email is not None:
            user.email = user_data.email
        if user_data.full_name is not None:
            user.full_name = user_data.full_name
        if user_data.password is not None:
            user.hashed_password = f"hashed_{user_data.password}"  # Replace with actual hashing
        if user_data.is_active is not None:
            user.is_active = user_data.is_active
        
        return self.user_repo.update(user)
    
    def delete_user(self, user_id: int) -> bool:
        """Delete user."""
        user = self.user_repo.get_by_id(user_id)
        if not user:
            return False
        
        self.user_repo.delete(user)
        return True
    
    def list_users(self, skip: int = 0, limit: int = 100) -> list[User]:
        """List users with pagination."""
        return self.user_repo.list_users(skip, limit)

