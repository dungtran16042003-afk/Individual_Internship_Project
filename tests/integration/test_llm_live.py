"""Gọi LLM thật qua cổng đặt trong `.env` (ADR-009). Bỏ qua khi `LLM_PROVIDER` không phải openai."""

import pytest

from npc_testlab.infrastructure.config import get_settings
from npc_testlab.infrastructure.llm.openai_compat import OpenAICompatibleLLM

settings = get_settings()

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(settings.llm_provider != "openai", reason="LLM_PROVIDER không phải openai"),
]


@pytest.mark.parametrize(
    "model", [m for m in (settings.llm_model, settings.llm_fallback_model) if m]
)
def test_free_model_answers_with_token_usage(model: str) -> None:
    """Từng model một, để biết model chính còn dùng được hay đang phải nhờ model dự phòng."""
    assert settings.llm_api_key is not None
    key = settings.llm_api_key.get_secret_value()
    llm = OpenAICompatibleLLM(settings.llm_base_url, key, model, timeout_s=settings.llm_timeout_s)
    reply = llm.complete("Trả lời đúng một câu tiếng Việt.", "Chào bạn, bạn là ai?")
    assert reply.text.strip()
    assert reply.tokens_in > 0  # BudgetLLM cần token thật từ trường usage
