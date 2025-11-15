from app.db.mixins.mixin import Mixin
from app.schemas.dto import TaskDTO


class TaskMixin(Mixin[TaskDTO]):
    dto = TaskDTO