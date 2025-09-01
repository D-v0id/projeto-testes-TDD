# tests/test_integration/test_users.py
import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_create_and_read_user():
    async with AsyncClient(app=app, base_url="http://test") as client:
        # Create user
        user_data = {"name": "Test User", "email": "test@example.com"}
        response = await client.post("/users/", json=user_data)
        assert response.status_code == 200
        user_id = response.json()["_id"]
        
        # Read user
        response = await client.get(f"/users/{user_id}")
        assert response.status_code == 200
        assert response.json()["name"] == "Test User"