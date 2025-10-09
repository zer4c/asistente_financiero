import uuid

import src.modules.incomes.service as income_serv
from src.db.database import SessionDep
from src.modules.dependencies import CurrentUser
from src.modules.incomes.schema import IncomeBase, IncomeCategoryCreate, IncomePatch
from src.modules.response_schema import IResponse, IResponseException


def create_income_category(info_category: IncomeCategoryCreate, session: SessionDep):
    info_category.type_income = info_category.type_income.lower()

    category = income_serv.get_income_category_by_type(
        info_category.type_income, session
    )
    if category:
        return IResponseException(status_code=400, detail="Category already exists")
    category_created = income_serv.create_income_category(info_category, session)
    response = IResponse(
        status_code=201, detail="Category created", data=category_created
    )
    return response


def update_income_category(info_category: IncomeCategoryCreate, session: SessionDep):
    info_category.type_income = info_category.type_income.lower()

    category = income_serv.get_income_category_by_type(
        info_category.type_income, session
    )
    if not category:
        return IResponseException(status_code=404, detail="Category not found")

    category_updated = income_serv.update_income_category(info_category, session)
    response = IResponse(
        status_code=200, detail="Category updated", data=category_updated
    )
    return response


def delete_income_category(category_income_id: uuid.UUID, session: SessionDep):
    category = income_serv.get_income_category_by_id(category_income_id, session)
    if not category:
        return IResponseException(status_code=404, detail="Category not found")
    income_serv.delete_income_category(category_income_id, session)
    response = IResponse(status_code=200, detail="Category deleted")
    return response


def get_all_income_categories(session: SessionDep):
    categories = income_serv.get_all_income_categories(session)
    response = IResponse(
        status_code=200, detail="Categories retrieved", data=categories
    )
    return response


def create_income(info_income: IncomeBase, session: SessionDep, curr_user: CurrentUser):
    category = income_serv.get_income_category_by_id(
        info_income.income_category_id, session
    )
    if not category:
        return IResponseException(status_code=404, detail="Category not found")
    income_created = income_serv.create_income(info_income, session, curr_user)
    response = IResponse(status_code=201, detail="Income created", data=income_created)
    return response


def patch_income(
    income_id: uuid.UUID,
    info_income: IncomePatch,
    session: SessionDep,
    curr_user: CurrentUser,
):
    income = income_serv.get_income_by_id(income_id, session)
    if not income:
        return IResponseException(status_code=404, detail="Income not found")
    if income.user_id != curr_user.user_id:
        return IResponseException(
            status_code=403,
            detail="You do not have permission",
        )

    income_patched = income_serv.patch_income(income, info_income, session)
    response = IResponse(status_code=200, detail="Income patched", data=income_patched)
    return response


def get_list_income(session: SessionDep, curr_user: CurrentUser, skip: int, limit: int):
    if skip > limit:
        return IResponseException(status_code=400, detail="Bad Request")
    incomes = income_serv.get_list_income(session, curr_user, skip, limit)
    response = IResponse(status_code=200, detail="Incomes retrieved", data=incomes)
    return response


def delete_income(income_id: uuid.UUID, session: SessionDep, curr_user: CurrentUser):
    income = income_serv.get_income_by_id(income_id, session)
    if not income:
        return IResponseException(status_code=404, detail="Income not found")
    if income.user_id != curr_user.user_id:
        return IResponseException(
            status_code=403,
            detail="You do not have permission",
        )
    income_serv.delete_income(income_id, session)
    response = IResponse(status_code=200, detail="Income deleted")
    return response
