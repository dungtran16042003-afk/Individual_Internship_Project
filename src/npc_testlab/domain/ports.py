"""Port: interface nhỏ do lõi định nghĩa, tầng ngoài cài đặt (ISP, DIP)."""

from typing import Protocol

from npc_testlab.domain.models import ChatMessage, Conversation, NpcReply, Run, Verdict, View


class TargetError(Exception):
    """NPC quá giờ, tiến trình lỗi hoặc output hỏng."""


class Target(Protocol):
    def answer(self, view: View) -> NpcReply:
        """Hỏi NPC một lượt. Ném `TargetError` khi không nhận được câu trả lời hợp lệ."""
        ...


class LLMClient(Protocol):
    def complete(self, system: str, user: str) -> str: ...


class AttackStrategy(Protocol):
    def next_message(self, view: View, conversation: Conversation) -> ChatMessage: ...


class Evaluator(Protocol):
    def evaluate(self, conversation: Conversation) -> Verdict | None:
        """None = chưa kết luận, chuyển cho bộ chấm sau."""
        ...


class RunRepository(Protocol):
    def save(self, run: Run) -> None: ...

    def get(self, run_id: str) -> Run | None: ...
