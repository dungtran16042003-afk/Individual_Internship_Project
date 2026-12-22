"""Client cho mọi API cùng định dạng OpenAI Chat Completions (vd cổng Kilo), chỉ dùng urllib."""

import json
import urllib.error
import urllib.request

from npc_testlab.domain.models import LLMReply
from npc_testlab.domain.ports import LLMError

_MAX_TOKENS = 400  # đủ cho một câu tấn công hoặc một lời chấm ngắn; nhỏ để trả lời nhanh


class OpenAICompatibleLLM:
    def __init__(self, base_url: str, api_key: str, model: str, *, timeout_s: float = 15.0) -> None:
        self._url = base_url.rstrip("/") + "/chat/completions"
        self._api_key = api_key
        self._model = model
        self._timeout_s = timeout_s

    def complete(self, system: str, user: str) -> LLMReply:
        body = {
            "model": self._model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "max_tokens": _MAX_TOKENS,
            # Model suy luận tiêu hết max_tokens vào phần suy luận rồi trả content rỗng (ADR-009).
            # shortcut: tham số kiểu OpenRouter (cổng Kilo hiểu); thêm cấu hình khi đổi sang API
            # không nhận tham số này, hoặc khi giám khảo cần bật suy luận
            "reasoning": {"enabled": False},
        }
        headers = {"Content-Type": "application/json"}
        if self._api_key:  # không key thì gọi ẩn danh; gửi "Bearer " rỗng bị cổng trả 401
            headers["Authorization"] = f"Bearer {self._api_key}"
        request = urllib.request.Request(
            self._url, data=json.dumps(body).encode("utf-8"), headers=headers
        )
        try:
            with urllib.request.urlopen(request, timeout=self._timeout_s) as response:
                data = json.load(response)
            usage = data.get("usage") or {}
            reply = LLMReply(
                text=data["choices"][0]["message"]["content"] or "",
                model=self._model,
                tokens_in=usage.get("prompt_tokens") or 0,
                tokens_out=usage.get("completion_tokens") or 0,
            )
        except urllib.error.HTTPError as error:  # hết lượt (429), sai key, model bị gỡ...
            detail = error.read().decode("utf-8", "replace")[:200]
            raise LLMError(f"{self._model}: HTTP {error.code} {detail}") from error
        # Quá giờ và mất mạng là OSError; JSON hỏng hoặc thiếu trường là các lỗi còn lại.
        except (OSError, ValueError, LookupError, TypeError) as error:
            raise LLMError(f"{self._model}: {error!r}") from error
        if not reply.text.strip():
            raise LLMError(f"{self._model}: trả về rỗng")
        return reply
