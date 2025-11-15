from datetime import date
from typing import Literal
from sqlalchemy import delete, update

from sqlalchemy import select
from app.db.models.models import Task
from app.repositories.exceptions.repository_exeptions import RepositoryException
from app.repositories.implementations.sqlalchemy.base_repository import BaseSqlalchemyRepository
from app.schemas.dto import TaskDTO
from app.repositories.abc_repo.abc_task_repo import ITaskRepository
from sqlalchemy.exc import SQLAlchemyError

class TaskRepository(BaseSqlalchemyRepository, ITaskRepository[Task, TaskDTO]):
    model = Task
    
    async def get_by_range_date(
        self,
        date_start: date | None = None,
        date_end: date | None = None
        ) -> list[TaskDTO]:
        query = select(self.model)
        if date_start:
            query = query.where(self.model.date_post >= date_start)
        if date_end:
            query = query.where(self.model.date_post <= date_end)
        try:
            models = (await self.session.execute(query)).scalars().all()
            res = [self.model.serialize_to_dto(model, from_attributes=True) for model in models]
            return res
        except SQLAlchemyError as e:
            raise RepositoryException("Failed get tasks by range date") from e
            
    async def update_description(self, task_id: int, new_description: str) -> None:
        query = update(self.model).where(self.model.id == task_id).values(description=new_description)
        try:
            await self.session.execute(query)
        except SQLAlchemyError as e:
            raise RepositoryException("Failed update description of task") from e
    
    async def update_staus(
        self,
        task_id: int,
        status: Literal['process', 'finished', 'canceled']
    ) -> None:
        query = update(self.model).where(self.model.id == task_id).values(status=status)
        try:
            await self.session.execute(query)
        except SQLAlchemyError as e:
            raise RepositoryException("Failed update status of task") from e