from app.schemas.schemas import TagSchema
from app.services.abc_services.abc_tag_service import ITagService
from app.core.logger import logger
from app.repositories.abc_uow import IUnitOfWork
from app.repositories.exceptions.repository_exeptions import RepositoryException
from app.services.exceptions.tag import TagServiceException
from app.schemas.dto import TagDTO

class TagService(ITagService):
    def __init__(self, uow: IUnitOfWork):
        self.uow = uow
        
    async def get_id_by_title(self, title: str) -> int:
        try:
            tags = (await self.uow.tag_repository.get_by_filters(title=title))
            logger.debug("Get tags by title", extra={"tags": tags})
        except RepositoryException as e:
            logger.warning("Error with TagRepository")
            raise TagServiceException("Tag Service Error: Failed get a title of tag by id", status_code_http=500) from e
        except Exception as e:
            logger.warning("Unknow error")
            raise TagServiceException("Tag Service Error: Unknow error with tag repository", status_code_http=500) from e

        if tags:
            return tags[0].id
        return None
        
    async def add(self, tag: TagSchema) -> int:
        try:
            tag_id = (await self.uow.tag_repository.add(dto=tag))
            logger.debug("Add tag", extra={"tag": tag})
            return tag_id
        except RepositoryException as e:
            raise TagServiceException("Tag Service Error: Failed to add a tag", status_code_http=500) from e
        except Exception as e:
            logger.warning("Unknow error")
            raise TagServiceException("Tag Service Error: Unknow error with tag repository", status_code_http=500) from e
    
    async def get_all(self) -> list[TagDTO]:
        try:
            tags = (await self.uow.tag_repository.get_all())
            logger.debug("Get all tags", extra={"tags": tags})
            return tags
        except RepositoryException as e:
            logger.warning("Error with TagRepository", extra=True)
            raise TagServiceException("Tag Service Error: Failed get a title of tag by id", status_code_http=500) from e
        except Exception as e:
            logger.warning("Unknow error", extra=True)
            raise TagServiceException("Tag Service Error: Unknow error with tag repository", status_code_http=500) from e