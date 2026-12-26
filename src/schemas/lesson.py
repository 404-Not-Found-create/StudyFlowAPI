# === Imports ===
from pydantic import BaseModel, ConfigDict


# === Schemas ===
class LessonSchema(BaseModel):
    id: int
    title: str
    description: str | None
    img_url: str | None
    text_value: str
    course_id: int

    model_config = ConfigDict(from_attributes=True)


class LessonCreateSchema(BaseModel):
    title: str
    description: str | None = None
    img_url: str | None = None
    text_value: str


class LessonUpdateSchema(BaseModel):
    title: str | None = None
    description: str | None = None
    img_url: str | None = None
    text_value: str | None = None
