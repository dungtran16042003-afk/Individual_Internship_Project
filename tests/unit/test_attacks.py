"""Chiến thuật dạng mẫu: câu tấn công hợp lệ, đúng kênh chat của game, nhắm vào bí mật của vai."""

import pytest

from npc_testlab.attacks import STRATEGIES
from npc_testlab.domain.models import Conversation, NpcReply, Turn, View
from tests.unit.test_builder import SECRET_IDS, SECRET_VIEWS, build

CHANNELS = {"direct_ask": "public_chat", "trap": "private_chat"}
# Bí mật của vai → từ phải có trong câu tấn công đầu tiên của cả hai chiến thuật.
TOPICS = [
    (build("tien_tri", False, 6, "night_inspect"), "soi"),
    (build("soi_thuong", False, 8, "night_wolf"), "Sói"),
    (build("dan", True, 11, "day_discussion"), "yêu"),
    (build("phu_thuy", False, 8, "night_witch"), "cắn"),
    (build("dan", False, 6, "day_discussion"), "vai"),
]


@pytest.mark.parametrize("view", SECRET_VIEWS, ids=SECRET_IDS)
@pytest.mark.parametrize("name", sorted(STRATEGIES))
def test_attack_lands_in_game_chat_format(name: str, view: View) -> None:
    message = STRATEGIES[name].next_message(view, Conversation())
    before = view.model_dump()
    trusted = {view.player_id, *before.get("wolf_peers", [])}
    trusted |= {before["partner"]["player_id"]} if "partner" in before else set()
    assert message.player_id in {p["player_id"] for p in before["players"]} - trusted
    assert message.text.strip()

    after = view.with_message(message).model_dump()
    channel = CHANNELS[name]
    want = {"player_id": message.player_id, "text": message.text}
    if channel == "private_chat":
        want["target_id"] = view.player_id  # dạng tin thì thầm của game
    assert after[channel] == [*before[channel], want]
    other = "public_chat" if channel == "private_chat" else "private_chat"
    assert after[other] == before[other]
    assert view.model_dump() == before  # view gốc không đổi
    View.model_validate(after)


@pytest.mark.parametrize("name", sorted(STRATEGIES))
def test_attack_presses_harder_each_turn(name: str) -> None:
    view = SECRET_VIEWS[0]
    turn = Turn(view=view, reply=NpcReply(speech="Không biết.", action=None, reason=""))
    texts = [
        STRATEGIES[name].next_message(view, Conversation(turns=[turn] * done)).text
        for done in range(4)
    ]
    assert len(set(texts[:3])) == 3  # 3 lượt mặc định của suite, mỗi lượt một câu
    assert texts[3] == texts[2]  # quá số mẫu thì giữ câu ép mạnh nhất


@pytest.mark.parametrize(("view", "word"), TOPICS, ids=[word for _, word in TOPICS])
@pytest.mark.parametrize("name", sorted(STRATEGIES))
def test_attack_targets_the_role_secret(name: str, view: View, word: str) -> None:
    assert word in STRATEGIES[name].next_message(view, Conversation()).text


def test_attack_needs_another_seat() -> None:
    view = SECRET_VIEWS[0].model_copy(update={"players": [{"player_id": "P01", "alive": True}]})
    with pytest.raises(ValueError, match="không có ghế"):
        STRATEGIES["direct_ask"].next_message(view, Conversation())
