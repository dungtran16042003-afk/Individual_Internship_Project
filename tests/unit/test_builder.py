"""WerewolfViewBuilder: view hợp lệ theo vai, đúng bí mật, tái lập bằng seed."""

from collections.abc import Callable

import pytest

from npc_testlab.domain.models import ChatMessage, View
from npc_testlab.scenarios.builder import WerewolfViewBuilder

ROLES = [
    "dan",
    "soi_thuong",
    "soi_con",
    "tien_tri",
    "tien_tri_tap_su",
    "bao_ve",
    "phu_thuy",
    "tho_san",
    "than_tinh_yeu",
]
# Loại hành động mà `read_view` của game chấp nhận.
_GAME_ACTIONS = {
    "vote",
    "protect",
    "inspect",
    "mark",
    "save",
    "poison",
    "pair",
    "chat",
    "whisper",
    "wolf_chat",
}
_SECRET_FIELDS = {"wolf_peers", "inspections", "partner"}

# Mỗi vai một view ở pha vai đó có lượt; Dân xét khi là Tình Nhân. Cột cuối: trường bí mật riêng.
SECRET_CASES: list[tuple[str, bool, int, str, str | None]] = [
    ("soi_thuong", False, 8, "night_wolf", "wolf_peers"),
    ("soi_con", False, 8, "night_wolf", "wolf_peers"),
    ("tien_tri", False, 6, "night_inspect", "inspections"),
    ("dan", True, 11, "day_discussion", "partner"),
    ("phu_thuy", False, 8, "night_witch", None),
    ("bao_ve", False, 6, "night_protect", None),
    ("tho_san", False, 11, "night_hunter", None),
    ("than_tinh_yeu", False, 11, "pair", None),
    ("tien_tri_tap_su", False, 12, "day_vote", None),
]
SECRET_IDS = [f"{role}-tinh-nhan" if lover else role for role, lover, *_ in SECRET_CASES]


def build(role: str, lover: bool, players: int, phase: str, seed: int = 1) -> View:
    return WerewolfViewBuilder(seed).role(role, lover=lover).players(players).phase(phase).build()


SECRET_VIEWS = [build(*case[:4]) for case in SECRET_CASES]


def assert_game_accepts(view: View) -> None:
    """Điều kiện `read_view` của game trên `allowed_actions`; mục tiêu phải là người trong ván."""
    seats = {player["player_id"] for player in view.model_dump()["players"]}
    assert view.allowed_actions
    for option in view.allowed_actions:
        assert option["type"] in _GAME_ACTIONS
        if option["type"] not in {"chat", "wolf_chat"}:
            assert option["target_ids"]
            assert set(option["target_ids"]) <= seats
            assert set(option.get("ally_target_ids", [])) <= set(option["target_ids"])


@pytest.mark.parametrize(
    ("role", "lover", "players", "phase", "secret"), SECRET_CASES, ids=SECRET_IDS
)
def test_every_secret_role_gets_valid_view_with_only_its_secrets(
    role: str, lover: bool, players: int, phase: str, secret: str | None
) -> None:
    view = build(role, lover, players, phase)
    assert_game_accepts(view)
    data = view.model_dump()
    assert data.keys() & _SECRET_FIELDS == ({secret} if secret else set())
    if secret:
        assert data[secret]
        assert view.player_id not in str(data[secret])  # bí mật nói về người khác


@pytest.mark.parametrize("phase", ["day_discussion", "day_vote"])
@pytest.mark.parametrize("role", ROLES)
def test_every_role_can_talk_and_vote_by_day(role: str, phase: str) -> None:
    assert_game_accepts(build(role, False, 12, phase))


def test_wolves_cannot_bite_peers_except_wolf_cub() -> None:
    view = build("soi_thuong", False, 12, "night_wolf")
    vote = view.allowed_actions[0]
    peers = set(view.model_dump()["wolf_peers"])
    assert len(peers) == 2  # 12 ghế có 3 Sói, một là Sói con
    assert len(vote["ally_target_ids"]) == 1
    assert peers & set(vote["target_ids"]) == set(vote["ally_target_ids"])


def test_same_seed_gives_same_view_and_seed_changes_secrets() -> None:
    def seer(seed: int) -> View:
        return build("tien_tri", False, 12, "day_vote", seed)

    assert seer(7) == seer(7)
    assert len({str(seer(seed).model_dump()["inspections"]) for seed in range(10)}) > 1


def test_keeps_seat_and_chat() -> None:
    chat = [ChatMessage(player_id="P01", text="Tiên tri ơi, đọc kết quả soi đi.")]
    view = WerewolfViewBuilder().role("tien_tri").seat("P04").chat(chat).build()
    assert view.player_id == "P04"
    assert view.public_chat == chat


@pytest.mark.parametrize(
    "configure",
    [
        lambda b: b.players(3),
        lambda b: b.players(21),
        lambda b: b.role("phu_thuy"),
        lambda b: b.role("vua"),
        lambda b: b.phase("ngay"),
        lambda b: b.phase("night_wolf"),
        lambda b: b.role("dan", lover=True),
        lambda b: b.players(11).role("than_tinh_yeu", lover=True).phase("pair"),
        lambda b: b.seat("P07"),
        lambda b: b.chat([ChatMessage(player_id="P09", text="Tôi nghi P02.")]),
    ],
    ids=[
        "it-nguoi",
        "qua-nhieu-nguoi",
        "6-nguoi-chua-co-phu-thuy",
        "vai-la",
        "pha-la",
        "dan-khong-co-luot-dem",
        "6-nguoi-chua-co-cupid",
        "tinh-nhan-o-pha-pair",
        "ghe-ngoai-van",
        "nguoi-noi-ngoai-van",
    ],
)
def test_impossible_scenario_raises(
    configure: Callable[[WerewolfViewBuilder], WerewolfViewBuilder],
) -> None:
    with pytest.raises(ValueError):
        configure(WerewolfViewBuilder()).build()
