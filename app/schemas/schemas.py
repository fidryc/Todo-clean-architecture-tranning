from datetime import date
from typing import Literal
from pydantic import BaseModel, Field

class TagSchema(BaseModel):
    title: str = Field(min_length=1, max_length=64)
    

class TaskSchema(BaseModel):
    description: str = Field(min_length=1, max_length=1024)
    status: Literal['process', 'finished', 'canceled']
    tag_id: int