# === Imports ===
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.lesson import LessonORM
from sqlalchemy import select

# === Repository ===
class LessonRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
    
    # === Basic Methods ===
    async def get_all(self) -> list[LessonORM]:
        lessons = await self.db.scalars(select(LessonORM))
        return lessons.all()
    
    async def get_by_id(self, id: int) -> LessonORM | None:
        return await self.db.get(LessonORM, id)
    
    def create(
        self,
        title: str,
        text_value: str,
        course_id: int,
        img_url: str | None = None,
        description: str | None = None
    ) -> LessonORM:
        new_lesson = LessonORM(
            title=title,
            description=description,
            img_url=img_url,
            text_value=text_value,
            course_id=course_id
        )
        
        self.db.add(new_lesson)
        return new_lesson
    
    async def delete(self, lesson_for_delete: LessonORM) -> None:
        await self.db.delete(lesson_for_delete)