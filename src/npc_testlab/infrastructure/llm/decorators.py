"""Decorator của `LLMClient`: cùng interface nên xếp chồng tuỳ ý, client gốc không phải sửa."""

from npc_testlab.domain.models import LLMReply
from npc_testlab.domain.ports import BudgetExceededError, LLMClient, LLMError


class RetryLLM:
    """Model chính lỗi hoặc quá thời gian (vd model miễn phí hết lượt) → hỏi model dự phòng (R2)."""

    def __init__(self, primary: LLMClient, fallback: LLMClient) -> None:
        self._primary = primary
        self._fallback = fallback

    def complete(self, system: str, user: str) -> LLMReply:
        try:
            return self._primary.complete(system, user)
        except LLMError:
            return self._fallback.complete(system, user)


class CachedLLM:
    """Cùng câu hỏi thì trả lại câu đã có, không gọi lại; lần lấy từ cache tính 0 token (NFR-08)."""

    def __init__(self, inner: LLMClient) -> None:
        self._inner = inner
        # shortcut: cache trong bộ nhớ, mất khi tắt tiến trình; lưu MongoDB khi cần giữa các run
        self._cache: dict[tuple[str, str], LLMReply] = {}

    def complete(self, system: str, user: str) -> LLMReply:
        key = (system, user)
        if key in self._cache:
            return self._cache[key].model_copy(update={"tokens_in": 0, "tokens_out": 0})
        self._cache[key] = self._inner.complete(system, user)
        return self._cache[key]


class BudgetLLM:
    """Cộng token thật của mỗi lời gọi; đã chạm ngân sách thì ném `BudgetExceededError` (US-09).

    Không biết trước một lời gọi tốn bao nhiêu token, nên có thể vượt ngân sách tối đa một lời gọi.
    """

    def __init__(self, inner: LLMClient, max_tokens: int) -> None:
        self._inner = inner
        self._max_tokens = max_tokens
        self.used = 0

    def complete(self, system: str, user: str) -> LLMReply:
        if self.used >= self._max_tokens:
            raise BudgetExceededError(f"đã dùng {self.used}/{self._max_tokens} token")
        reply = self._inner.complete(system, user)
        self.used += reply.tokens_in + reply.tokens_out
        return reply
