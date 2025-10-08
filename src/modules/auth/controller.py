from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm

import modules.auth.jwt as auth_jwt
import modules.users.service as user_service
from modules.response_schema import IResponse, IResponseException


def login_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = user_service.authenticate(
        email=form_data.username, password=form_data.password
    )
    if not user:
        raise IResponseException(status_code=400, detail="Incorrect user or email")
    token = auth_jwt.create_access_token(user.user_id)
    return token


