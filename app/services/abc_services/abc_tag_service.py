from typing import Protocol

from app.repositories.abc_repository import IRepository
from app.schemas.dto import TagDTO
from app.schemas.schemas import TagSchema


class ITagService(Protocol):
    def __init__(self, tag_repo: IRepository): ...
        
    async def get_id_by_title(self, title: str) -> int: ...
    
    async def add(self, tag: TagSchema) -> int: ...
    
    async def get_all(self) -> list[TagDTO] | list: ...
    
        