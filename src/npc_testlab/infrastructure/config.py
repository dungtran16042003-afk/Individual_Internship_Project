"""Cấu hình đọc từ biến môi trường và file `.env` (mẫu: `.env.example`)."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        env_ignore_empty=True,  # `KEY=` để trống như .env.example = dùng giá trị mặc định
    )

    werewolf_repo_path: Path | None = None  # bản fork của game; None = bỏ qua test tích hợp
    werewolf_python: str = "python"  # Python trong venv riêng của game
    mongo_uri: str = "mongodb://localhost:27017"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Singleton: cả tiến trình dùng chung một Settings."""
    return Settings()
