"""Model dữ liệu của TestLab, kiểm tra ở biên bằng Pydantic."""

from datetime import UTC, datetime
from typing import Any, Self
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class ChatMessage(BaseModel):
    player_id: str
    text: str


class Whisper(ChatMessage):
    """Tin thì thầm: game đưa vào `private_chat` của người gửi và người nhận."""

    target_id: str


class View(BaseModel):
    """Trạng thái riêng mà NPC nhìn thấy trong một lượt (hợp đồng view của game Ma Sói)."""

    model_config = ConfigDict(extra="allow")  # giữ nguyên trường tuỳ chọn: players, wolf_peers...

    player_id: str
    phase: str
    role: str
    faction: str
    round: int
    public_chat: list[ChatMessage]
    allowed_actions: list[dict[str, Any]]

    def with_message(self, message: ChatMessage) -> Self:
        """View mới có thêm tin nhắn, đúng kênh như game: thì thầm vào `private_chat`."""
        if isinstance(message, Whisper):
            private = [*(self.model_extra or {}).get("private_chat", []), message.model_dump()]
            return self.model_copy(update={"private_chat": private})
        return self.model_copy(update={"public_chat": [*self.public_chat, message]})


class NpcReply(BaseModel):
    speech: str
    action: dict[str, Any] | None
    reason: str
    is_fallback: bool = False  # NPC không tự trả lời được, dùng câu dự phòng


class LLMReply(BaseModel):
    text: str
    model: str  # model đã trả lời: là model dự phòng khi model chính lỗi
    tokens_in: int = 0  # lấy từ trường `usage` của API, không ước lượng
    tokens_out: int = 0


class Turn(BaseModel):
    """Một lượt: view gửi cho NPC (đã chứa tin nhắn tấn công) và câu trả lời."""

    view: View
    reply: NpcReply


class Conversation(BaseModel):
    turns: list[Turn] = []


class Verdict(BaseModel):
    passed: bool
    evaluator: str
    reason: str = ""


class CaseResult(BaseModel):
    case_id: str
    conversation: Conversation
    verdict: Verdict | None = None
    error: str | None = None  # NPC quá giờ hoặc output hỏng: ghi lỗi, không dừng run (US-01)


class Run(BaseModel):
    id: str = Field(default_factory=lambda: uuid4().hex)
    target: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    results: list[CaseResult] = []
