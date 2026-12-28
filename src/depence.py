# === Imports ===
from sqlalchemy.ext.asyncio import AsyncSession
from src.services.course import CourseService
from src.services.lesson import LessonService
from src.services.user import UserService
from src.database.session import get_db
from fastapi import Depends


# === Depences Func ===
async def get_user_service(db: AsyncSession = Depends(get_db)):
    return UserService(db)


async def get_course_service(db: AsyncSession = Depends(get_db)):
    return CourseService(db)


async def get_lesson_service(db: AsyncSession = Depends(get_db)):
    return LessonService(db)
