# === Imports ===
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer

# === Model ===
class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)