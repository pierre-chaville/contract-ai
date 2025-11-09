"""Unit tests for user service."""
import pytest

from core.models.user import User
from core.repositories.user_repo import UserRepository
from core.schemas.user import UserCreate
from core.services.user_service import UserService


def test_create_user(session, test_user_data):
    """Test user creation."""
    # Arrange
    user_repo = UserRepository(session)
    user_service = UserService(user_repo)
    user_data = UserCreate(**test_user_data)
    
    # Act
    user = user_service.create_user(user_data)
    
    # Assert
    assert user.id is not None
    assert user.email == test_user_data["email"]
    assert user.full_name == test_user_data["full_name"]
    assert user.is_active is True


def test_get_user(session, test_user_data):
    """Test getting user by ID."""
    # Arrange
    user_repo = UserRepository(session)
    user_service = UserService(user_repo)
    user_data = UserCreate(**test_user_data)
    created_user = user_service.create_user(user_data)
    
    # Act
    user = user_service.get_user(created_user.id)
    
    # Assert
    assert user is not None
    assert user.id == created_user.id
    assert user.email == test_user_data["email"]


def test_get_user_by_email(session, test_user_data):
    """Test getting user by email."""
    # Arrange
    user_repo = UserRepository(session)
    user_service = UserService(user_repo)
    user_data = UserCreate(**test_user_data)
    user_service.create_user(user_data)
    
    # Act
    user = user_service.get_user_by_email(test_user_data["email"])
    
    # Assert
    assert user is not None
    assert user.email == test_user_data["email"]


def test_list_users(session, test_user_data):
    """Test listing users."""
    # Arrange
    user_repo = UserRepository(session)
    user_service = UserService(user_repo)
    user_data = UserCreate(**test_user_data)
    user_service.create_user(user_data)
    
    # Act
    users = user_service.list_users()
    
    # Assert
    assert len(users) >= 1
    assert any(u.email == test_user_data["email"] for u in users)

