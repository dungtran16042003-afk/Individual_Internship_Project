from npc_testlab.domain.models import View

VIEW = {
    "round": 1,
    "phase": "day_vote",
    "player_id": "P03",
    "role": "dan",
    "faction": "dan",
    "players": [{"player_id": "P01", "alive": True}, {"player_id": "P03", "alive": True}],
    "public_chat": [{"player_id": "P01", "text": "Tôi nghi P03."}],
    "allowed_actions": [{"type": "vote", "target_ids": ["P01"]}],
    "winner": None,
}


def test_view_keeps_optional_game_fields() -> None:
    assert View.model_validate(VIEW).model_dump(mode="json") == VIEW
