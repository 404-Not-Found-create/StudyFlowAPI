# === Imports ===
from src.schemas.user import (
    UserCreateSchema,
    UserSchema,
    UserUpdateSchema,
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

    async def delete_by_id(self, id: int) -> None:
        user = await self.user_repo.get_by_id(id)

        if user is None:
            raise UserNotFound(f"Пользователь с ID ({id}) не найден.")
        
        await self.user_repo.delete(user)
        await self.db.commit()

    async def delete_by_username(self, username: str) -> None:
        user = await self.user_repo.get_by_username(username)

        if user is None:
            raise UserNotFound(f"Пользователь с username ({username}) не найден.")
        
        await self.user_repo.delete(user)
        await self.db.commit()


    async def update(self, id: int, user_update: UserUpdateSchema) -> UserSchema:
        user = await self.user_repo.get_by_id(id)

        if user is None:
            raise UserNotFound(f"Пользователь с ID ({id}) не найден.")
        
        if user_update.username is not None:
            user.username = user_update.username

        if user_update.password is not None:
            user.password = user_update.password

        if user_update.first_name is not None:
            user.first_name = user_update.first_name

        if user_update.last_name is not None:
            user.last_name = user_update.last_name

        await self.db.commit()
        return UserSchema.model_validate(user)