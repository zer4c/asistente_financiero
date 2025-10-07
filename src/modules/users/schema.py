from uuid import UUID

from pydantic import BaseModel, EmailStr, PastDate, PastDatetime


class UserBase(BaseModel):
    name: str
    email: EmailStr
    password: str
    birth_date: PastDate
    role: str


class User(UserBase):
    user_id: UUID
    created_at: PastDatetime
    updated_at: PastDatetime


class UserPatch(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None
    birth_date: PastDate | None = None
    role: str | None = None
