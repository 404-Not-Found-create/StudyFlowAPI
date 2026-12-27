# === Imports ===
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from collections.abc import AsyncGenerator
from src.core.config import settings

# === Create Engine & SessionMaker ===
engine = create_async_engine(url=settings.database_url)
SessionLocal = async_sessionmaker[AsyncSession](bind=engine, expire_on_commit=False)


# === Depence Func ===
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as session:
        yield session
