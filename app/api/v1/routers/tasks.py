from datetime import date
from fastapi import APIRouter, Body, HTTPException
from app.db.session import session_maker
from app.repositories.implementations.sqlalchemy.base_uow import UnitOfWork
from app.core.logger import logger
from app.schemas.dto import TaskDTO
from app.schemas.schemas import TaskSchema
from app.services.exceptions.tag import TagServiceException
from app.services.exceptions.task import TaskServiceException
from app.services.implementations_services.tag_service import TagService
from app.services.implementations_services.task_service import TaskService
from app.api.depends.uow import UnitOfWorkDep

router = APIRouter(
    tags=["Задачи"],
    prefix="/api/v1/tasks"
)


@router.get(
    '/',
    response_model=list[TaskDTO]
)
async def get_tasks(uow: UnitOfWorkDep):
    try:
        return await TaskService(uow=uow).get_all()
    except TaskServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e

@router.get(
    '/task-by-id/',
    response_model=TaskDTO | None
)
async def get_task_by_id(task_id: int, uow: UnitOfWorkDep): 
    try:
        return await TaskService(uow=uow).get_by_id(id=task_id)
    except TaskServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e


@router.get('/by-date/')
async def get_tasks_by_date(date_post: date, uow: UnitOfWorkDep):
    try:
        task_service = TaskService(uow)
        res = await task_service.get_by_filters(date_post=date_post)
        return res
    except TaskServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e

@router.get(
    '/by-range/',
    response_model=list[TaskDTO]
)
async def get_tasks_by_date_range(
    uow: UnitOfWorkDep,
    date_start: date = None,
    date_end: date = None
):
    try:
        task_service = TaskService(uow)
        res = await task_service.get_by_range_date(
            date_start=date_start,
            date_end=date_end
        )
        return res
    except TaskServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e


@router.get(
    '/by-tag-title/{tag_name}',
    response_model=list[TaskDTO]
)
async def get_tasks_by_tag(tag_name: str, uow: UnitOfWorkDep):
    try:
        tag_service = TagService(uow)
        task_service = TaskService(uow)
        res = await task_service.get_by_tag_title(tag_service=tag_service, title=tag_name)
        return res
    except TagServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e
    except TaskServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e
    
    
@router.get(
    '/by-tag-id/{tag_id}',
    response_model=list[TaskDTO]
)
async def get_tasks_by_tag_id(tag_id: int, uow: UnitOfWorkDep):
    try:
        task_service = TaskService(uow)
        res = await task_service.get_by_filters(tag_id=tag_id)
        return res
    except TaskServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e

@router.post('/')
async def create_task(task: TaskSchema):
    try:
        async with UnitOfWork(session_factory=session_maker) as uow:
            logger.debug("enter uow")
            task_service = TaskService(uow)
            id = await task_service.add(task=task)
            await uow.commit()
            return id
    except TaskServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e

@router.patch('/update-description/{task_id}')
async def update_description(
    uow: UnitOfWorkDep,
    task_id: int,
    new_description: str = Body()
):
    try:
        task_service = TaskService(uow)
        res = await task_service.update_description(task_id=task_id, description=new_description)
        await uow.commit()
        return res
    except TaskServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e


@router.patch('/{task_id}/status/')
async def update_staus(
    uow: UnitOfWorkDep,
    task_id: int,
    new_status: str
):
    try:
        task_service = TaskService(uow)
        res = await task_service.update_staus(task_id=task_id, status=new_status)
        await uow.commit()
        return res
    except TaskServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e
    
    
@router.delete('/{task_id}')
async def delete_task(
    uow: UnitOfWorkDep,
    task_id: int
):
    try:
        task_service = TaskService(uow)
        await task_service.delete_task(task_id=task_id)
    except TaskServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e
    
    await uow.commit()