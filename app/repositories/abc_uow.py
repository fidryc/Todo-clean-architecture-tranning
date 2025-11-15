from typing import Generic, TypeVar
from typing import Protocol
from app.repositories.abc_repo.abc_tag_repo import ITagRepository
from app.repositories.abc_repo.abc_task_repo import ITaskRepository
from app.repositories.abc_repository import IRepository

SessionFactory = TypeVar("SessionFactory")
RepositoryImplementation = TypeVar("RepositoryImplementation")

class IUnitOfWork(Protocol, Generic[SessionFactory, RepositoryImplementation]):
    __TagRepository: RepositoryImplementation | None = None
    __TaskRepository: RepositoryImplementation | None = None
    
    def __init__(self, __session_factory: SessionFactory):
        self.__session_factory = __session_factory
        self.__session = None
        
    async def __aenter__ (self) -> None: ...
    
    async def __aexit__(self) -> None: ...
    
    async def commit(self) -> None: ...
    
    async def rollback(self) -> None: ...
             
    async def close(self) -> None: ...
    
    @property
    def tag_repository() -> ITagRepository: ...
    
    @property
    def task_repository() -> ITaskRepository: ...