import uuid
from datetime import date, datetime

from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    user_id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str
    email: str = Field(index=True, unique=True)
    password: str
    role: str
    birth_date: date
    created_at: datetime
    updated_at: datetime
