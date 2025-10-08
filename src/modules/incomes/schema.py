import uuid
from datetime import datetime

from pydantic import BaseModel


class IncomeBase(BaseModel):
    type_income: str
    date: datetime
    amount: float
    notes: str | None = None


class IncomeResp(IncomeBase):
    income_id: uuid.UUID
    user_id: uuid.UUID


class IncomePatch(BaseModel):
    type_income: str | None = None
    date: datetime | None = None
    amount: float | None = None
    notes: str | None = None


class IncomeCategoryCreate(BaseModel):
    type_income: str
    description: str
