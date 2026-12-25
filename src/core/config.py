# === Imports ===
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr
from sqlalchemy import URL

# === Settings ===
class Settings(BaseSettings):
    # === Api ===
    API_HOST: str
    API_PORT: int
    # === DataBase ===
    DB_USER: str
    DB_PASS: SecretStr
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str

    # === URL ===
    @property
    def database_url(self) -> URL:
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.DB_USER,
            password=self.DB_PASS.get_secret_value(),
            host=self.DB_HOST,
            port=self.DB_PORT,
            database=self.DB_NAME
        )

    # === Config ===
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8'
    )

# === Class Object ===
settings = Settings()