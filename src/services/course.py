# === Imports ===
from src.schemas.course import CourseSchema, CourseCreateSchema, CourseUpdateSchema
from src.repositories.course import CourseRepository
from sqlalchemy.ext.asyncio import AsyncSession
from src.exceptions.course import CourseNotFound


# === Service ===
class CourseService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.course_repo = CourseRepository(db)

    async def get_all(self) -> list[CourseSchema]:
        courses = await self.course_repo.get_all()
        return [CourseSchema.model_validate(course) for course in courses]
    
    async def get_by_id(self, id: int) -> CourseSchema | None:
        course = await self.course_repo.get_by_id(id)

        if course is None:
            raise CourseNotFound()

        return CourseSchema.model_validate(course)
    