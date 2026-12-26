# === Imports ===
from pydantic import BaseModel, ConfigDict

# === Schemas ===
class CourseSchema(BaseModel):
    id: int
    title: str
    description: str | None
    img_url: str
    owner_id: int 

    model_config = ConfigDict(from_attributes=True)

class CourseCreateSchema(BaseModel):
    title: str
    description: str | None = None
    img_url: str

class CourseUpdateSchema(BaseModel):
    title: str | None = None
    description: str | None = None
    img_url: str | None = None