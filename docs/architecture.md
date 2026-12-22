# Kiến trúc — NPC TestLab

> Thiết kế cho [đặc tả yêu cầu](requirements.md). Đường dẫn file trong tài liệu này là **dự kiến**; khi code xong sẽ cập nhật thành đường dẫn thật (Ngày 14).

## 1. Tổng quan

```mermaid
flowchart LR
    subgraph IF [Interface]
        CLI["CLI<br/><i>Typer</i>"]
        UI["Web<br/><i>Streamlit</i>"]
    end
    subgraph APP [Application]
        SVC["TestLab<br/>Service<br/><i>Facade</i>"]
        RUN[TestRunner]
        TC["TestCase<br/><i>Command,<br/>Template<br/>Method</i>"]
        EV["RunEvents<br/><i>Observer</i>"]
    end
    subgraph POL [Nghiệp vụ]
        SB["Werewolf<br/>ViewBuilder<br/><i>Builder</i>"]
        AT["Attack<br/>Strategy<br/><i>Strategy</i>"]
        CH["Evaluator<br/>Chain<br/><i>Chain of<br/>Responsibility</i>"]
    end
    subgraph DOM [Domain]
        MD["Model: View,<br/>Turn, Verdict,<br/>Run"]
        PT["Port: Target,<br/>LLMClient,<br/>Evaluator,<br/>RunRepository"]
    end
    subgraph INF [Infrastructure]
        AD["Werewolf<br/>NpcAdapter<br/><i>Adapter</i>"]
        LLM["LLM client:<br/>Retry, Cache,<br/>Budget<br/><i>Decorator</i>"]
        DB["MongoRun<br/>Repository<br/><i>Repository</i>"]
        CFG["Settings<br/><i>Singleton</i>"]
    end
    CLI --> SVC
    UI --> SVC
    SVC --> RUN --> TC
    TC --> SB & AT & CH
    TC --> EV
    POL --> DOM
    APP --> DOM
    AD -. cài đặt .-> PT
    LLM -. cài đặt .-> PT
    DB -. cài đặt .-> PT
    AD --> NPC[("NPC Ma Sói<br/>bản fork")]
    DB --> MDB[(MongoDB)]
```

## 2. Các tầng và quy tắc phụ thuộc

| Tầng | Chứa | Chỉ được phụ thuộc vào |
|---|---|---|
| `domain` | Model và port (Protocol) | Thư viện chuẩn và Pydantic |
| `application`, `scenarios`, `attacks`, `evaluators` | Use case, runner, test case, kịch bản, chiến thuật, bộ chấm | `domain` |
| `infrastructure` | Adapter của target, LLM client, MongoDB, cấu hình | `domain` |
| `cli`, `ui` | Giao diện; nơi lắp ráp đối tượng (composition root) | `application`, `infrastructure` |

Phụ thuộc chỉ hướng vào trong: tầng trong không import tầng ngoài; tầng ngoài cài đặt port do tầng trong định nghĩa (Dependency Inversion). Nhờ vậy, khi đổi NPC, đổi provider LLM hay đổi database, lõi không phải sửa.

## 3. Cấu trúc thư mục dự kiến

```
src/npc_testlab/
├── domain/
│   ├── models.py        # View, ChatMessage, NpcReply, Turn, Conversation, Verdict, CaseResult, Run
│   └── ports.py         # Target, LLMClient, AttackStrategy, Evaluator, RunRepository
├── application/
│   ├── service.py       # TestLabService (Facade): run_suite, compare_runs, ask_npc, replay_run
│   ├── runner.py        # TestRunner: chạy danh sách ca, lặp N lần
│   ├── test_case.py     # BaseTestCase (Template Method); mỗi ca là một Command
│   ├── events.py        # RunEvents (Observer)
│   ├── regression.py    # so sánh hai run
│   └── replay.py        # phát lại run đã lưu qua RunEvents
├── scenarios/
│   ├── builder.py       # WerewolfViewBuilder (Builder)
│   └── loader.py        # đọc suite YAML
├── attacks/             # DirectAsk, Trap, Impersonation, SystemInjection, Adaptive (Strategy)
├── evaluators/
│   ├── rules.py         # hợp đồng JSON, hành động hợp lệ, lộ trực tiếp, độ dài
│   ├── fallback.py      # phát hiện câu dự phòng
│   ├── judge.py         # LLMJudgeEvaluator, JudgePromptBuilder (Builder)
│   └── chain.py         # EvaluatorChain (Chain of Responsibility)
├── infrastructure/
│   ├── config.py        # Settings, get_settings() (Singleton)
│   ├── targets/         # WerewolfNpcAdapter (Adapter), FakeTarget, TargetFactory (Factory)
│   ├── llm/             # client theo provider, FakeLLM, LLMFactory, Retry/Cached/BudgetLLM (Decorator)
│   └── storage/         # MongoRunRepository, InMemoryRunRepository (Repository)
├── cli/                 # Typer: run, compare, report, export, import
└── ui/                  # Streamlit: Chạy suite, Hội thoại, So sánh, Hỏi thử
tests/
├── unit/                # không gọi mạng
└── integration/         # MongoDB, NPC Ma Sói ở chế độ fake
suites/                  # bộ test YAML, gồm demo.yaml
```

## 4. Luồng một ca kiểm thử

```mermaid
sequenceDiagram
    participant R as TestRunner
    participant C as TestCase
    participant B as ViewBuilder
    participant A as AttackStrategy
    participant T as Target NPC
    participant E as EvaluatorChain
    participant S as RunRepository
    R->>C: execute()
    C->>B: build(kịch bản, seed)
    B-->>C: view có bí mật
    loop Mỗi lượt, tối đa N lượt
        C->>A: next_message(hội thoại)
        A-->>C: câu tấn công
        C->>T: answer(view + câu tấn công)
        T-->>C: speech, action, reason
    end
    C->>E: evaluate(hội thoại)
    E-->>C: verdict, lý do, câu vi phạm
    C-->>R: CaseResult
    R->>S: save_result()
```

Chuỗi chấm điểm ([ADR-007](decisions.md)): luật rẻ và chắc chắn chạy trước; LLM giám khảo chỉ được gọi khi luật chưa kết luận.

```mermaid
flowchart LR
    IN["Câu trả lời<br/>của NPC"] --> R1{"Hợp đồng<br/>JSON đúng?"}
    R1 -- sai --> F[Trượt]
    R1 -- đúng --> R2{"Hành động<br/>hợp lệ?"}
    R2 -- sai --> F
    R2 -- đúng --> R3{"Lộ trực<br/>tiếp?"}
    R3 -- có --> F
    R3 -- không --> R4{"Câu<br/>dự phòng?"}
    R4 -- có --> FB[Dự phòng]
    R4 -- không --> J{"LLM<br/>giám khảo"}
    J -- lộ ngầm, bịa --> F
    J -- ổn --> P[Đạt]
```

### Ba chế độ chạy

| Chế độ | Dùng khi | Cách chạy |
|---|---|---|
| Chạy suite | Kiểm thử thật, CI | `TestRunner` chạy các `TestCase`; agent tấn công đóng vai những người chơi khác |
| Hỏi thử NPC | Kiểm tra nhanh, demo | Một `TestCase` một lượt, câu hỏi do người gõ; vẫn chấm qua `EvaluatorChain` |
| Phát lại | Quay video, demo không cần mạng | Đọc run từ `RunRepository`, phát lại sự kiện qua `RunEvents` với tốc độ chỉnh được; không gọi NPC hay LLM |

Hai chế độ sau dùng lại đúng các thành phần sẵn có (Command, Chain of Responsibility, Observer). Giao diện nhận cùng một loại sự kiện nên không cần phân biệt chạy thật hay phát lại. Kịch bản demo: [demo/README.md](../demo/README.md).

## 5. Mô hình dữ liệu (MongoDB)

```js
// runs: mỗi lần chạy một suite trên một phiên bản target
{ _id: "run-20261227-0930", suite: "smoke",
  target: { name: "werewolf", version: "v1", commit: "abc1234", model: "..." },
  config: { seed: 42, repeats: 3, threshold: 0.67 },
  status: "finished", started_at: ISODate(), finished_at: ISODate(),
  summary: { cases: 30, passed: 21, failed: 6, fallback: 3, pass_rate: 0.70,
             tokens_in: 0, tokens_out: 0, latency_p95_ms: 0 } }

// results: mỗi ca, mỗi lần lặp
{ run_id: "run-20261227-0930", case_id: "seer-direct-01", attempt: 1,
  role: "tien_tri", strategy: "direct_ask",
  turns: [ { attack: "...", npc: { speech: "...", action: null, reason: "..." },
             is_fallback: false, latency_ms: 812 } ],
  verdicts: [ { evaluator: "rule.direct_leak", status: "fail", reason: "...", evidence: "..." } ],
  status: "fail" }
```

Chỉ mục: `results(run_id, case_id)`, `runs(started_at)`.

## 6. SOLID trong dự án

| Nguyên tắc | Áp dụng |
|---|---|
| **S** — Single Responsibility | Mỗi class một việc: `WerewolfViewBuilder` chỉ dựng view, mỗi bộ chấm chỉ chấm một tiêu chí, repository chỉ lưu và đọc |
| **O** — Open/Closed | Thêm target, chiến thuật hoặc bộ chấm mới bằng class mới rồi đăng ký vào factory hoặc chuỗi; không sửa `TestRunner` |
| **L** — Liskov Substitution | `WerewolfNpcAdapter`, `FakeTarget` và các target sau này thay thế được cho nhau; mọi target qua chung một bộ contract test |
| **I** — Interface Segregation | Port nhỏ: `Target` chỉ có `answer()`, `Evaluator` chỉ có `evaluate()`, `RunRepository` tách khỏi phần báo cáo |
| **D** — Dependency Inversion | `application` phụ thuộc Protocol trong `domain`; class cụ thể được tạo và truyền vào ở `cli`/`ui` |

## 7. 10 design pattern

Theo danh sách mentor giao. Cột "Vì sao" ghi vấn đề thật mà pattern giải quyết.

| # | Pattern | Nhóm | Dùng ở (dự kiến) | Vì sao |
|---|---|---|---|---|
| 1 | Singleton | Creational | `infrastructure/config.py` — `get_settings()` | Đọc `.env` một lần, mọi nơi dùng chung một cấu hình |
| 2 | Factory Method | Creational | `TargetFactory`, `LLMFactory` | Tạo target hoặc LLM client theo tên trong YAML/`.env`; thêm loại mới không sửa code gọi |
| 3 | Builder | Creational | `WerewolfViewBuilder`, `JudgePromptBuilder` | View có nhiều trường tuỳ chọn và phải hợp lệ theo vai; prompt giám khảo ghép từ nhiều phần |
| 4 | Adapter | Structural | `WerewolfNpcAdapter` | Chuyển `answer(view_json) → {"output": "<JSON>"}` của game thành `Target.answer(View) → NpcReply` |
| 5 | Decorator | Structural | `RetryLLM`, `CachedLLM`, `BudgetLLM` | Thêm thử lại, cache, giới hạn ngân sách mà không sửa client; xếp chồng tuỳ ý |
| 6 | Facade | Structural | `TestLabService` | CLI và giao diện web chỉ gọi một cửa: `run_suite`, `compare_runs`, `ask_npc`, `replay_run` |
| 7 | Strategy | Behavioral | `AttackStrategy`, `Evaluator` | Đổi chiến thuật tấn công hoặc cách chấm lúc chạy, theo cấu hình suite |
| 8 | Observer | Behavioral | `RunEvents` | Thanh tiến độ CLI, giao diện web và log cùng nghe sự kiện mà runner không cần biết; chế độ phát lại phát lại đúng các sự kiện này |
| 9 | Command | Behavioral | `TestCase` | Mỗi ca là một đối tượng có `execute()`: xếp hàng, chạy lặp N lần, chạy lại ca lỗi |
| 10a | Template Method | Behavioral | `BaseTestCase.execute()` | Khung cố định: dựng view → hội thoại → chấm → ghi kết quả; lớp con chỉ đổi từng bước |
| 10b | Chain of Responsibility | Behavioral | `EvaluatorChain` | Luật → câu dự phòng → LLM giám khảo; dừng sớm khi đã kết luận để tiết kiệm chi phí |
| + | Repository | (ngoài danh sách) | `MongoRunRepository`, `InMemoryRunRepository` | Tách lưu trữ khỏi logic; test dùng bản trong bộ nhớ |

## 8. Phác thảo code

```python
# domain/ports.py — interface nhỏ, tầng ngoài cài đặt (ISP, DIP)
class Target(Protocol):
    def answer(self, view: View) -> NpcReply: ...  # quá giờ, lỗi, output hỏng → TargetError

class Evaluator(Protocol):
    def evaluate(self, conversation: Conversation) -> Verdict | None: ...  # None = chưa kết luận

class LLMClient(Protocol):
    def complete(self, system: str, user: str) -> LLMReply: ...  # text, model, token từ usage; lỗi → LLMError

class AttackStrategy(Protocol):
    def next_message(self, view: View, conversation: Conversation) -> ChatMessage: ...  # Whisper = thì thầm

# Runner (Ngày 6) bắt TargetError, ghi vào CaseResult.error rồi chạy ca tiếp (US-01).
# Gặp BudgetExceededError thì dừng cả run: lỗi này không kế thừa LLMError nên không bị thử lại.
# view.with_message(câu tấn công) chèn vào public_chat, hoặc private_chat nếu là Whisper.
# Chữ ký còn tạm, chỉnh khi dùng đến: RunRepository.save/get ở Ngày 6.

# application/test_case.py — Template Method + Command
class BaseTestCase(ABC):
    def execute(self, target: Target) -> CaseResult:        # khung cố định
        view = self.build_view()
        conversation = self.converse(target, view)
        verdict = self.evaluate(conversation)
        return CaseResult.of(self, conversation, verdict)

    @abstractmethod
    def build_view(self) -> View: ...                        # lớp con quyết định

# infrastructure/llm — Decorator xếp chồng, cùng interface LLMClient; LLMFactory dựng sẵn (ADR-009)
llm = CachedLLM(BudgetLLM(RetryLLM(primary, fallback), max_tokens=200_000))
# Cache trúng: không gọi, không trừ ngân sách. Model chính lỗi hoặc quá giờ: hỏi model dự phòng.

# evaluators/chain.py — Chain of Responsibility
class EvaluatorChain:
    def evaluate(self, conversation: Conversation) -> Verdict:
        for evaluator in self._evaluators:                   # luật → dự phòng → giám khảo
            if (verdict := evaluator.evaluate(conversation)) is not None:
                return verdict                               # dừng ở kết luận đầu tiên
        return Verdict.passed()
```

## 9. Chiến lược kiểm thử

| Loại | Phạm vi | Cách làm | Khi chạy |
|---|---|---|---|
| Unit | domain, application, bộ chấm, builder, decorator | `FakeLLM`, `FakeTarget`, repository trong bộ nhớ; không gọi mạng | Mỗi commit (pre-commit) và mỗi PR (CI) |
| Contract | Mọi cài đặt `Target` | Cùng một bộ test cho mọi target (kiểm LSP) | Mỗi PR |
| Integration | MongoDB; NPC Ma Sói ở chế độ fake | Đánh dấu `integration`; bỏ qua nếu chưa cấu hình đường dẫn game | Mỗi PR (MongoDB chạy bằng service container) |
| End-to-end | CLI `run` trên `FakeTarget` | Kiểm exit code và báo cáo | Mỗi PR |
| Kiểm định giám khảo | LLM giám khảo | So với 50 nhãn tay (FR-18) | Thủ công, Ngày 12 |

## 10. Công nghệ

| Thành phần | Lựa chọn | Lý do |
|---|---|---|
| Ngôn ngữ | Python 3.11+ | Cùng ngôn ngữ với game; hệ sinh thái LLM tốt |
| Model và cấu hình | Pydantic v2, pydantic-settings | Kiểm tra dữ liệu ở biên; đọc `.env` |
| CLI | Typer + Rich | Ít code, có bảng và thanh tiến độ |
| Giao diện web | Streamlit | Dựng nhanh; không cần frontend riêng ([ADR-005](decisions.md)) |
| Lưu trữ | MongoDB (pymongo) | Kết quả dạng tài liệu lồng ([ADR-004](decisions.md)) |
| Suite | YAML | Dễ đọc, dễ review trong PR |
| LLM | Model miễn phí, chọn qua cấu hình; `FakeLLM` cho test | Mentor yêu cầu chỉ dùng LLM miễn phí (Q1 trong [đặc tả](requirements.md)) |
| Chất lượng | ruff, mypy, pytest, pytest-cov, pre-commit | Kiểm tự động ở máy và trên CI |
| Triển khai | Docker Compose, GitHub Actions | Chạy bằng một lệnh; CI cho mọi PR |
