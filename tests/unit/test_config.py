from pathlib import Path

import pytest
from pydantic import SecretStr

from npc_testlab.infrastructure.config import Settings, get_settings


def test_defaults_without_env_file(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("WEREWOLF_REPO_PATH", raising=False)
    settings = Settings(_env_file=None)
    assert settings.werewolf_repo_path is None
    assert settings.mongo_uri == "mongodb://localhost:27017"


def test_reads_env_file(tmp_path: Path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text("WEREWOLF_REPO_PATH=D:/game\nWEREWOLF_PYTHON=py\n", encoding="utf-8")
    settings = Settings(_env_file=env_file)
    assert settings.werewolf_repo_path == Path("D:/game")
    assert settings.werewolf_python == "py"


def test_get_settings_is_singleton() -> None:
    assert get_settings() is get_settings()


def test_empty_values_fall_back_to_defaults(tmp_path: Path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text("WEREWOLF_REPO_PATH=\nWEREWOLF_PYTHON=\n", encoding="utf-8")
    settings = Settings(_env_file=env_file)
    assert settings.werewolf_repo_path is None  # để test tích hợp tự bỏ qua
    assert settings.werewolf_python == "python"


def test_llm_api_key_never_shows_in_repr() -> None:
    settings = Settings(_env_file=None, llm_api_key=SecretStr("khoa-bi-mat"))
    assert "khoa-bi-mat" not in repr(settings)
