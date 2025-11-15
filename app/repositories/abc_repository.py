from typing import Any, Protocol, Generic, TypeVar

Dto = TypeVar("DTO")
Model = TypeVar("MODEL")
Filters = TypeVar("MODEL")

class IRepository(Protocol, Generic[Dto, Model]):
    model: Model
    
    def __init__(self, session: Any) -> None:
        self.session = session

    async def get_by_id(self, id: int) -> Dto | None: ...
    
    async def get_all(self) -> list[Dto] | None: ...

    async def add(self, dto: Dto) -> None: ...
    
    async def get_by_filters(self, **filters) -> list[Dto] | None: ...
    
    async def delete_by_id(self, id: int) -> None: ...

