from fastapi import Depends
from app.db.session import session_maker
from app.repositories.implementations.sqlalchemy.base_uow import UnitOfWork
from typing import Annotated

async def get_uow_sqlalchemy():
    
    async with UnitOfWork(session_factory=session_maker) as uow:
        yield uow

UnitOfWorkDep = Annotated[UnitOfWork, Depends(get_uow_sqlalchemy)]