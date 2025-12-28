"""Конфигурация приложения."""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Настройки приложения."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    postgres_user: str = "ege_user"
    postgres_password: str = "ege_password"
    postgres_db: str = "ege_database"
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    database_url: str = ""

    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_title: str = "EGE Scores API"
    api_version: str = "1.0.0"
    api_description: str = "REST API for managing student EGE scores"

    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    log_format: Literal["json", "text"] = "json"

    @property
    def async_database_url(self) -> str:
        """Получить асинхронный URL базы данных."""
        if self.database_url:
            return self.database_url
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def sync_database_url(self) -> str:
        """Получить синхронный URL базы данных для Alembic."""
        return (
            f"postgresql://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


@lru_cache
def get_settings() -> Settings:
    """Получить кешированный экземпляр настроек."""
    return Settings()
