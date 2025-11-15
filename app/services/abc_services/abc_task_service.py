from typing import Literal, Protocol, Generic, TypeVar

from app.services.abc_services.abc_tag_service import ITagService

Uow = TypeVar("Uow")
Dto = TypeVar("Dto")

class ITaskService(Protocol, Generic[Uow, Dto]):
    def __init__(self, uow: Uow) -> None:
        self.uow = uow
        
    async def get_all(self) -> list[Dto]: ...
    
    async def get_by_id(self, id: int) -> Dto: ...
    
    async def get_by_tag_title(self, tag_service: ITagService, title: str) -> list[Dto]: ...
    
    async def get_by_filters(self, tag_id: int) -> list[Dto]: ...
    
    async def add(self, task: Dto): ...
    
    async def update_description(self, task_id: int, description: str) -> None: ...
    
    async def update_staus(
        self,
        task_id: int,
        status: Literal['process', 'finished', 'canceled']
    ) -> None: ...
    
    async def delete_task(
        self,
        task_id: int
    ) -> None: ...
    