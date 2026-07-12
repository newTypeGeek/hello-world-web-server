import uuid

import fastapi

import exceptions
from services.user import User
from schemas.rests.user import UserDto, UserDtoResponse

routers = fastapi.APIRouter(prefix="/users")


@routers.post("")
def create_user(
    user: UserDto,
) -> UserDtoResponse:
    user_service = User()

    try:
        user_dto_response = user_service.create_user(user)
        return user_dto_response
    except exceptions.UserAlreadyExists as e:
        raise fastapi.HTTPException(
            status_code=fastapi.status.HTTP_409_CONFLICT,
            detail=str(e),
        ) from e


@routers.get("")
def list_users() -> list[UserDtoResponse]:
    user_service = User()
    return user_service.list_users()


@routers.get("/{user_id}")
def get_user(
    user_id: uuid.UUID,
) -> UserDtoResponse:
    user_service = User()
    try:
        return user_service.get_user(user_id)
    except exceptions.UserNotFound as e:
        raise fastapi.HTTPException(
            status_code=fastapi.status.HTTP_404_NOT_FOUND,
            detail=str(e),
        ) from e


@routers.patch("/{user_id}")
def update_user(
    user_id: uuid.UUID,
    user: UserDto,
) -> UserDtoResponse:
    user_service = User()
    try:
        return user_service.update_user(user_id=user_id, username=user.username)
    except exceptions.UserNotFound as e:
        raise fastapi.HTTPException(
            status_code=fastapi.status.HTTP_404_NOT_FOUND,
            detail=str(e),
        ) from e


@routers.delete("/{user_id}")
def delete_user(
    user_id: uuid.UUID,
) -> None:
    user_service = User()
    user_service.delete_user(user_id)
