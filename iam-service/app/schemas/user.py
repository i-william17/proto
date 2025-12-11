from datetime import datetime
from pydantic import BaseModel, Field, EmailStr

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=128)

class UserRead(UserBase):
    id: int
    roles: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True
