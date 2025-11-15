from app.db.models.models import Tag
from app.repositories.implementations.sqlalchemy.base_repository import BaseSqlalchemyRepository
from app.schemas.dto import TagDTO
from app.repositories.abc_repo.abc_tag_repo import ITagRepository

class TagRepository(BaseSqlalchemyRepository, ITagRepository[Tag, TagDTO]):
    model = Tag