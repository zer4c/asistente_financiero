from enum import Enum
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field, PastDate, PastDatetime


class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"


class UserBase(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8)
    birth_date: PastDate
    role: UserRole


class UserResp(BaseModel):
    user_id: UUID
    name: str
    email: EmailStr
    birth_date: PastDate
    created_at: PastDatetime
    updated_at: PastDatetime
    role: UserRole


class UserPatch(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = Field(default=None, min_length=8)
    birth_date: PastDate | None = None
    role: UserRole | None = None


class UserUpdateMe(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    birth_date: PastDate | None = None


class UserResetPassword(BaseModel):
    old_password: str = Field(min_length=8)
    new_password: str = Field(min_length=8)
