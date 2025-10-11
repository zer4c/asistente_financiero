import uuid
from datetime import datetime
from typing import List, Optional

from sqlmodel import delete, func, select, update

from src.db.database import SessionDep
from src.modules.auth.jwt import get_password_hash, verify_password
from src.modules.dependencies import CurrentUser
from src.modules.response_schema import IResponseException
from src.modules.users.model import User
from src.modules.users.schema import (
    UserBase,
    UserPatch,
    UserResetPassword,
    UserResp,
    UserUpdateMe,
)


def get_user_by_email(session: SessionDep, email: str) -> Optional[UserResp]:
    try:
        user = session.exec(
            select(User).where(func.lower(User.email) == func.lower(email))
        ).first()
        return UserResp(**user.model_dump()) if user else None
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error getting user by email")


def create_user(session: SessionDep, user_info: UserBase) -> UserResp:
    try:
        user_info.password = get_password_hash(user_info.password)
        created_at = datetime.now()
        updated_at = created_at
        user = User(
            **user_info.model_dump(), created_at=created_at, updated_at=updated_at
        )

        session.add(user)
        session.commit()
        session.refresh(user)

        return UserResp(**user.model_dump())
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error on database")


def get_all_users(session: SessionDep, skip: int, limit: int) -> List[UserResp]:
    try:
        users = session.exec(select(User).offset(skip).limit(limit)).all()
        return [UserResp(**user.model_dump()) for user in users]
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error on database")


def get_user_by_id(session: SessionDep, uuid: uuid.UUID) -> Optional[UserResp]:
    try:
        user = session.exec(select(User).where(User.user_id == uuid)).first()
        return UserResp(**user.model_dump()) if user else None
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error on database")


def update_user(session: SessionDep, uuid: uuid.UUID, user_info: UserBase) -> UserResp:
    try:
        user_info.password = get_password_hash(user_info.password)
        updated_at = datetime.now()

        session.exec(
            update(User)
            .where(User.user_id == uuid)
            .values(**user_info.model_dump(), updated_at=updated_at)
        )
        session.commit()

        user = session.exec(select(User).where(User.user_id == uuid)).first()
        return UserResp(**user.model_dump())
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error on database")


def patch_user(session: SessionDep, uuid: uuid.UUID, user_info: UserPatch) -> UserResp:
    try:
        user_data = user_info.model_dump(exclude_unset=True)
        if "password" in user_data:
            user_data["password"] = get_password_hash(user_data["password"])
        user_data["updated_at"] = datetime.now()

        session.exec(update(User).where(User.user_id == uuid).values(**user_data))
        session.commit()

        user = session.exec(select(User).where(User.user_id == uuid)).first()
        return UserResp(**user.model_dump())
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error on database")


def delete_user(session: SessionDep, uuid: uuid.UUID) -> None:
    try:
        session.exec(delete(User).where(User.user_id == uuid))
        session.commit()
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error on database")


def patch_user_me(
    session: SessionDep, user_info: UserUpdateMe, current_user: CurrentUser
) -> UserResp:
    try:
        user_data = user_info.model_dump(exclude_unset=True)
        user_data["updated_at"] = datetime.now()

        for key, value in user_data.items():
            setattr(current_user, key, value)

        session.add(current_user)
        session.commit()
        session.refresh(current_user)

        return UserResp(**current_user.model_dump())
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error on database")


def update_password_user(
    session: SessionDep, user_info: UserResetPassword, current_user: CurrentUser
) -> None:
    try:
        current_user.password = get_password_hash(user_info.new_password)
        current_user.updated_at = datetime.now()

        session.add(current_user)
        session.commit()
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error on database")


def delete_user_me(session: SessionDep, current_user: CurrentUser) -> None:
    try:
        session.exec(delete(User).where(User.user_id == current_user.user_id))
        session.commit()
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Error on database")


def authenticate(session: SessionDep, email: str, password: str) -> Optional[UserResp]:
    try:
        user = session.exec(select(User).where(User.email == email)).first()
        print(user)
        if verify_password(password, user.password):
            print("nose")
            return UserResp(**user.model_dump())
        return None
    except Exception:
        session.rollback()
        raise IResponseException(status_code=400, detail="Erroooor on database")
