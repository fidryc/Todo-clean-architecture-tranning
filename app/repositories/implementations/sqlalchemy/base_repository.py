from app.core.logger import logger
from pydantic import BaseModel
from sqlalchemy import delete 
from app.db.models.models import Base
from app.repositories.abc_repository import IRepository
from typing import TypeVar, Generic
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert, select
from sqlalchemy.exc import SQLAlchemyError

from app.repositories.exceptions.repository_exeptions import RepositoryException

DTO  = TypeVar('DTO', bound=BaseModel)
MODEL = TypeVar('MODEL', bound=Base)

class BaseSqlalchemyRepository(IRepository, Generic[DTO, MODEL]):
    model: MODEL = None
    
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        
    async def get_by_id(self, id: int) -> DTO:
        try:
            query = select(self.model).where(self.model.id == id)
            obj = (await self.session.execute(query)).scalar_one_or_none()
            
            if not obj:
                return None
            return self.model.serialize_to_dto(obj, from_attributes=True)
        except SQLAlchemyError as e:
            raise RepositoryException("SQLAlchemy exc: Failed get_by") from e
    
    async def get_all(self) -> DTO:
        try:
            query = select(self.model)
            res = (await self.session.execute(query)).scalars().all()
            logger.debug("", extra={"res": res})
        except SQLAlchemyError as e:
            raise RepositoryException("SQLAlchemy exc: get all") from e
        
        return [self.model.serialize_to_dto(model, from_attributes=True) for model in res]
    
    async def add(self, dto) -> int:
        try:
            query = insert(self.model).values(**dto.model_dump()).returning(self.model.id)
            id = (await self.session.execute(query)).scalar()
            logger.debug("Add row", extra={"id": id})
            return id
        except SQLAlchemyError as e:
            logger.warning("Failed to add obj", exc_info=True)
            raise RepositoryException("SQLAlchemy exc: Failed add") from e
    
    async def get_by_filters(self, **filters) -> list[DTO]:
        try:
            query = select(self.model).where(*[getattr(self.model, k) == v for k, v in filters.items()])
            models = (await self.session.execute(query)).scalars().all()
            logger.debug("", extra={"models": models})
            return [
                self.model.serialize_to_dto(model, from_attributes=True)
                for model in models
                ]
        except SQLAlchemyError as e:
            raise RepositoryException("SQLAlchemy exc: Failed get by filters") from e
        
    async def get_by_filters(self, **filters) -> list[DTO]:
        try:
            query = select(self.model).where(*[getattr(self.model, k) == v for k, v in filters.items()])
            models = (await self.session.execute(query)).scalars().all()
            logger.debug("", extra={"models": models})
            return [
                self.model.serialize_to_dto(model, from_attributes=True)
                for model in models
                ]
        except SQLAlchemyError as e:
            raise RepositoryException("SQLAlchemy exc: Failed get by filters") from e
        
    async def delete_by_id(self, id: int) -> None:
        try:
            query = delete(self.model).where(self.model.id==id)
            await self.session.execute(query)
        except SQLAlchemyError as e:
            raise RepositoryException(f"SQLAlchemy exc: Failed delete {self.model}") from e