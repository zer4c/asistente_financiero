from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine, select
from src.modules.users.model import User
from datetime import datetime
from src.config import DATABASE_URL, SU_EMAIL, SU_PASSWORD, SU_USER
from src.modules.auth.jwt import get_password_hash

# echo para logs en dev, no quitar
engine = create_engine(DATABASE_URL, echo=True)


def iniciate_database():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        try:
            user_admin = session.exec(
                select(User).where(User.role == "admin")).first()

            if user_admin:
                print("exist")
                return
            superuser = User(
                email=SU_EMAIL,
                name=SU_USER,
                password=get_password_hash(SU_PASSWORD),
                role="admin",
                created_at=datetime.now(),
                updated_at=datetime.now(),
                birth_date=datetime(2000, 1, 1).date(),
            )
            session.add(superuser)
            session.commit()
            session.refresh(superuser)
            print("Superuser created")
        except Exception as e:
            print("Error creating superuser", e)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
