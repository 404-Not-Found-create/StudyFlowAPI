# === Imports ===
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.course import CourseORM
from sqlalchemy import select

# === Repository ===
class CourseRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
    
    # === Basic Methods ===
    async def get_all(self) -> list[CourseORM]:
        courses = await self.db.scalars(select(CourseORM))
        return courses.all()
    
    async def get_by_id(self, id: int) -> CourseORM | None:
        return await self.db.get(CourseORM, id)
    
    def create(
        self,
        title: str, 
        img_url: str,
        owner_id: int,
        description: str | None = None
        ) -> CourseORM:
        new_course = CourseORM(
            title=title,
            description=description,
            img_url=img_url,
            owner_id=owner_id
        )
        
        self.db.add(new_course)
        return new_course
    
    async def delete(self, course_for_delete: CourseORM) -> None:
        await self.db.delete(course_for_delete)