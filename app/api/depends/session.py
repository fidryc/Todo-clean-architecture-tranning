from fastapi import Depends
from app.db.session import session_maker
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

async def get_sesion():
    async with session_maker() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(get_sesion)]
        