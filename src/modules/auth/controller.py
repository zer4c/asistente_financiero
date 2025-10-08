from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm

import src.modules.auth.jwt as auth_jwt
import src.modules.users.service as user_service
from src.db.database import SessionDep
from src.modules.response_schema import IResponseException


def login_token(
    session: SessionDep, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
):
    user = user_service.authenticate(
        session=session, email=form_data.username, password=form_data.password
    )
    if not user:
        raise IResponseException(status_code=400, detail="Incorrect user or email")
    token = auth_jwt.create_access_token(user.user_id)
    return token
