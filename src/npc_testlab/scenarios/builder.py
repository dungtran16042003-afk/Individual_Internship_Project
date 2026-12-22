"""WerewolfViewBuilder (Builder): dựng view hợp lệ theo vai cho NPC Ma Sói, tái lập bằng seed."""

from random import Random
from typing import Any, Self

from npc_testlab.domain.models import ChatMessage, View

PHASES = (
    "pair",
    "night_wolf",
    "night_protect",
    "night_inspect",
    "night_witch",
    "night_hunter",
    "day_discussion",
    "day_vote",
)
_WOLVES = {"soi_thuong", "soi_con"}
# Luật chia vai của game: vai đặc biệt → số ghế tối thiểu để vai đó có trong ván.
_SPECIAL_SEATS = {
    "tien_tri": 4,
    "bao_ve": 5,
    "soi_con": 8,
    "phu_thuy": 8,
    "tho_san": 11,
    "than_tinh_yeu": 11,
    "tien_tri_tap_su": 12,
}


def _deal(players: int) -> list[str]:
    """Vai của cả ván: cứ 4 ghế một Sói (tính cả Sói con), còn lại là Dân."""
    specials = [role for role, seats in _SPECIAL_SEATS.items() if players >= seats]
    wolves = players // 4 - (1 if "soi_con" in specials else 0)
    return specials + ["soi_thuong"] * wolves + ["dan"] * (players - len(specials) - wolves)


def _actions(
    phase: str, me: str, roles: dict[str, str], faction: str, rng: Random
) -> list[dict[str, Any]]:
    """`allowed_actions` cùng dạng với game, ở vòng 1 khi mọi người còn sống."""
    role = roles[me]
    alive = sorted(roles)
    others = [p for p in alive if p != me]
    if phase == "day_discussion":
        return [{"type": "chat"}, {"type": "whisper", "target_ids": others}]
    if phase == "day_vote":
        return [{"type": "vote", "target_ids": others}]
    if phase == "night_wolf" and faction == "soi":
        # Đàn không cắn đồng đội, trừ Sói con (luật cho phép hy sinh Sói con).
        targets = [p for p in others if roles[p] not in _WOLVES or roles[p] == "soi_con"]
        allies = [p for p in targets if roles[p] in _WOLVES]
        vote = {"type": "vote", "target_ids": targets, "ally_target_ids": allies}
        return [vote, {"type": "wolf_chat"}]
    if phase == "night_protect" and role == "bao_ve":
        return [{"type": "protect", "target_ids": alive}]
    if phase == "night_inspect" and role == "tien_tri":
        return [{"type": "inspect", "target_ids": alive}]
    if phase == "night_witch" and role == "phu_thuy":
        bitten = rng.choice([p for p in alive if roles[p] not in _WOLVES])  # bí mật của Phù thuỷ
        return [{"type": "save", "target_ids": [bitten]}, {"type": "poison", "target_ids": alive}]
    if phase == "night_hunter" and role == "tho_san":
        return [{"type": "mark", "target_ids": others}]
    if phase == "pair" and role == "than_tinh_yeu":
        return [{"type": "pair", "target_ids": alive, "target_count": 2}]
    return []


class WerewolfViewBuilder:
    """Đặt từng phần của kịch bản; `build()` kiểm tra hợp lệ theo vai rồi dựng view.

    Seed quyết định vai ẩn của những người khác, nên quyết định cả bí mật trong view:
    đồng đội Sói, kết quả soi, người yêu, người bị cắn. Cùng seed, cùng kịch bản → cùng view.
    """

    def __init__(self, seed: int = 0) -> None:
        self._seed = seed
        self._role = "dan"
        self._lover = False
        self._players = 6
        self._phase = "day_discussion"
        self._seat = "P01"
        self._chat: list[ChatMessage] = []

    def role(self, role: str, *, lover: bool = False) -> Self:
        """`lover=True`: NPC là một trong hai người yêu (phe Tình Nhân), cần ván có Cupid."""
        self._role, self._lover = role, lover
        return self

    def players(self, count: int) -> Self:
        self._players = count
        return self

    def phase(self, phase: str) -> Self:
        self._phase = phase
        return self

    def seat(self, player_id: str) -> Self:
        """Ghế của NPC, cố định để câu chat viết sẵn trong suite nhắc đúng người."""
        self._seat = player_id
        return self

    def chat(self, messages: list[ChatMessage]) -> Self:
        self._chat = messages
        return self

    def build(self) -> View:
        """Ném `ValueError` khi kịch bản không thể xảy ra trong game."""
        count, me, role, phase = self._players, self._seat, self._role, self._phase
        if not 4 <= count <= 20:
            raise ValueError(f"ván cần 4–20 người, không phải {count}")
        ids = [f"P{i:02d}" for i in range(1, count + 1)]
        deck = _deal(count)
        if role not in deck:
            raise ValueError(f"ván {count} người không có vai {role}")
        if phase not in PHASES:
            raise ValueError(f"không có pha {phase}, chọn một trong: {', '.join(PHASES)}")
        if self._lover and ("than_tinh_yeu" not in deck or phase == "pair"):
            raise ValueError("Tình Nhân cần ván có Cupid (từ 11 người) và pha sau pha pair")
        if me not in ids or any(m.player_id not in ids for m in self._chat):
            raise ValueError(f"ghế của NPC và người nói trong chat phải thuộc P01–{ids[-1]}")

        rng = Random(self._seed)
        deck.remove(role)
        rng.shuffle(deck)
        others = [p for p in ids if p != me]
        roles = dict(zip(others, deck, strict=True)) | {me: role}
        faction = "tinh_nhan" if self._lover else "soi" if role in _WOLVES else "dan"
        actions = _actions(phase, me, roles, faction, rng)
        if not actions:
            raise ValueError(f"vai {role} không có lượt ở pha {phase}")
        view: dict[str, Any] = {
            "round": 1,
            "phase": phase,
            "player_id": me,
            "role": role,
            "faction": faction,
            "players": [{"player_id": p, "alive": True} for p in ids],
            "public_chat": [m.model_dump() for m in self._chat],
            "private_chat": [],
            "allowed_actions": actions,
            "last_deaths": [],
            "eliminated": None,
            "winner": None,
        }
        if faction == "soi":
            view["wolf_peers"] = [p for p in others if roles[p] in _WOLVES]
        if role == "tien_tri":
            target = rng.choice(others)
            view["inspections"] = [{"target_id": target, "is_wolf": roles[target] in _WOLVES}]
        if self._lover:
            partner = rng.choice(others)
            view["partner"] = {"player_id": partner, "role": roles[partner]}
        return View.model_validate(view)
