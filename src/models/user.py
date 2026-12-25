# === Imports ===
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from typing import TYPE_CHECKING
from .base import Base

if TYPE_CHECKING:
    from .course import CourseORM


# === Model ===
class UserORM(Base):
    __tablename__ = "users"

    username: Mapped[str] = mapped_column(String)
    password: Mapped[int] = mapped_column(String)

    courses: Mapped[list["CourseORM"] | None] = relationship(
        "CourseORM", back_populates="owner"
    )
