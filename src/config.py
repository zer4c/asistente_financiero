import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Auth env
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")

# Superuser env
SU_USER = os.getenv("SU_USER")
SU_PASSWORD = os.getenv("SU_PASSWORD")
SU_EMAIL = os.getenv("SU_EMAIL")
