# === Imports ===
from src.schemas.user import (
    UserCreateSchema,
    UserSchema,
    UserUpdateSchema,
    UserDeleteSchema,
)
from src.repositories.user import UserRepository
from sqlalchemy.ext.asyncio import AsyncSession
from src.exceptions.user import UserNotFound, UserAlreadyExists, NeedIdOrUsername


# === Service ===
class UserService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.user_repo = UserRepository(db)

    async def get_all(self) -> list[UserSchema]:
        users = await self.user_repo.get_all()
        return [UserSchema.model_validate(user) for user in users]

    async def get_by_id(self, id: int) -> UserSchema | None:
        user = await self.user_repo.get_by_id(id)

        if user is None:
            raise UserNotFound(f"Пользователь с ID ({id}) не найден.")

        return UserSchema.model_validate(user)

    async def create(self, payload: UserCreateSchema) -> UserSchema:
        if await self.user_repo.get_by_username(payload.username):
            raise UserAlreadyExists(
                f"Это имя пользователя занято ({payload.username})."
            )

        user = self.user_repo.create(
            username=payload.username,
            password=payload.password,
            first_name=payload.first_name,
            last_name=payload.last_name,
        )

        await self.db.commit()
        return UserSchema.model_validate(user)

    async def delete(self, payload: UserDeleteSchema) -> None:
        if not payload.username or not payload.id:
            raise NeedIdOrUsername("Нужно передать ID или Username")

        if payload.id:
            user = await self.user_repo.get_by_id(payload.id)
        if payload.username:
            user = await self.user_repo.get_by_username(payload.username)

        if user:
            await self.user_repo.delete(user)
            await self.db.commit()
        raise UserNotFound(
            f"Пользователь не найден по ID ({payload.id}) или username ({payload.username})."
        )
