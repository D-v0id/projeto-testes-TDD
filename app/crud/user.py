# app/crud/user.py
from typing import Dict, Any

async def create_user(collection, user_data: Dict[str, Any]) -> str:
    result = await collection.insert_one(user_data)
    return str(result.inserted_id)

# Refatorar para incluir validação
async def create_user(collection, user_data: Dict[str, Any]) -> str:
    # Validação básica
    if not user_data.get("name") or not user_data.get("email"):
        raise ValueError("Name and email are required")
    
    result = await collection.insert_one(user_data)
    return str(result.inserted_id)