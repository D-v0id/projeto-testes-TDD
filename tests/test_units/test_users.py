# tests/test_units/test_users.py
import pytest
from unittest.mock import AsyncMock, MagicMock
from app.models.user import User
from app.crud.user import create_user, get_user

@pytest.mark.asyncio
async def test_create_user():
    mock_collection = AsyncMock()
    mock_collection.insert_one = AsyncMock()
    mock_collection.insert_one.return_value.inserted_id = "507f1f77bcf86cd799439011"
    
    user_data = {"name": "John Doe", "email": "john@example.com"}
    result = await create_user(mock_collection, user_data)
    
    assert result == "507f1f77bcf86cd799439011"
    mock_collection.insert_one.assert_called_once_with(user_data)