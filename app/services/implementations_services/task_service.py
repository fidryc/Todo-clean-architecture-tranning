from datetime import date
from typing import Literal
from app.services.abc_services.abc_task_service import ITaskService
from app.services.abc_services.abc_tag_service import ITagService
from app.core.logger import logger
from app.repositories.abc_uow import IUnitOfWork
from app.repositories.exceptions.repository_exeptions import RepositoryException
from app.services.exceptions.task import TaskServiceException
from app.schemas.dto import TaskDTO
from app.schemas.schemas import TaskSchema

class TaskService(ITaskService):
    def __init__(self, uow: IUnitOfWork):
        self.uow = uow
        
    async def get_all(self):
        try:
            tasks = await self.uow.task_repository.get_all()
            logger.debug("TaskService: get all tasks")
            return tasks
        except RepositoryException as e:
            logger.debug(
                "TaskService: failed get all tasks",
                exc_info=True
                )
            raise TaskServiceException("Error with task repository: failed get by id", status_code_http=500) from e
        except Exception as e:
            logger.debug(
                "TaskService: unknow error",
                exc_info=True
                )
            raise TaskServiceException("TaskService: unknow error", status_code_http=500) from e
        
    async def get_by_id(self, id: int) -> TaskDTO:
        try:
            task = await self.uow.task_repository.get_by_id(id=id)
            logger.debug("TaskService: get all tasks")
            return task
        except RepositoryException as e:
            logger.debug(
                "TaskService: failed get by id",
                exc_info=True
                )
            raise TaskServiceException("Error with task repository: failed get by id", status_code_http=500) from e
        except Exception as e:
            logger.debug(
                "TaskService: unknow error",
                exc_info=True
                )
            raise TaskServiceException("TaskService: unknow error", status_code_http=500) from e
    
    async def get_by_tag_title(self, tag_service: ITagService, title: str) -> TaskDTO:
        tag_id = await tag_service.get_id_by_title(title)
        try:
            res = await self.uow.task_repository.get_by_filters(tag_id=tag_id)
            logger.debug(
                "TaskService: get tasks by tag_id",
                extra={"res": res},
                exc_info=True
                )
            return res
        except RepositoryException as e:
            logger.debug(
                "TaskService: failed get tasks by tag_id",
                exc_info=True
                )
            raise TaskServiceException("Error with task repository: failed get by id", status_code_http=500) from e
        except Exception as e:
            logger.debug(
                "TaskService: unknow error",
                exc_info=True
                )
            raise TaskServiceException("TaskService: unknow error", status_code_http=500) from e
    
    async def get_by_filters(self, **filters) -> list[TaskDTO]:
        try:
            res = await self.uow.task_repository.get_by_filters(**filters)
            return res
        except RepositoryException as e:
            logger.debug(
                "TaskService.RepositoryException: Failed get by filters",
                exc_info=True,
                extra={"tag_id": filters}
                )
            raise TaskServiceException("Failed get by filters", status_code_http=500) from e
        except Exception as e:
            logger.debug(
                "TaskService: Unknow error",
                exc_info=True,
                )
            raise TaskServiceException("Unknow error", status_code_http=500) from e
        
    @staticmethod
    def __validate_dates(date_start: date, date_end: date) -> None:
        if date_start and not isinstance(date_start, date):
            raise TaskServiceException("Uncorrect date_start", status_code_http=409)
        if date_end and not isinstance(date_end, date):
            raise TaskServiceException("Uncorrect date_end", status_code_http=409)
        if date_start and date_end and date_end < date_start:
            raise TaskServiceException("Uncorrect dates: date_end < date_start", status_code_http=409)
            
    async def get_by_range_date(self, date_start: date=None, date_end: date=None) -> list[TaskDTO]:
        self.__validate_dates(date_start=date_start, date_end=date_end)
        try:
            res = await self.uow.task_repository.get_by_range_date(date_start=date_start, date_end=date_end)
            return res
        except RepositoryException as e:
            logger.debug(
                "TaskService.RepositoryException: Failed get by filters",
                exc_info=True
                )
            raise TaskServiceException("Failed get by filters", status_code_http=500) from e
        except Exception as e:
            logger.debug(
                "TaskService: Unknow error",
                exc_info=True,
            )
            raise TaskServiceException("Unknow error", status_code_http=500) from e
        
    async def add(self, task: TaskSchema):
        self.__validate_task(task)
        try:
            id = await self.uow.task_repository.add(dto=task)
            return id
        except RepositoryException as e:
            logger.debug(
                "Task repository exception: failed add the task",
                exc_info=True
            )
            raise TaskServiceException("Error with task repository: failed add task", status_code_http=500) from e
        except Exception as e:
            logger.debug(
                "TaskService: unknow error",
                exc_info=True
                )
            raise TaskServiceException("TaskService: unknow error", status_code_http=500) from e
        
    @staticmethod
    def __validate_task(task: TaskSchema):
        task_dict = task.model_dump()
        validators = {
            "description": lambda k: isinstance(task_dict[k], str) and len(task_dict[k]) >= 1,
            "status": lambda k: task_dict[k] in ("process", "finished", "canceled"),
            "tag_id": lambda k: task_dict[k] > 0
        }
        for key, validate_func in validators.items():
            if not validate_func(key):
                raise TaskServiceException(f"Validate error with column '{key}' ", status_code_http=409)
            
    async def update_description(self, task_id: int, description: str):
        try:
            await self.uow.task_repository.update_description(
                task_id=task_id,
                new_description=description
            )
        except RepositoryException as e:
            raise TaskServiceException(
                "RepositoryException: Failed update task description",
                status_code_http=500
            ) from e
        except Exception as e:
            raise TaskServiceException(
                "Unknow Exception: Failed update task description",
                status_code_http=500
            ) from e
        
    @staticmethod
    def __validate_status(status: str):
        if not (status in ("process", "finished", "canceled")):
            raise TaskServiceException(
                "TaskServiceException: Failed to validate a status",
                status_code_http=500
            )
        
    async def update_staus(
        self,
        task_id: int,
        status: Literal['process', 'finished', 'canceled']
    ) -> None:
        self.__validate_status(status=status)
        try:
            await self.uow.task_repository.update_staus(
                task_id=task_id,
                status=status
            )
        except RepositoryException as e:
            raise TaskServiceException(
                "RepositoryException: Failed update task description",
                status_code_http=500
            ) from e
        except Exception as e:
            raise TaskServiceException(
                "Unknow Exception: Failed update task description",
                status_code_http=500
            ) from e
            
    async def delete_task(
        self,
        task_id: int
    ) -> None:
        try:
            await self.uow.task_repository.delete_by_id(id=task_id)
        except RepositoryException as e:
            raise TaskServiceException(
                "RepositoryException: Failed delete task",
                status_code_http=500
            ) from e
        except Exception as e:
            raise TaskServiceException(
                "Unknow Exception: Failed delete task",
                status_code_http=500
            ) from e
        