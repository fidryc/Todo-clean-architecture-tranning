from typing import Generic, Protocol, TypeVar
from app.repositories.abc_repository import IRepository

Dto = TypeVar("DTO")
Model = TypeVar("MODEL")

class ITagRepository(IRepository[Dto, Model], Protocol):
    ...