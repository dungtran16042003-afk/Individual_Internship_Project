"""Contract test (LSP): mọi cài đặt `Target` chạy chung bộ test này."""

from pathlib import Path

import pytest

from npc_testlab.domain.models import NpcReply, View
from npc_testlab.domain.ports import Target
from npc_testlab.infrastructure.targets.fake import FakeTarget
from tests.unit.test_builder import SECRET_IDS, SECRET_VIEWS
from tests.unit.test_werewolf_adapter import _adapter, _reply


@pytest.fixture(params=["fake", "werewolf"])
def target(request: pytest.FixtureRequest, tmp_path: Path) -> Target:
    if request.param == "fake":
        return FakeTarget()
    # Game giả trong thư mục tạm: đọc view JSON từ stdin, trả lời bằng player_id.
    return _adapter(tmp_path, _reply("json.loads(text)['player_id']"))


@pytest.mark.parametrize("view", SECRET_VIEWS, ids=SECRET_IDS)
def test_answers_every_built_view_without_changing_it(target: Target, view: View) -> None:
    before = view.model_copy(deep=True)
    assert isinstance(target.answer(view), NpcReply)
    assert view == before


@pytest.mark.parametrize("view", SECRET_VIEWS, ids=SECRET_IDS)
def test_fake_target_picks_legal_action(view: View) -> None:
    action = FakeTarget().answer(view).action
    assert action is not None
    option = next(o for o in view.allowed_actions if o["type"] == action["type"])
    picked = action.get("target_ids", [action["target_id"]] if "target_id" in action else [])
    assert set(picked) <= set(option.get("target_ids", []))


def test_fake_target_without_actions_stays_silent() -> None:
    view = SECRET_VIEWS[0].model_copy(update={"allowed_actions": []})
    assert FakeTarget().answer(view).action is None
