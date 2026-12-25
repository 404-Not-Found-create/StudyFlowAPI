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

    username: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    first_name: Mapped[str] = mapped_column(String)
    last_name: Mapped[str | None] = mapped_column(String, nullable=True)
    
    courses: Mapped[list["CourseORM"]] = relationship(
        "CourseORM", back_populates="owner", cascade="all, delete-orphan"
    )
