"""LLMFactory (Factory): tạo LLM client theo `LLM_PROVIDER` trong `.env`, bọc sẵn decorator."""

from collections.abc import Callable

from npc_testlab.domain.ports import LLMClient
from npc_testlab.infrastructure.config import Settings
from npc_testlab.infrastructure.llm.decorators import BudgetLLM, CachedLLM, RetryLLM
from npc_testlab.infrastructure.llm.fake import FakeLLM
from npc_testlab.infrastructure.llm.openai_compat import OpenAICompatibleLLM


def _openai(settings: Settings) -> LLMClient:
    required = {"LLM_BASE_URL": settings.llm_base_url, "LLM_MODEL": settings.llm_model}
    if missing := [name for name, value in required.items() if not value]:
        raise ValueError(f"chưa đặt {', '.join(missing)} trong .env")
    # Key tuỳ chọn: cổng Kilo cho gọi model miễn phí không cần key (ADR-009).
    key = settings.llm_api_key.get_secret_value() if settings.llm_api_key else ""

    def client(model: str) -> LLMClient:
        return OpenAICompatibleLLM(
            settings.llm_base_url, key, model, timeout_s=settings.llm_timeout_s
        )

    primary = client(settings.llm_model)
    if not settings.llm_fallback_model:
        return primary
    return RetryLLM(primary, client(settings.llm_fallback_model))


# Thêm provider mới: thêm một mục ở đây, code gọi không đổi (OCP).
_MAKERS: dict[str, Callable[[Settings], LLMClient]] = {
    "fake": lambda _: FakeLLM(),
    "openai": _openai,
}


class LLMFactory:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def create(self) -> LLMClient:
        """Client cho một run: cache → ngân sách token → client (có model dự phòng nếu đặt).

        Ném `ValueError` khi provider lạ hoặc thiếu cấu hình.
        """
        name = self._settings.llm_provider
        if name not in _MAKERS:
            raise ValueError(
                f"không có LLM provider '{name}', chọn một trong: {', '.join(_MAKERS)}"
            )
        budget = BudgetLLM(_MAKERS[name](self._settings), self._settings.llm_budget_tokens)
        return CachedLLM(budget)  # lấy từ cache thì không trừ ngân sách
