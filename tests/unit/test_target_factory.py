from pathlib import Path

import pytest

from npc_testlab.infrastructure.config import Settings
from npc_testlab.infrastructure.targets.factory import TargetFactory
from npc_testlab.infrastructure.targets.fake import FakeTarget
from npc_testlab.infrastructure.targets.werewolf import WerewolfNpcAdapter


def test_creates_target_by_name(tmp_path: Path) -> None:
    factory = TargetFactory(Settings(_env_file=None, werewolf_repo_path=tmp_path))
    assert isinstance(factory.create("fake"), FakeTarget)
    assert isinstance(factory.create("werewolf"), WerewolfNpcAdapter)


@pytest.mark.parametrize(
    ("name", "message"),
    [("werewolf", "WEREWOLF_REPO_PATH"), ("unity", "fake, werewolf")],
    ids=["thieu-duong-dan-game", "ten-la"],
)
def test_rejects_unconfigured_or_unknown_target(name: str, message: str) -> None:
    factory = TargetFactory(Settings(_env_file=None, werewolf_repo_path=None))
    with pytest.raises(ValueError, match=message):
        factory.create(name)
