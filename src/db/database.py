from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine

from src.config import DATABASE_URL

# echo para logs en dev, no quitar
engine = create_engine(DATABASE_URL, echo=True)


def iniciate_database():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
