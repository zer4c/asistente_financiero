from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

import src.modules.auth.controller as auth_ct
from src.db.database import SessionDep

oauth2 = OAuth2PasswordBearer(tokenUrl="/token")

route = APIRouter()


@route.post("/token")
def login_access_token(
    session: SessionDep, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
):
    return auth_ct.login_token(session, form_data)
