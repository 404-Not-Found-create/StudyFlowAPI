# === Imports ===
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from typing import TYPE_CHECKING
from .base import Base

if TYPE_CHECKING:
    from .user import UserORM
    from .lesson import LessonORM


# === Model ===
class CourseORM(Base):
    __tablename__ = "courses"

    title: Mapped[str] = mapped_column(String)
    description: Mapped[str | None] = mapped_column(String, nullable=True)
    img_url: Mapped[str] = mapped_column(String)

    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    owner: Mapped["UserORM"] = relationship("UserORM", back_populates="courses")

    lessons: Mapped[list["LessonORM"]] = relationship(
        "LessonORM", back_populates="course", cascade='all, delete-orphan'
    )
