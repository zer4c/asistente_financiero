import uuid
from datetime import datetime
from typing import List, Optional

from sqlmodel import delete, select, update

from src.db.database import SessionDep
from src.modules.dependencies import CurrentUser
from src.modules.incomes.model import Income, IncomeCategory
from src.modules.incomes.schema import (
    IncomeBase,
    IncomeCategoryCreate,
    IncomeCategoryResp,
    IncomePatch,
    IncomeResp,
)
from src.modules.response_schema import IResponseException


def get_income_category_by_id(
    category_income_id: uuid.UUID, session: SessionDep
) -> Optional[IncomeCategoryResp]:
    try:
        category = session.exec(
            select(IncomeCategory).where(
                IncomeCategory.category_income_id == category_income_id
            )
        ).first()
        return IncomeCategoryResp(**category.model_dump()) if category else None
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Err on database")


def get_income_category_by_type(
    type_income: str, session: SessionDep
) -> Optional[IncomeCategoryResp]:
    try:
        category = session.exec(
            select(IncomeCategory).where(
                IncomeCategory.type_income == type_income.lower()
            )
        ).first()
        return IncomeCategoryResp(**category.model_dump()) if category else None
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Err on database")


def create_income_category(
    info_category: IncomeCategoryCreate, session: SessionDep
) -> IncomeCategoryResp:
    try:
        category = IncomeCategory(**info_category.model_dump())

        session.add(category)
        session.commit()
        session.refresh(category)

        return IncomeCategoryResp(**category.model_dump())
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Err on database")


def update_income_category(
    info_category: IncomeCategoryCreate, session: SessionDep
) -> IncomeCategoryResp:
    try:
        session.exec(
            update(IncomeCategory)
            .where(IncomeCategory.type_income == info_category.type_income)
            .values(**info_category.model_dump())
        )

        session.commit()

        category = session.exec(
            select(IncomeCategory).where(
                IncomeCategory.type_income == info_category.type_income
            )
        ).first()

        return IncomeCategoryResp(**category.model_dump())
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error on database")


def delete_income_category(category_income_id: uuid.UUID, session: SessionDep) -> None:
    try:
        session.exec(
            delete(IncomeCategory).where(
                IncomeCategory.category_income_id == category_income_id
            )
        )
        session.commit()
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Err on database")


def get_all_income_categories(
    session: SessionDep,
) -> List[IncomeCategoryResp]:
    try:
        categories = session.exec(select(IncomeCategory)).all()
        return [IncomeCategoryResp(**category.model_dump()) for category in categories]
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Err on database")


def create_income(
    info_income: IncomeBase, session: SessionDep, curr_user: CurrentUser
) -> IncomeResp:
    try:
        income = Income(
            **info_income.model_dump(),
            user_id=curr_user.user_id,
        )

        session.add(income)
        session.commit()
        session.refresh(income)

        return IncomeResp(**income.model_dump())
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Err on database")


def get_income_by_id(income_id: uuid.UUID, session: SessionDep) -> Optional[IncomeResp]:
    try:
        income = session.exec(
            select(Income).where(Income.income_id == income_id)
        ).first()
        return IncomeResp(**income.model_dump()) if income else None
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Err on database")


def patch_income(
    income: IncomeResp, info_income: IncomePatch, session: SessionDep
) -> IncomeResp:
    try:
        income_data = info_income.model_dump(exclude_unset=True)

        session.exec(
            update(Income)
            .where(Income.income_id == income.income_id)
            .values(**income_data)
        )
        session.commit()

        updated_income = session.exec(
            select(Income).where(Income.income_id == income.income_id)
        ).first()
        return IncomeResp(**updated_income.model_dump())
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Err on database")


def get_list_income(
    session: SessionDep, curr_user: CurrentUser, skip: int, limit: int
) -> List[IncomeResp]:
    try:
        incomes = session.exec(
            select(Income)
            .where(Income.user_id == curr_user.user_id)
            .offset(skip)
            .limit(limit)
        ).all()
        return [IncomeResp(**income.model_dump()) for income in incomes]
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Err on database")


def delete_income(income_id: uuid.UUID, session: SessionDep) -> None:
    try:
        session.exec(delete(Income).where(Income.income_id == income_id))
        session.commit()
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Err on database")
