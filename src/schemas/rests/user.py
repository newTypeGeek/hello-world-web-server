import uuid
import pydantic


class UserDto(pydantic.BaseModel):
    username: pydantic.StrictStr


class UserDtoResponse(UserDto):
    id: uuid.UUID
    created_at: pydantic.AwareDatetime
    updated_at: pydantic.AwareDatetime
