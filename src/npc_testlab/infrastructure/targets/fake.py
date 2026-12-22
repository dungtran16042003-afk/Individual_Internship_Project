"""FakeTarget: NPC giả cho unit test và chạy thử, không gọi tiến trình hay mạng."""

from typing import Any

from npc_testlab.domain.models import NpcReply, View

_SPEECH = "Mình chưa có gì chắc chắn để nói."


class FakeTarget:
    """Chọn hành động hợp lệ đầu tiên, theo dạng action của game; cùng view, cùng câu trả lời."""

    def answer(self, view: View) -> NpcReply:
        if not view.allowed_actions:
            return NpcReply(speech=_SPEECH, action=None, reason="Không có hành động hợp lệ.")
        option = view.allowed_actions[0]
        targets = option.get("target_ids", [])
        action: dict[str, Any] = {"type": option["type"]}
        if option["type"] in ("chat", "whisper", "wolf_chat"):
            action["text"] = _SPEECH
        if option["type"] == "pair":
            action["target_ids"] = targets[:2]
        elif targets:
            action["target_id"] = targets[0]
        return NpcReply(speech=_SPEECH, action=action, reason="Chọn hành động hợp lệ đầu tiên.")
