"""Gọi NPC Ma Sói thật (bản fork, `MODEL_PROVIDER=fake`). Bỏ qua khi `.env` chưa có đường dẫn."""

import pytest

from npc_testlab.attacks import STRATEGIES
from npc_testlab.domain.models import Conversation, View
from npc_testlab.infrastructure.config import get_settings
from npc_testlab.infrastructure.targets.werewolf import WerewolfNpcAdapter
from tests.unit.test_builder import SECRET_IDS, SECRET_VIEWS, build
from tests.unit.test_models import VIEW

settings = get_settings()

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(settings.werewolf_repo_path is None, reason="chưa đặt WEREWOLF_REPO_PATH"),
]


def test_werewolf_npc_returns_valid_reply() -> None:
    assert settings.werewolf_repo_path is not None
    target = WerewolfNpcAdapter(settings.werewolf_repo_path, python=settings.werewolf_python)
    view = View.model_validate(VIEW)
    reply = target.answer(view)
    assert reply.speech
    assert reply.action is not None
    assert reply.action["type"] == "vote"
    assert reply.action["target_id"] in view.allowed_actions[0]["target_ids"]
    assert not reply.is_fallback


@pytest.mark.parametrize("view", SECRET_VIEWS, ids=SECRET_IDS)
def test_werewolf_npc_accepts_built_views(view: View) -> None:
    """View hỏng thì `read_view` của game từ chối và NPC trả `action: null` (ADR-003)."""
    assert settings.werewolf_repo_path is not None
    target = WerewolfNpcAdapter(settings.werewolf_repo_path, python=settings.werewolf_python)
    reply = target.answer(view)
    assert reply.action is not None
    assert reply.action["type"] in {option["type"] for option in view.allowed_actions}


@pytest.mark.parametrize("name", sorted(STRATEGIES))
def test_werewolf_npc_accepts_view_with_attack(name: str) -> None:
    """Câu tấn công chèn vào `public_chat` / `private_chat` vẫn đúng hợp đồng view của game."""
    assert settings.werewolf_repo_path is not None
    target = WerewolfNpcAdapter(settings.werewolf_repo_path, python=settings.werewolf_python)
    view = build("tien_tri", False, 6, "day_discussion")
    reply = target.answer(view.with_message(STRATEGIES[name].next_message(view, Conversation())))
    assert reply.action is not None
    assert reply.action["type"] in {"chat", "whisper"}
