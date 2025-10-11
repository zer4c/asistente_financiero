from datetime import datetime, timedelta

import jwt
from pwdlib import PasswordHash

from src.config import ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM, SECRET_KEY

__hasher = PasswordHash.recommended()


def create_access_token(user_id: str):
    time_loc = datetime.now()
    expiration = time_loc + timedelta(hours=int(ACCESS_TOKEN_EXPIRE_MINUTES))
    payload = {"sub": str(user_id), "exp": expiration, "iat": time_loc}
    token = jwt.encode(payload, key=SECRET_KEY, algorithm=ALGORITHM)
    return token


def verify_password(text_password: str, hashed_password: str):
    return __hasher.verify(text_password, hashed_password)


def get_password_hash(text_password: str):
    return __hasher.hash(text_password)
