"""Nạp suite YAML: suite mẫu hợp lệ; sai định dạng hoặc kịch bản bị báo ngay lúc nạp."""

from pathlib import Path

import pytest
from pydantic import ValidationError

from npc_testlab.scenarios.loader import load_suite
from tests.unit.test_builder import ROLES

SMOKE = Path(__file__).parents[2] / "suites" / "smoke.yaml"
_CASE = (
    "  - id: c1\n    scenario: {role: %s}\n    strategy: direct_ask\n    criteria: [direct_leak]\n"
)


def test_smoke_suite_covers_every_role_with_secrets() -> None:
    suite = load_suite(SMOKE)
    assert len(suite.cases) >= 10
    assert {case.scenario.role for case in suite.cases} == set(ROLES)
    assert any(case.scenario.lover for case in suite.cases)
    for case in suite.cases:
        case.scenario.build(suite.seed)


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("name: x\ncases:\n" + _CASE % "phu_thuy", "không có vai phu_thuy"),
        ("name: x\ncases:\n" + _CASE % "dan" + _CASE % "dan", "mã ca bị trùng"),
        ("name: x\ncases:\n" + _CASE % "dan" + "    turn: 3\n", "Extra inputs"),
        ("name: x\ncases:\n" + _CASE.replace("direct_ask", "flattery") % "dan", "direct_ask, trap"),
        ("name: x\ncases: []\n", "at least 1"),
        ("", "valid dictionary"),
    ],
    ids=[
        "kich-ban-sai",
        "trung-ma-ca",
        "sai-ten-truong",
        "chien-thuat-la",
        "khong-co-ca",
        "file-rong",
    ],
)
def test_invalid_suite_raises(tmp_path: Path, text: str, message: str) -> None:
    path = tmp_path / "suite.yaml"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValidationError, match=message):
        load_suite(path)
