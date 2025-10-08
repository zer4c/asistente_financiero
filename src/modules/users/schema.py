from uuid import UUID

from pydantic import BaseModel, EmailStr, PastDate, PastDatetime, Field


class UserBase(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8)
    birth_date: PastDate
    role: str


class User(UserBase):
    user_id: UUID
    created_at: PastDatetime
    updated_at: PastDatetime


class UserPatch(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = Field(default=None, min_length=8)
    birth_date: PastDate | None = None
    role: str | None = None


class UserUpdateMe(BaseModel):
    name : str | None = None
    email: EmailStr | None = None
    birth_date : PastDate | None = None

class UserResetPassword(BaseModel):
    old_password : str = Field(min_length=8)
    new_password : str = Field(min_length=8)