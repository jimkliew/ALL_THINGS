import uuid
from datetime import datetime

from pydantic import BaseModel, EmailStr

from app.models.user import UserRole


class UserRead(BaseModel):
    id: uuid.UUID
    name: str
    email: str
    role: UserRole
    agency: str | None = None
    created_at: datetime

    model_config = {"from_attributes": True}


class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: UserRole = UserRole.DEVELOPER
    agency: str | None = None
