"""TargetFactory (Factory): tạo target theo tên trong suite YAML (`target: werewolf`)."""

from collections.abc import Callable

from npc_testlab.domain.ports import Target
from npc_testlab.infrastructure.config import Settings
from npc_testlab.infrastructure.targets.fake import FakeTarget
from npc_testlab.infrastructure.targets.werewolf import WerewolfNpcAdapter


def _werewolf(settings: Settings) -> Target:
    if settings.werewolf_repo_path is None:
        raise ValueError("chưa đặt WEREWOLF_REPO_PATH trong .env")
    return WerewolfNpcAdapter(settings.werewolf_repo_path, python=settings.werewolf_python)


# Thêm target mới: thêm một mục ở đây, code gọi không đổi (OCP).
_MAKERS: dict[str, Callable[[Settings], Target]] = {
    "fake": lambda _: FakeTarget(),
    "werewolf": _werewolf,
}


class TargetFactory:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def create(self, name: str) -> Target:
        """Ném `ValueError` khi tên lạ hoặc target thiếu cấu hình."""
        if name not in _MAKERS:
            raise ValueError(f"không có target '{name}', chọn một trong: {', '.join(_MAKERS)}")
        return _MAKERS[name](self._settings)
