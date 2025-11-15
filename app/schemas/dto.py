from datetime import date
from typing import Literal
from pydantic import BaseModel, Field

class TagDTO(BaseModel):
    id: int
    title: str = Field(min_length=1, max_length=64)
    

class TaskDTO(BaseModel):
    id: int
    description: str = Field(min_length=1, max_length=1024)
    date_post: date
    date_update: date
    status: Literal['process', 'finished', 'canceled']
    tag_id: int