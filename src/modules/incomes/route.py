import uuid

from fastapi import APIRouter, Depends, status

import src.modules.incomes.controller as incomes_ct
from src.db.database import SessionDep
from src.modules.dependencies import CurrentUser, validate_admin_role
from src.modules.incomes.schema import IncomeBase, IncomeCategoryCreate, IncomePatch

route = APIRouter()


@route.post(
    "/category",
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(validate_admin_role)],
)
def create_income_category(info_category: IncomeCategoryCreate, session: SessionDep):
    return incomes_ct.create_income_category(info_category, session)


@route.put(
    "/category",
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(validate_admin_role)],
)
def update_income_category(info_category: IncomeCategoryCreate, session: SessionDep):
    return incomes_ct.update_income_category(info_category, session)


@route.delete(
    "/category/{category_income_id}",  # ✅ CAMBIO: Nombre del parámetro más claro
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(validate_admin_role)],
)
def delete_income_category(
    category_income_id: uuid.UUID, session: SessionDep
):  # ✅ CAMBIO
    return incomes_ct.delete_income_category(category_income_id, session)


@route.get(
    "/category",
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(validate_admin_role)],
)
def get_all_income_categories(session: SessionDep):
    return incomes_ct.get_all_income_categories(session)


@route.post("/", status_code=status.HTTP_201_CREATED)
def create_income(info_income: IncomeBase, session: SessionDep, curr_user: CurrentUser):
    return incomes_ct.create_income(info_income, session, curr_user)


@route.patch("/{income_id}", status_code=status.HTTP_200_OK)
def patch_income(
    income_id: uuid.UUID,
    info_income: IncomePatch,
    session: SessionDep,
    curr_user: CurrentUser,
):
    return incomes_ct.patch_income(income_id, info_income, session, curr_user)


@route.get("/", status_code=status.HTTP_200_OK)
def get_list_income(
    session: SessionDep, curr_user: CurrentUser, skip: int = 0, limit: int = 10
):
    return incomes_ct.get_list_income(session, curr_user, skip, limit)


@route.delete("/{income_id}", status_code=status.HTTP_200_OK)
def delete_income(income_id: uuid.UUID, session: SessionDep, curr_user: CurrentUser):
    return incomes_ct.delete_income(income_id, session, curr_user)
