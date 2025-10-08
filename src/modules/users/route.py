import uuid

from fastapi import APIRouter, Depends, status

import src.modules.users.controller as user_ct
from src.db.database import SessionDep
from src.modules.dependencies import CurrentUser, validate_admin_role
from src.modules.users.schema import (
    UserBase,
    UserPatch,
    UserResetPassword,
    UserUpdateMe,
)

route = APIRouter()


@route.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(validate_admin_role)],
)
def create_user(session: SessionDep, user_info: UserBase):
    return user_ct.create_user(session, user_info)


@route.get(
    "/", status_code=status.HTTP_200_OK, dependencies=[Depends(validate_admin_role)]
)
def read_all_users(session: SessionDep, skip: int = 0, limit: int = 100):
    return user_ct.read_all_users(session, skip, limit)


@route.get(
    "/{uuid}",
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(validate_admin_role)],
)
def read_user(uuid: uuid.UUID, session: SessionDep):
    return user_ct.read_user(uuid, session)


@route.put(
    "/{uuid}",
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(validate_admin_role)],
)
def update_user(uuid: uuid.UUID, session: SessionDep, user_info: UserBase):
    return user_ct.update_user(uuid, session, user_info)


@route.patch(
    "/{uuid}",
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(validate_admin_role)],
)
def patch_user(uuid: uuid.UUID, session: SessionDep, user_info: UserPatch):
    return user_ct.patch_user(uuid, session, user_info)


@route.delete(
    "/{uuid}",
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(validate_admin_role)],
)
def delete_user(uuid: uuid.UUID, session: SessionDep):
    return user_ct.delete_user(uuid, session)


@route.patch("/me", status_code=status.HTTP_200_OK)
def patch_user_me(
    session: SessionDep, user_info: UserUpdateMe, current_user: CurrentUser
):
    return user_ct.patch_user_me(session, user_info, current_user)


@route.patch("/me/password", status_code=status.HTTP_200_OK)
def update_password_user(
    session: SessionDep, user_info: UserResetPassword, current_user: CurrentUser
):
    return user_ct.update_password_user(session, user_info, current_user)


@route.delete("/me", status_code=status.HTTP_200_OK)
def delete_user_me(session: SessionDep, current_user: CurrentUser):
    return user_ct.delete_user_me(session, current_user)


@route.post("/signup", status_code=status.HTTP_201_CREATED)
def register_user(session: SessionDep, user_info: UserBase):
    return user_ct.register_user(session, user_info)
