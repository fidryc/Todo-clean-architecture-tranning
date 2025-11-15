from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.routers.tasks import router as task_router
from app.api.v1.routers.tags import router as tag_router

app = FastAPI()

app.include_router(task_router)
app.include_router(tag_router)

@app.get('/test')
async def test():
    return settings.DB_URL