# === Imports ===
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Text
from typing import TYPE_CHECKING
from .base import Base

if TYPE_CHECKING:
    from .course import CourseORM

# === Model ===
class LessonORM(Base):
    __tablename__ = "lessons"

    title: Mapped[str] = mapped_column(String)
    description: Mapped[str | None] = mapped_column(String, nullable=True)
    img_url: Mapped[str | None] = mapped_column(String, nullable=True)
    text_value: Mapped[str] = mapped_column(Text)

    course_id: Mapped[int] = mapped_column(ForeignKey('courses.id', ondelete="CASCADE"))
    course: Mapped["CourseORM"] = relationship(
        "CourseORM", back_populates="lessons"
    )