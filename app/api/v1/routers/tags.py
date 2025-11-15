from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.api.depends.session import SessionDep
from app.api.depends.uow import UnitOfWorkDep
from app.db.models.models import Tag
from app.repositories.implementations.sqlalchemy.repo.tag import TagRepository
from app.schemas.schemas import TagSchema
from app.schemas.dto import TagDTO
from app.core.logger import logger
from app.repositories.implementations.sqlalchemy.base_uow import UnitOfWork
from app.db.session import session_maker
from app.services.implementations_services.tag_service import TagService
from app.services.exceptions.tag import TagServiceException

router = APIRouter(
    prefix="/api/v1/tags",
    tags=["Категории"]
)

@router.get(
    '/',
    response_model=list[TagDTO]
    )
async def get_all(uow: UnitOfWorkDep):
    try:
        objs = await TagService(uow=uow).get_all()
        logger.debug("get tags", extra={"tags": objs})
        return objs
    except TagServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e

@router.get(
    '/get_id_by_title/',
    response_model=int)
async def get_by_title(title: str, uow: UnitOfWorkDep):
    try:
        title = await TagService(uow=uow).get_id_by_title(title)
        return title
    except TagServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e

@router.post(
    '/',
    response_model=int
    )
async def create_tag(tag: TagSchema, uow: UnitOfWorkDep):
    try:
        logger.debug("enter uow")
        tag_service = TagService(uow)
        id = await tag_service.add(tag)
        await uow.commit()
        return id
    except TagServiceException as e:
        raise HTTPException(status_code=e.status_code_http, detail=e.args[0]) from e
