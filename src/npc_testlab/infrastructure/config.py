"""Cấu hình đọc từ biến môi trường và file `.env` (mẫu: `.env.example`)."""

from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr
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

    # LLM của TestLab (ADR-009). Tên riêng để không trùng MODEL_*, API_KEY của game.
    llm_provider: str = "fake"  # fake: không gọi mạng · openai: mọi API cùng định dạng OpenAI
    llm_base_url: str = ""  # URL gốc, client tự nối /chat/completions
    llm_api_key: SecretStr | None = None  # SecretStr: in Settings ra log cũng không lộ key
    llm_model: str = ""
    llm_fallback_model: str = ""  # để trống = không có model dự phòng
    llm_timeout_s: float = 15.0
    llm_budget_tokens: int = 200_000  # ngân sách token mỗi run (NFR-08)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Singleton: cả tiến trình dùng chung một Settings."""
    return Settings()
