# === Imports ===
from contextlib import asynccontextmanager
from fastapi import FastAPI
import uvicorn

# --- Routers ---
from src.routers.user import router as user_router

# --- Settings ---
from src.core.config import settings

# --- Database ---
from src.database.session import engine

# --- Models ---
from src.models.course import CourseORM
from src.models.lesson import LessonORM
from src.models.user import UserORM
from src.models.base import Base


# === Create Lifespan ===
@asynccontextmanager
async def lifespan(_: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


# === Create App ===
app = FastAPI(
    title="StudyFlow 📚📖",
    lifespan=lifespan,
)
app.include_router(user_router)

# === Main Cycle ===
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=True,
    )
