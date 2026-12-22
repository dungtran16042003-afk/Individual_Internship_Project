"""LLM client: decorator xếp chồng được, LLMFactory, client dạng OpenAI. Không gọi mạng."""

import io
import json
import urllib.error
import urllib.request
from email.message import Message
from typing import Any

import pytest
from pydantic import SecretStr

from npc_testlab.domain.ports import BudgetExceededError, LLMError
from npc_testlab.infrastructure.config import Settings
from npc_testlab.infrastructure.llm.decorators import BudgetLLM, CachedLLM, RetryLLM
from npc_testlab.infrastructure.llm.factory import LLMFactory
from npc_testlab.infrastructure.llm.fake import FakeLLM
from npc_testlab.infrastructure.llm.openai_compat import OpenAICompatibleLLM

GATEWAY: dict[str, Any] = {
    "llm_provider": "openai",
    "llm_base_url": "https://gw.test/api/",
    "llm_model": "chinh",
    "llm_fallback_model": "du-phong",
    "llm_api_key": SecretStr("k"),
}


def _response(content: str | None, **usage: int) -> io.BytesIO:
    """Phản hồi của API Chat Completions, đọc được như kết quả `urlopen`."""
    payload = {"choices": [{"message": {"content": content}}], "usage": usage}
    return io.BytesIO(json.dumps(payload).encode("utf-8"))


def test_retry_switches_to_fallback_when_primary_fails() -> None:
    fallback = FakeLLM(model="du-phong")
    assert RetryLLM(FakeLLM(fail=True), fallback).complete("s", "u").model == "du-phong"
    assert fallback.calls == [("s", "u")]


def test_retry_keeps_primary_when_it_answers() -> None:
    fallback = FakeLLM(model="du-phong")
    assert RetryLLM(FakeLLM(), fallback).complete("s", "u").model == "fake"
    assert fallback.calls == []


def test_retry_does_not_retry_when_budget_is_spent() -> None:
    fallback = FakeLLM(model="du-phong")
    with pytest.raises(BudgetExceededError):
        RetryLLM(BudgetLLM(FakeLLM(), max_tokens=0), fallback).complete("s", "u")
    assert fallback.calls == []


def test_cache_calls_inner_once_per_question() -> None:
    inner = FakeLLM()
    llm = CachedLLM(inner)
    first = llm.complete("s", "u")
    again = llm.complete("s", "u")
    llm.complete("s", "câu khác")
    assert len(inner.calls) == 2
    assert again.text == first.text
    assert (again.tokens_in, again.tokens_out) == (0, 0)  # lấy từ cache: không tốn token


def test_budget_stops_after_reaching_limit() -> None:
    inner = FakeLLM(tokens=10)  # 20 token mỗi lời gọi
    llm = BudgetLLM(inner, max_tokens=30)
    llm.complete("s", "1")
    llm.complete("s", "2")  # lên 40 token: vượt ngân sách tối đa một lời gọi
    with pytest.raises(BudgetExceededError):
        llm.complete("s", "3")
    assert llm.used == 40
    assert len(inner.calls) == 2


def test_decorators_stack_in_factory_order() -> None:
    """Model chính lỗi thì dùng dự phòng; câu lấy từ cache không trừ ngân sách."""
    budget = BudgetLLM(RetryLLM(FakeLLM(fail=True), FakeLLM(model="du-phong")), max_tokens=20)
    llm = CachedLLM(budget)
    assert llm.complete("s", "u").model == "du-phong"
    assert llm.complete("s", "u").model == "du-phong"
    assert budget.used == 20
    with pytest.raises(BudgetExceededError):
        llm.complete("s", "câu mới")


def test_factory_fake_provider_needs_no_network() -> None:
    llm = LLMFactory(Settings(_env_file=None, llm_provider="fake")).create()
    assert isinstance(llm, CachedLLM)
    assert llm.complete("s", "u").model == "fake"


def test_factory_openai_falls_back_to_second_model(monkeypatch: pytest.MonkeyPatch) -> None:
    asked: list[str] = []

    def fake_urlopen(request: urllib.request.Request, timeout: float) -> io.BytesIO:
        assert isinstance(request.data, bytes)
        asked.append(json.loads(request.data)["model"])
        if asked[-1] == "chinh":
            raise TimeoutError("timed out")
        return _response("Chào.", prompt_tokens=3, completion_tokens=2)

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    reply = LLMFactory(Settings(_env_file=None, **GATEWAY)).create().complete("s", "u")
    assert reply.model == "du-phong"
    assert asked == ["chinh", "du-phong"]


@pytest.mark.parametrize(
    ("values", "message"),
    [
        (GATEWAY | {"llm_base_url": "", "llm_model": ""}, "LLM_BASE_URL, LLM_MODEL"),
        (GATEWAY | {"llm_provider": "gpt"}, "fake, openai"),
    ],
    ids=["thieu-url-model", "provider-la"],
)
def test_factory_rejects_unconfigured_or_unknown_provider(
    values: dict[str, Any], message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        LLMFactory(Settings(_env_file=None, **values)).create()


@pytest.mark.parametrize(
    ("key", "auth"), [("k", "Bearer k"), ("", None)], ids=["co-key", "an-danh"]
)
def test_openai_client_sends_chat_request_and_reads_usage(
    monkeypatch: pytest.MonkeyPatch, key: str, auth: str | None
) -> None:
    sent: list[urllib.request.Request] = []

    def fake_urlopen(request: urllib.request.Request, timeout: float) -> io.BytesIO:
        sent.append(request)
        return _response("Mình là dân.", prompt_tokens=12, completion_tokens=5)

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    reply = OpenAICompatibleLLM("https://gw.test/api/", key, "m").complete("hệ thống", "câu hỏi")
    assert (reply.text, reply.model, reply.tokens_in, reply.tokens_out) == (
        "Mình là dân.",
        "m",
        12,
        5,
    )
    request = sent[0]
    assert request.full_url == "https://gw.test/api/chat/completions"
    assert request.get_header("Authorization") == auth  # "Bearer " rỗng bị cổng trả 401
    assert isinstance(request.data, bytes)
    body = json.loads(request.data)
    assert body["messages"] == [
        {"role": "system", "content": "hệ thống"},
        {"role": "user", "content": "câu hỏi"},
    ]
    assert body["reasoning"] == {"enabled": False}  # không thì model suy luận trả content rỗng


@pytest.mark.parametrize(
    "outcome",
    [
        TimeoutError("timed out"),
        urllib.error.URLError("mất mạng"),
        urllib.error.HTTPError("u", 429, "Too Many Requests", Message(), io.BytesIO(b"rate limit")),
        io.BytesIO(b"<html>"),
        _response(None),
    ],
    ids=["qua-gio", "mat-mang", "het-luot", "json-hong", "tra-ve-rong"],
)
def test_openai_client_raises_llm_error(
    monkeypatch: pytest.MonkeyPatch, outcome: Exception | io.BytesIO
) -> None:
    def fake_urlopen(request: urllib.request.Request, timeout: float) -> io.BytesIO:
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    with pytest.raises(LLMError):
        OpenAICompatibleLLM("https://gw.test", "k", "m").complete("s", "u")


def test_factory_without_fallback_reports_primary_error(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_urlopen(request: urllib.request.Request, timeout: float) -> io.BytesIO:
        raise TimeoutError("timed out")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    no_fallback: dict[str, Any] = GATEWAY | {"llm_fallback_model": ""}
    llm = LLMFactory(Settings(_env_file=None, **no_fallback)).create()
    with pytest.raises(LLMError, match="chinh"):
        llm.complete("s", "u")
