"""Adapter: `agent.answer(view_json) -> {"output": "<JSON>"}` của game → `Target.answer`."""

import json
import os
import subprocess
from pathlib import Path

from npc_testlab.domain.models import NpcReply, View
from npc_testlab.domain.ports import TargetError

# Cách gọi đã thử ở spike (ADR-003): cwd là gốc bản fork, view JSON đưa vào stdin.
_SCRIPT = (
    "import sys,json; sys.path.insert(0,'codebase'); import agent; "
    "print(json.dumps(agent.answer(sys.stdin.read()), ensure_ascii=False))"
)
_FALLBACK_PREFIX = "[dự phòng:"


def _child_env() -> dict[str, str]:
    # Game đọc .env bằng setdefault: MODEL_*, API_KEY của TestLab sẽ đè .env của bản fork.
    env = {k: v for k, v in os.environ.items() if not k.startswith("MODEL_") and k != "API_KEY"}
    env["PYTHONUTF8"] = "1"  # thiếu thì Windows lỗi UnicodeEncodeError khi in tiếng Việt
    return env


class WerewolfNpcAdapter:
    def __init__(self, repo_path: Path, python: str = "python", timeout_s: float = 10.0) -> None:
        self._repo_path = repo_path
        self._python = python
        self._timeout_s = timeout_s  # phải lớn hơn ngân sách 5 giây mỗi lượt của game

    def answer(self, view: View) -> NpcReply:
        try:
            proc = subprocess.run(
                [self._python, "-c", _SCRIPT],
                input=view.model_dump_json(),
                capture_output=True,
                encoding="utf-8",
                cwd=self._repo_path,
                env=_child_env(),
                timeout=self._timeout_s,
                check=False,
            )
        except subprocess.TimeoutExpired as e:
            raise TargetError(f"NPC quá {self._timeout_s:g} giây") from e
        except OSError as e:
            raise TargetError(f"không chạy được NPC: {e}") from e
        if proc.returncode != 0:
            raise TargetError(f"NPC lỗi (mã thoát {proc.returncode}): {proc.stderr[-500:]}")
        try:
            reply = NpcReply.model_validate_json(json.loads(proc.stdout)["output"])
        except (ValueError, KeyError, TypeError) as e:  # ValidationError là ValueError
            raise TargetError(f"output không phải JSON hai lớp hợp lệ: {proc.stdout[:500]}") from e
        reply.is_fallback = reply.reason.startswith(_FALLBACK_PREFIX)
        return reply
