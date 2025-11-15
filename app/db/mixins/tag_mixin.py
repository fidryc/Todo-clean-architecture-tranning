from app.db.mixins.mixin import Mixin
from app.schemas.dto import TagDTO


class TagMixin(Mixin[TagDTO]):
    dto = TagDTO
    