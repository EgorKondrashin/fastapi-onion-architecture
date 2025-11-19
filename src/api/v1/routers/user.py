from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import UUID4
from starlette.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT

from src.api.v1.services.user import UserService
from src.schemas.user import (
    CreateUserRequest,
    CreateUserResponse,
    UserDB,
    UserResponse,
)

router = APIRouter(prefix='/user')


@router.post(
    path='/',
    status_code=HTTP_201_CREATED,
)
async def create_user(
    user: CreateUserRequest,
    service: Annotated[UserService, Depends()],
) -> CreateUserResponse:
    created_user: UserDB = await service.create_user(user)
    return CreateUserResponse(payload=created_user)


@router.get(
    path='/{user_id}',
    status_code=HTTP_200_OK,
)
async def get_user(
    user_id: UUID4,
    service: Annotated[UserService, Depends()],
) -> UserResponse:
    user: UserDB | None = await service.get_user_by_id(user_id)
    return UserResponse(payload=user)


@router.delete(
    path='/{user_id}',
    status_code=HTTP_204_NO_CONTENT,
)
async def delete_user(
    user_id: UUID4,
    service: Annotated[UserService, Depends()],
) -> None:
    await service.delete_user(user_id)
