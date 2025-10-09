import uuid
from datetime import datetime

from pydantic import BaseModel


class IncomeBase(BaseModel):
    income_category_id: uuid.UUID
    date: datetime
    amount: float
    notes: str | None = None


class IncomeResp(IncomeBase):
    income_id: uuid.UUID
    user_id: uuid.UUID


class IncomePatch(BaseModel):
    income_category_id: uuid.UUID | None = None
    date: datetime | None = None
    amount: float | None = None
    notes: str | None = None


class IncomeCategoryCreate(BaseModel):
    type_income: str
    description: str


class IncomeCategoryResp(IncomeCategoryCreate):
    category_income_id: uuid.UUID
