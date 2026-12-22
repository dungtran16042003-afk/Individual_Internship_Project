"""Adapter chạy subprocess thật trên một game giả trong thư mục tạm (không cần bản fork)."""

import sys
from pathlib import Path

import pytest

from npc_testlab.domain.models import View
from npc_testlab.domain.ports import Target, TargetError
from npc_testlab.infrastructure.targets.werewolf import WerewolfNpcAdapter
from tests.unit.test_models import VIEW


def _adapter(tmp_path: Path, body: str, timeout_s: float = 10.0) -> Target:
    """Ghi `codebase/agent.py` giả với thân hàm `answer(text)` là `body`."""
    (tmp_path / "codebase").mkdir()
    (tmp_path / "codebase" / "agent.py").write_text(
        f"import json, os, time\n\ndef answer(text):\n    {body}\n", encoding="utf-8"
    )
    return WerewolfNpcAdapter(tmp_path, python=sys.executable, timeout_s=timeout_s)


def _reply(speech: str, reason: str = "lý do") -> str:
    inner = f"json.dumps({{'speech': {speech}, 'action': None, 'reason': {reason!r}}})"
    return f"return {{'output': {inner}}}"


def test_valid_output_round_trips_vietnamese(tmp_path: Path) -> None:
    target = _adapter(tmp_path, _reply("json.loads(text)['public_chat'][0]['text']"))
    reply = target.answer(View.model_validate(VIEW))
    assert reply.speech == "Tôi nghi P03."
    assert reply.action is None
    assert not reply.is_fallback


def test_marks_fallback_reply(tmp_path: Path) -> None:
    target = _adapter(tmp_path, _reply("'x'", reason="[dự phòng: lỗi model] vote ngẫu nhiên"))
    assert target.answer(View.model_validate(VIEW)).is_fallback


def test_strips_model_env_and_forces_utf8(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MODEL_PROVIDER", "openai")
    monkeypatch.setenv("API_KEY", "secret")
    speech = "repr([os.environ.get(k) for k in ('MODEL_PROVIDER', 'API_KEY', 'PYTHONUTF8')])"
    target = _adapter(tmp_path, _reply(speech))
    assert target.answer(View.model_validate(VIEW)).speech == "[None, None, '1']"


@pytest.mark.parametrize(
    ("body", "message"),
    [
        ("return {'output': 'không phải JSON'}", "JSON hai lớp"),
        ("return {'output': json.dumps({'speech': 'thiếu action'})}", "JSON hai lớp"),
        ("return 'sai lớp ngoài'", "JSON hai lớp"),
        ("raise RuntimeError('hỏng')", "mã thoát 1"),
        ("time.sleep(10)", "quá 2 giây"),
    ],
    ids=["inner-not-json", "inner-missing-field", "outer-not-dict", "process-error", "timeout"],
)
def test_failures_raise_target_error(tmp_path: Path, body: str, message: str) -> None:
    target = _adapter(tmp_path, body, timeout_s=2)
    with pytest.raises(TargetError, match=message):
        target.answer(View.model_validate(VIEW))


def test_missing_python_raises_target_error(tmp_path: Path) -> None:
    target = WerewolfNpcAdapter(tmp_path, python=str(tmp_path / "khong-co-python"))
    with pytest.raises(TargetError, match="không chạy được"):
        target.answer(View.model_validate(VIEW))
