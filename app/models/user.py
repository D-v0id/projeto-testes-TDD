# app/models/user.py
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class User(BaseModel):
    id: Optional[str] = Field(alias="_id")
    name: str
    email: EmailStr
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        allow_population_by_field_name = True