from app.repositories.abc_uow import IUnitOfWork
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import sessionmaker

from app.repositories.exceptions.uow_exceptions import UnitOfWorkSQLAlchemyExc
from app.repositories.implementations.sqlalchemy.base_repository import BaseSqlalchemyRepository
from app.repositories.implementations.sqlalchemy.repo.task import TaskRepository
from app.core.logger import logger
from app.repositories.implementations.sqlalchemy.repo.tag import TagRepository


class UnitOfWork(IUnitOfWork[AsyncSession, BaseSqlalchemyRepository]):
    def __init__(self, session_factory: sessionmaker):
        self.__session: AsyncSession | None = None
        self.__session_factory = session_factory
        
        self.__TagRepository: TagRepository | None = None
        self.__TaskRepository: TaskRepository | None = None
    
    async def __aenter__ (self):
        self.__session = self.__session_factory()
        logger.debug("session open", extra={"session": self.__session})
        return self
        
    async def __aexit__(self, exc_type=None, exc_value=None, traceback=None):
        if exc_type:
            logger.warning(
                "Rollback uow",
                extra={
                    "exc_type": exc_type,
                    "exc_value": exc_value,
                    "traceback": traceback
                    }
                )
            await self.rollback()
        await self.close()
        
    async def commit(self) -> None:
        if self.__session:
            logger.debug("commit uow")
            await self.__session.commit()
            logger.debug("commit success")
        
    async def rollback(self) -> None:
        if self.__session:
            await self.__session.rollback()
        
    async def close(self) -> None:
        if self.__session:
            await self.__session.close()
    
    @property
    def task_repository(self) -> TaskRepository:
        if not self.__session:
            logger.warning("Uow cannot serve a TaskRepository repository without a session")
            raise UnitOfWorkSQLAlchemyExc("Нет сессии для получения репозитория")
        
        if not self.__TaskRepository:
            self.__TaskRepository = TaskRepository(self.__session)
        return self.__TaskRepository
    
    @property
    def tag_repository(self) -> TagRepository:
        if not self.__session:
            logger.warning("Uow cannot serve a TagRepository repository without a session")
            raise UnitOfWorkSQLAlchemyExc("Нет сессии для получения репозитория")
        
        if not self.__TagRepository:
            self.__TagRepository = TagRepository(self.__session)
        return self.__TagRepository
    