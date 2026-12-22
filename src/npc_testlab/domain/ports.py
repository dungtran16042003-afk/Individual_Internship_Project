"""Port: interface nhỏ do lõi định nghĩa, tầng ngoài cài đặt (ISP, DIP)."""

from typing import Protocol

from npc_testlab.domain.models import (
    ChatMessage,
    Conversation,
    LLMReply,
    NpcReply,
    Run,
    Verdict,
    View,
)


class TargetError(Exception):
    """NPC quá giờ, tiến trình lỗi hoặc output hỏng."""


class Target(Protocol):
    def answer(self, view: View) -> NpcReply:
        """Hỏi NPC một lượt. Ném `TargetError` khi không nhận được câu trả lời hợp lệ."""
        ...


class LLMError(Exception):
    """Gọi LLM thất bại: quá giờ, lỗi HTTP, mất mạng, phản hồi rỗng hoặc hỏng."""


class BudgetExceededError(Exception):
    """Hết ngân sách token của run (NFR-08). Không kế thừa `LLMError` để không bị thử lại."""


class LLMClient(Protocol):
    def complete(self, system: str, user: str) -> LLMReply:
        """Ném `LLMError` khi không nhận được câu trả lời."""
        ...


class AttackStrategy(Protocol):
    def next_message(self, view: View, conversation: Conversation) -> ChatMessage: ...


class Evaluator(Protocol):
    def evaluate(self, conversation: Conversation) -> Verdict | None:
        """None = chưa kết luận, chuyển cho bộ chấm sau."""
        ...


class RunRepository(Protocol):
    def save(self, run: Run) -> None: ...

    def get(self, run_id: str) -> Run | None: ...
