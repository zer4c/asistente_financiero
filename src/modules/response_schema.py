from typing import Dict, Generic, TypeVar

from fastapi import HTTPException
from pydantic import BaseModel

T = TypeVar("T")


class IResponse(BaseModel, Generic[T]):
    detail: str
    status_code: int
    ok: bool = True
    data: T | None = None
    page: int | None = None
    offset: int | None = None


class IResponseException(HTTPException):
    def __init__(
        self,
        status_code: int,
        detail: str,
        headers: Dict[str, str] | None = None,
        ok: bool = False,
        data: T | None = None,
    ):
        super().__init__(status_code=status_code, detail=detail, headers=headers)
        self.ok = ok
        self.data = data
