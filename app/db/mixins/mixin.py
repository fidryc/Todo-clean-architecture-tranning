from typing import Generic, TypeVar, Type

DTO = TypeVar("dto")

class Mixin(Generic[DTO]):
    dto: Type[DTO]
    
    @classmethod
    def serialize_to_dto(cls, obj, *, from_attributes: bool) -> DTO:
        return cls.dto.model_validate(obj, from_attributes=from_attributes)