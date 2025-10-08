from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi import APIRouter, Depends
from typing import Annotated
import modules.auth.controller as auth_ct

oauth2 = OAuth2PasswordBearer(tokenUrl="/token")

router = APIRouter()

@router.post("/token")
def login_access_token(form_data : Annotated[OAuth2PasswordRequestForm ,Depends()]):
    return auth_ct.login_token(form_data)

