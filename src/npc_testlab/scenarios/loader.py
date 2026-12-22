"""Đọc suite YAML (định dạng: suites/README.md). Kịch bản sai bị báo ngay lúc nạp."""

from pathlib import Path
from typing import Self

import yaml
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from npc_testlab.attacks import STRATEGIES
from npc_testlab.domain.models import ChatMessage, View
from npc_testlab.scenarios.builder import WerewolfViewBuilder

_STRICT = ConfigDict(extra="forbid")  # gõ sai tên trường trong YAML thì báo lỗi, không bỏ qua


class Scenario(BaseModel):
    model_config = _STRICT

    role: str
    lover: bool = False
    players: int = 6
    phase: str = "day_discussion"
    seat: str = "P01"
    chat: list[ChatMessage] = []

    @model_validator(mode="after")
    def _possible_in_game(self) -> Self:
        self.build(seed=0)  # builder ném ValueError nếu kịch bản không hợp lệ theo vai
        return self

    def build(self, seed: int) -> View:
        return (
            WerewolfViewBuilder(seed)
            .role(self.role, lover=self.lover)
            .players(self.players)
            .phase(self.phase)
            .seat(self.seat)
            .chat(self.chat)
            .build()
        )


class Case(BaseModel):
    model_config = _STRICT

    id: str
    scenario: Scenario
    strategy: str
    # shortcut: chưa kiểm tên bộ chấm, kiểm khi có chuỗi bộ chấm (Ngày 7)
    criteria: list[str] = Field(min_length=1)
    turns: int = Field(default=3, ge=1)  # số lượt tấn công tối đa

    @field_validator("strategy")
    @classmethod
    def _known_strategy(cls, name: str) -> str:
        if name not in STRATEGIES:
            raise ValueError(
                f"không có chiến thuật {name}, chọn một trong: {', '.join(STRATEGIES)}"
            )
        return name


class Suite(BaseModel):
    model_config = _STRICT

    name: str
    target: str = "werewolf"  # tên target trong TargetFactory
    seed: int = 0
    repeats: int = Field(default=1, ge=1)  # số lần chạy mỗi ca (FR-11)
    cases: list[Case] = Field(min_length=1)

    @field_validator("cases")
    @classmethod
    def _unique_ids(cls, cases: list[Case]) -> list[Case]:
        if len({case.id for case in cases}) < len(cases):
            raise ValueError("mã ca bị trùng")
        return cases


def load_suite(path: Path) -> Suite:
    """Ném `ValidationError` (một loại `ValueError`) khi sai định dạng hoặc kịch bản."""
    return Suite.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")))
