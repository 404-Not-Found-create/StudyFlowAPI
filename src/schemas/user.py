# === Imports ===
from pydantic import BaseModel, ConfigDict


# === Schemas ===
class UserSchema(BaseModel):
    id: int
    username: str
    first_name: str
    last_name: str | None

    model_config = ConfigDict(from_attributes=True)


class UserCreateSchema(BaseModel):
    username: str
    password: str
    first_name: str
    last_name: str | None = None


class UserUpdateSchema(BaseModel):
    username: str | None = None
    password: str | None = None
    first_name: str | None = None
    last_name: str | None = None


class UserDeleteSchema(BaseModel):
    id: str | None = None
    username: str | None = None
