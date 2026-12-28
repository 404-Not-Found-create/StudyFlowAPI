# === Imports ===
from fastapi import APIRouter, status, HTTPException, Depends
from src.schemas.user import (
    UserSchema,
    UserCreateSchema,
    UserUpdateSchema,
)
from src.services.user import UserService
from src.depence import get_user_service
from src.exceptions.user import UserNotFound, UserAlreadyExists, NeedIdOrUsername

# === Create Router ===
router = APIRouter(
    prefix="/users",
    tags=["Users 👥"],
)


# === Endpoints ===
@router.get(
    path="",
    status_code=status.HTTP_200_OK,
    response_model=list[UserSchema],
    summary="Вернуть всех пользователей 👥",
    description="Возвращает всех пользователей из базы данных.",
)
async def get_all(
    user_service: UserService = Depends(get_user_service),
) -> list[UserSchema]:
    return await user_service.get_all()


@router.get(
    path="/{id}",
    status_code=status.HTTP_200_OK,
    response_model=UserSchema | None,
    summary="Вернуть пользователя 👤",
    description="Возвращает пользователя по ID из базы данных.",
)
async def get_by_id(
    id: int,
    user_service: UserService = Depends(get_user_service),
) -> UserSchema | None:
    try:
        return await user_service.get_by_id(id)
    except UserNotFound as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )


@router.post(
    path="",
    status_code=status.HTTP_201_CREATED,
    response_model=UserSchema,
    summary="Создать пользователя 👤",
    description="Создать и добавить нового пользователя в базу данных, после вернуть его ответом.",
)
async def create(
    payload: UserCreateSchema,
    user_service: UserService = Depends(get_user_service),
) -> UserSchema:
    try:
        return await user_service.create(payload)
    except UserAlreadyExists as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error),
        )


@router.delete(
    path="/id/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_model=None,
    summary="Удалить пользователя по ID 👤",
    description="Удалить пользователя из базы данных по ID.",
)
async def delete_by_id(
    id: int,
    user_service: UserService = Depends(get_user_service),
) -> None:
    try:
        await user_service.delete_by_id(id)
    except UserNotFound as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


@router.delete(
    path="/username/{username}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_model=None,
    summary="Удалить пользователя по username 👤",
    description="Удалить пользователя из базы данных по username.",
)
async def delete_by_username(
    username: str,
    user_service: UserService = Depends(get_user_service),
) -> None:
    try:
        await user_service.delete_by_username(username)
    except UserNotFound as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


@router.patch(
    path="/{id}",
    status_code=status.HTTP_202_ACCEPTED,
    response_model=UserSchema,
    summary="Обновить пользователя по ID 👤",
    description="Обновить пользователя из базы данных по ID.",
)
async def update(
    id: int,
    payload: UserUpdateSchema,
    user_service: UserService = Depends(get_user_service),
) -> UserSchema:
    try:
        return await user_service.update(id, payload)
    except UserNotFound as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )