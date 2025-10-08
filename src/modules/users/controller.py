import uuid

import src.modules.users.service as user_serv
from src.db.database import SessionDep
from src.modules.auth.jwt import verify_password
from src.modules.dependencies import CurrentUser
from src.modules.response_schema import IResponse, IResponseException
from src.modules.users.schema import (
    UserBase,
    UserPatch,
    UserResetPassword,
    UserUpdateMe,
)


def create_user(session: SessionDep, user_info: UserBase):
    current_user = user_serv.get_user_by_email(session, user_info.email)
    if current_user:
        raise IResponseException(status_code=400, detail="User already exists")
    if user_info.role not in ["admin", "user"]:
        raise IResponseException(status_code=400, detail="Role not valid")
    data = user_serv.create_user(session, user_info)
    response = IResponse(status_code=201, detail="User created", data=data)
    return response


def read_all_users(session: SessionDep, skip: int, limit: int):
    if skip == limit:
        raise IResponseException(status_code=400, detail="Not range")
    users = user_serv.get_all_users(session, skip, limit)
    response = IResponse(status_code=200, detail="Users retrieved", data=users)
    return response


def read_user(uuid: uuid.UUID, session: SessionDep):
    user = user_serv.get_user_by_id(session, uuid)
    if not user:
        raise IResponseException(status_code=404, detail="User not found")
    response = IResponse(status_code=200, detail="User retrieved", data=user)
    return response


def update_user(uuid: uuid.UUID, session: SessionDep, user_info: UserBase):
    user = user_serv.get_user_by_id(session, uuid)
    if not user:
        raise IResponseException(status_code=404, detail="User not found")
    user_email = user_serv.get_user_by_email(session, user_info.email)
    if user_email and user_email.user_id != uuid:
        raise IResponseException(status_code=400, detail="Email already in use")
    user = user_serv.update_user(session, uuid, user_info)
    response = IResponse(status_code=200, detail="User updated", data=user)
    return response


def patch_user(uuid: uuid.UUID, session: SessionDep, user_info: UserPatch):
    user = user_serv.get_user_by_id(session, uuid)
    if not user:
        raise IResponseException(status_code=404, detail="User not found")
    if user_info.email:
        user_email = user_serv.get_user_by_email(session, user_info.email)
        if user_email and user_email.user_id != uuid:
            raise IResponseException(status_code=400, detail="Email already in use")
    user = user_serv.patch_user(session, uuid, user_info)
    response = IResponse(status_code=200, detail="User patched", data=user)
    return response


def delete_user(uuid: uuid.UUID, session: SessionDep):
    user = user_serv.get_user_by_id(session, uuid)
    if not user:
        raise IResponseException(status_code=404, detail="User not found")
    user_serv.delete_user(session, uuid)
    response = IResponse(status_code=200, detail="User deleted")
    return response


def patch_user_me(
    current_user: CurrentUser, session: SessionDep, user_info: UserUpdateMe
):
    user = user_serv.get_user_by_id(session, current_user.user_id)
    if not user:
        raise IResponseException(status_code=404, detail="User not found")

    if user_info.email:
        email_user = user_serv.get_user_by_email(session, user_info.email)
        if email_user and email_user.user_id != current_user.user_id:
            raise IResponseException(status_code=400, detail="Email already in use")

    user = user_serv.patch_user_me(session, current_user.user_id, user_info)
    response = IResponse(status_code=200, detail="User updated", data=user)
    return response


def update_password_user(
    session: SessionDep, user_info: UserResetPassword, current_user: CurrentUser
):
    if not verify_password(user_info.old_password, current_user.password):
        raise IResponseException(status_code=400, detail="Password are the same")
    if user_info.old_password == user_info.new_password:
        raise IResponseException(status_code=400, detail="Password are the same")
    user_serv.update_password_user(session, user_info, current_user)
    response = IResponse(status_code=200, detail="Password updated")
    return response


def delete_user_me(session: SessionDep, current_user: CurrentUser):
    user_serv.delete_user_me(session, current_user)
    response = IResponse(status_code=200, detail="User deleted")
    return response


def register_user(session: SessionDep, user_info: UserBase):
    current_user = user_serv.get_user_by_email(session, user_info.email)
    if current_user:
        raise IResponseException(status_code=400, detail="User already exists")
    if user_info.role != "user":
        raise IResponseException(status_code=400, detail="Role not valid")
    data = user_serv.create_user(session, user_info)
    response = IResponse(status_code=201, detail="User created", data=data)
    return response
