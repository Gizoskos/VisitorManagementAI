from typing import Optional

from pydantic import BaseModel, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Genel
    APP_NAME: str = "visitor_ai_backend"
    ENV: str = "development"

    DATABASE_URL: Optional[str] = None

    # Sadece uyumluluk için tutuluyor (full string kullandığın için fiilen kullanılmaz)
    DB_DRIVER: str = "psycopg2"

    # Diğer sistem ayarları
    STT_PROVIDER: str = "local"
    LLM_PROVIDER: str = "local"
    NOTIFICATION_PROVIDER: str = "console"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @model_validator(mode="after")
    def validate_database_url(self) -> "Settings":
        if not self.DATABASE_URL:
            raise RuntimeError(
                "DATABASE_URL not found. Please define it in your .env file."
            )
        return self


settings = Settings()