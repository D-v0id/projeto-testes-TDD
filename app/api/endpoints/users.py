# app/api/endpoints/users.py
from fastapi import APIRouter, HTTPException, Depends
from app.database.mongodb import get_user_collection
from app.crud.user import create_user, get_user
from app.models.user import User

router = APIRouter()

@router.post("/users/", response_model=User)
async def create_user_endpoint(user: User, collection=Depends(get_user_collection)):
    try:
        user_id = await create_user(collection, user.dict(by_alias=True))
        return {**user.dict(), "_id": user_id}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/users/{user_id}", response_model=User)
async def read_user(user_id: str, collection=Depends(get_user_collection)):
    user = await get_user(collection, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user