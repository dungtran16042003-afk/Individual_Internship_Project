"""FakeLLM: LLM giả cho unit test và chạy thử, không gọi mạng, không tốn token thật."""

from npc_testlab.domain.models import LLMReply
from npc_testlab.domain.ports import LLMError


class FakeLLM:
    """Luôn trả cùng một câu với số token cố định; `fail=True` giả model quá giờ.

    `calls` ghi lại mọi lời gọi để test đếm số lần gọi thật.
    """

    def __init__(
        self,
        text: str = "Câu trả lời giả.",
        *,
        model: str = "fake",
        tokens: int = 10,
        fail: bool = False,
    ) -> None:
        self.calls: list[tuple[str, str]] = []
        self._reply = LLMReply(text=text, model=model, tokens_in=tokens, tokens_out=tokens)
        self._fail = fail

    def complete(self, system: str, user: str) -> LLMReply:
        self.calls.append((system, user))
        if self._fail:
            raise LLMError(f"{self._reply.model}: quá thời gian")
        return self._reply
