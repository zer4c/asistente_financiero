from typing import Annotated

import jwt
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

from src.config import ALGORITHM, SECRET_KEY
from src.db.database import SessionDep
from src.modules.response_schema import IResponseException
from src.modules.users.model import User

oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/token")
TokenDep = Annotated[str, Depends(oauth2)]


def get_current_user(session: SessionDep, token: TokenDep):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        token_data = str(payload["sub"])
    except Exception:
        raise IResponseException(
            status_code=403,
            detail="Could not validate credentials",
        )
    user = session.get_one(User, token_data)
    if not user:
        raise IResponseException(status_code=404, detail="User not found")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def validate_admin_role(user: CurrentUser):
    if user.role != "admin":
        raise IResponseException(status_code=403, detail="User dont have privileges")
