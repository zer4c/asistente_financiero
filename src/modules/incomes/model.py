import uuid
from datetime import datetime

from sqlmodel import Field, Relationship, SQLModel


class IncomeCategory(SQLModel, table=True):
    type_income: str = Field(primary_key=True)
    description: str

    incomes: list["Income"] = Relationship(back_populates="category")


class Income(SQLModel, table=True):
    income_id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.user_id", index=True)
    type_income: str = Field(foreign_key="incomecategory.type_income", index=True)
    date: datetime
    amount: float
    notes: str | None = Field(default=None)

    category: IncomeCategory | None = Relationship(back_populates="incomes")
