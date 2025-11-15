from datetime import date
from typing import Generic, Literal, Protocol, TypeVar
from app.repositories.abc_repository import IRepository

Dto = TypeVar("DTO")
Model = TypeVar("MODEL")

class ITaskRepository(IRepository[Dto, Model], Protocol):
    async def get_by_range_date(self, date_start: date | None, date_end: date | None) -> list[Dto]: ...
    
    async def update_description(
        self,
        task_id: int,
        new_description: str
    ) -> None: ...
    
    async def update_staus(
        self,
        task_id: int,
        status: Literal['process', 'finished', 'canceled']
    ) -> None: ...