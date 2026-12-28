# === Imports ===
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.user import UserORM
from sqlalchemy import select


# === Repository ===
class UserRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    # === Basic Methods ===
    async def get_all(self) -> list[UserORM]:
        users = await self.db.scalars(select(UserORM))
        return users.all()

    async def get_by_id(self, id: int) -> UserORM | None:
        return await self.db.get(UserORM, id)

    def create(
        self,
        username: str,
        password: str,
        first_name: str,
        last_name: str | None = None,
    ) -> UserORM:
        new_user = UserORM(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )

        self.db.add(new_user)
        return new_user

    async def delete(self, user_for_delete: UserORM) -> None:
        await self.db.delete(user_for_delete)

    # === Logic Methods ===
    async def get_by_username(self, username: str) -> UserORM | None:
        statement = select(UserORM).where(UserORM.username == username)
        result = await self.db.execute(statement)
        return result.scalar_one_or_none()
