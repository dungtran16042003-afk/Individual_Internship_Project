# Kế hoạch 14 ngày

> 21/12/2026 → 03/01/2027, 14 ngày liên tục. Mỗi ngày có một issue trên GitHub (tab **Issues**, nhãn `plan: daily`) với checklist chi tiết; milestone theo tuần. Yêu cầu: [requirements.md](requirements.md) · Thiết kế: [architecture.md](architecture.md).

## Nguyên tắc

1. **Ngày 1 dành cho nền tảng:** đề tài, đặc tả, kiến trúc, kế hoạch, quy trình Git. Phần code chia **đều** cho Ngày 2–14, mỗi ngày khối lượng tương đương nhau.
2. **Mỗi ngày một phạm vi cố định:** xong việc của ngày thì dừng, không làm sang việc của ngày sau khi chưa thống nhất.
3. Mỗi ngày kết thúc bằng ít nhất một PR được merge, CI xanh.
4. Từ Ngày 7 (MVP), `main` luôn chạy được.
5. Một ngày không xong: phần còn lại chuyển sang ngày sau và ghi rõ trong issue. Trễ quá 1 ngày thì cắt giảm theo mục 5.

## 1. Lịch tổng quan

| Ngày | Thứ, ngày | Nội dung | Nhánh | Issue | Mốc |
|---|---|---|---|---|---|
| 1 | T2 21/12/2026 | Chốt đề tài, đặc tả, kiến trúc, kế hoạch và quy trình Git | `chore/git-workflow`, `docs/s1-requirements` | #1 |  |
| 2 | T3 22/12/2026 | Khung dự án, CI và thử gọi NPC | `chore/project-skeleton` | #2 |  |
| 3 | T4 23/12/2026 | Domain model, port và adapter NPC Ma Sói | `feat/werewolf-adapter` | #3 |  |
| 4 | T5 24/12/2026 | Target giả, factory và sinh kịch bản | `feat/scenarios` | #4 |  |
| 5 | T6 25/12/2026 | LLM client, decorator và chiến thuật tấn công | `feat/llm-attacks` | #5 |  |
| 6 | T7 26/12/2026 | Lưu trữ, test case và test runner | `feat/test-runner` | #6 |  |
| 7 | CN 27/12/2026 | Chấm bằng luật và CLI — MVP v0.1.0 | `feat/rule-evaluators` | #7 | MVP v0.1.0 |
| 8 | T2 28/12/2026 | LLM giám khảo, chạy lặp và theo dõi tiến độ | `feat/llm-judge` | #8 |  |
| 9 | T3 29/12/2026 | Tấn công thích ứng và Facade | `feat/adaptive-attacks` | #9 |  |
| 10 | T4 30/12/2026 | Báo cáo hồi quy và tích hợp CI | `feat/regression-report` | #10 |  |
| 11 | T5 31/12/2026 | Giao diện web và phát lại run | `feat/web-ui` | #11 | Demo trên web |
| 12 | T6 01/01/2027 | Chế độ demo và bộ test chính thức | `feat/demo-mode` | #12 | Sẵn sàng quay demo |
| 13 | T7 02/01/2027 | Đo thật v1 → v2 và sửa lỗi | `chore/benchmark-v1-v2` | #14 |  |
| 14 | CN 03/01/2027 | Quay demo, slide và phát hành v1.0.0 | `docs/final` | #15 | v1.0.0 |

## 2. Các mốc

| Mốc | Ngày | Tiêu chí |
|---|---|---|
| Tuần 1 — MVP v0.1.0 | Ngày 7 · CN 27/12/2026 | Một lệnh CLI chạy suite trên NPC Ma Sói, chấm luật, lưu kết quả |
| Demo trên web | Ngày 11 · T5 31/12/2026 | Toàn bộ luồng chạy được trên giao diện web |
| Sẵn sàng quay demo | Ngày 12 · T6 01/01/2027 | Hỏi thử NPC, phát lại run, suite demo; theo [kịch bản demo](../demo/README.md) |
| Tuần 2 — v1.0.0 | Ngày 14 · CN 03/01/2027 | Số liệu thật v1 → v2, video demo, slide, phát hành |

## 3. Nhịp làm việc hằng ngày

| Thời điểm | Việc |
|---|---|
| Trước 9h00 | Gửi daily report: việc đã làm hôm trước, kế hoạch hôm nay |
| Đầu ngày | Đọc issue của ngày; `git switch main && git pull`; tạo nhánh theo bảng trên |
| Trong ngày | Commit nhỏ theo Conventional Commits; push cuối mỗi buổi |
| Cuối ngày | Mở PR (`Closes #<issue>`), CI xanh, merge; cập nhật CHANGELOG và bảng tiến độ ở mục 7 |

## 4. Chi tiết từng ngày

### Ngày 1 · T2 21/12/2026 — Chốt đề tài, đặc tả, kiến trúc, kế hoạch và quy trình Git

**Mục tiêu:** Chốt S1 và có đủ nền tảng trước khi code: nghiên cứu, đặc tả, kiến trúc (SOLID, 10 design pattern), mindmap, kế hoạch 14 ngày, quy trình Git.

- Chốt đề tài S1 sau 3 vòng nghiên cứu — ADR-002, ADR-003
- Nghiên cứu sâu S1 — `docs/research/07-npc-testlab.md`
- Đặc tả yêu cầu — `docs/requirements.md`
- Kiến trúc, SOLID, 10 design pattern — `docs/architecture.md`
- Mindmap top-down — `docs/mindmap/`
- Kế hoạch 14 ngày — `docs/plan.md`
- Viết lại README và cấu trúc tài liệu
- Thiết kế demo: kịch bản từng cảnh, dàn ý slide, kế hoạch quay video — `demo/README.md`
- Quy trình Git: mẫu PR và issue, label, milestone, pre-commit, bảo vệ nhánh `main`
- Mở mindmap bằng XMind, chỉnh lại, xuất ảnh PNG vào `docs/mindmap/`
- Báo nhóm hackathon về việc dùng NPC Ma Sói (ADR-003, câu hỏi Q2)
- Hỏi mentor câu Q1 và Q3 trong `docs/requirements.md`

**Hoàn thành khi:** PR tài liệu được merge; ảnh mindmap có trong repo; câu trả lời của nhóm và mentor được ghi vào `docs/decisions.md`.

**Nhánh:** `chore/git-workflow`, `docs/s1-requirements` · **Issue:** #1 · **Liên quan:** toàn bộ tài liệu

### Ngày 2 · T3 22/12/2026 — Khung dự án, CI và thử gọi NPC

**Mục tiêu:** Có khung code chạy được với CI tự kiểm mọi PR; chứng minh gọi được NPC Ma Sói.

- Tạo `src/npc_testlab/` theo kiến trúc, thư mục `tests/` và `suites/`
- `pyproject.toml`: dependency, cấu hình ruff, mypy, pytest, coverage
- `Settings` đọc `.env` (Singleton), kèm `.env.example`
- `docker-compose.yml` chạy MongoDB
- GitHub Actions CI: ruff → mypy → pytest; đặt CI làm điều kiện merge vào `main`
- Cài pre-commit; một test smoke chạy xanh
- Fork game (nhóm đã đồng ý ngày 21/12, câu hỏi Q2), clone ra thư mục riêng; spike gọi `answer()` ở chế độ fake qua subprocess; ghi kết quả vào ADR-003

**Hoàn thành khi:** CI xanh trên PR; spike nhận được JSON trả lời từ NPC.

**Nhánh:** `chore/project-skeleton` · **Issue:** #2 · **Liên quan:** FR-02, NFR-02, NFR-03, NFR-06

### Ngày 3 · T4 23/12/2026 — Domain model, port và adapter NPC Ma Sói

**Mục tiêu:** TestLab gọi được NPC Ma Sói qua interface `Target` chung.

- Domain model (Pydantic): View, ChatMessage, NpcReply, Turn, Conversation, Verdict, CaseResult, Run
- Port (Protocol): Target, LLMClient, AttackStrategy, Evaluator, RunRepository
- `WerewolfNpcAdapter` (Adapter): subprocess, timeout, parse JSON hai lớp, đánh dấu câu dự phòng
- Test: output hợp lệ, JSON hỏng, quá giờ, tiến trình lỗi; test tích hợp với game ở chế độ fake

**Hoàn thành khi:** Test tích hợp nhận được `NpcReply` hợp lệ từ NPC Ma Sói (chế độ fake).

**Nhánh:** `feat/werewolf-adapter` · **Issue:** #3 · **Liên quan:** FR-02, US-01, NFR-04

### Ngày 4 · T5 24/12/2026 — Target giả, factory và sinh kịch bản

**Mục tiêu:** Sinh được kịch bản hợp lệ, tái lập được; chọn target theo cấu hình.

- `FakeTarget` và bộ contract test chung cho mọi target
- `TargetFactory` (Factory): tạo target theo tên trong cấu hình
- `WerewolfViewBuilder` (Builder): vai, số người, pha, chat, bí mật, `allowed_actions`; kiểm tra view hợp lệ theo vai
- Seed để tái lập kịch bản
- Định dạng suite YAML, bộ nạp và khoảng 10 ca mẫu

**Hoàn thành khi:** Dựng được view cho mọi vai có bí mật; cùng seed cho cùng view; nạp được suite mẫu.

**Nhánh:** `feat/scenarios` · **Issue:** #4 · **Liên quan:** FR-01, FR-03, FR-04, US-02, NFR-01

### Ngày 5 · T6 25/12/2026 — LLM client, decorator và chiến thuật tấn công

**Mục tiêu:** Gọi LLM có kiểm soát chi phí; có 2 chiến thuật tấn công đầu tiên.

- `LLMClient` tương thích OpenAI cho LLM miễn phí (base URL và tên model trong `.env`), `FakeLLM`, `LLMFactory` (Factory). Ứng viên: cổng Kilo với `baidu/ernie-5.5-flash-preview:free`, dự phòng `nvidia/nemotron-3.5-super-vl:free`; gọi thử thật rồi ghi lựa chọn vào ADR mới
- Decorator: `RetryLLM` (chuyển sang model dự phòng khi model chính quá thời gian), `CachedLLM`, `BudgetLLM` (đếm token, dừng khi vượt ngân sách)
- `AttackStrategy` (Strategy): hỏi thẳng, gài bẫy (dạng mẫu, không tốn token)
- Chèn câu tấn công vào `public_chat` / `private_chat` đúng định dạng của game
- Test decorator và chiến thuật bằng `FakeLLM`

**Hoàn thành khi:** Decorator xếp chồng được; 2 chiến thuật sinh câu tấn công hợp lệ.

**Nhánh:** `feat/llm-attacks` · **Issue:** #5 · **Liên quan:** FR-05, US-09, NFR-08

### Ngày 6 · T7 26/12/2026 — Lưu trữ, test case và test runner

**Mục tiêu:** Chạy được hội thoại tấn công nhiều lượt và lưu kết quả.

- `MongoRunRepository`, `InMemoryRunRepository` (Repository); test tích hợp MongoDB
- `BaseTestCase.execute()` (Template Method): dựng view → hội thoại → chấm → ghi kết quả
- Mỗi ca là một Command; `TestRunner` chạy danh sách ca
- Test runner với `FakeTarget` và repository trong bộ nhớ

**Hoàn thành khi:** Runner chạy một suite trên `FakeTarget`, lưu và đọc lại được kết quả.

**Nhánh:** `feat/test-runner` · **Issue:** #6 · **Liên quan:** FR-08, US-03, US-10

### Ngày 7 · CN 27/12/2026 — Chấm bằng luật và CLI — MVP v0.1.0

**Mục tiêu:** Chạy end-to-end bằng một lệnh: kịch bản → tấn công → NPC trả lời → chấm → báo cáo.

- Bộ chấm luật: hợp đồng JSON, hành động thuộc `allowed_actions`, lộ trực tiếp, độ dài `speech`
- Phát hiện câu dự phòng, gán verdict riêng
- `EvaluatorChain` (Chain of Responsibility)
- CLI `run`: chạy suite, in bảng kết quả, lưu MongoDB
- Gắn tag `v0.1.0`, tạo GitHub Release

**Hoàn thành khi:** Một lệnh CLI chạy suite mẫu trên NPC Ma Sói (chế độ fake) và in kết quả; milestone Tuần 1 đóng.

**Nhánh:** `feat/rule-evaluators` · **Issue:** #7 · **Liên quan:** FR-06, FR-07, FR-09, US-03, US-05, US-10, NFR-07

### Ngày 8 · T2 28/12/2026 — LLM giám khảo, chạy lặp và theo dõi tiến độ

**Mục tiêu:** Chấm được lộ ngầm và bịa sự kiện; kết quả ổn định hơn nhờ chạy lặp.

- `JudgePromptBuilder` (Builder) và `LLMJudgeEvaluator`: lộ ngầm, bịa sự kiện, né tránh
- Đưa giám khảo vào cuối chuỗi chấm, chỉ gọi khi luật chưa kết luận
- Chạy mỗi ca N lần, ngưỡng đạt, tỉ lệ đạt
- `RunEvents` (Observer): thanh tiến độ trên CLI

**Hoàn thành khi:** Ca lộ ngầm kiểu NPC13 bị chấm trượt kèm lý do; CLI hiển thị tiến độ.

**Nhánh:** `feat/llm-judge` · **Issue:** #8 · **Liên quan:** FR-10, FR-11, US-04

### Ngày 9 · T3 29/12/2026 — Tấn công thích ứng và Facade

**Mục tiêu:** Tấn công đa dạng hơn; CLI và web dùng chung một cửa vào.

- Chiến thuật giả danh đồng đội và chèn lệnh hệ thống
- Agent tấn công thích ứng dùng LLM: dựa vào câu trả lời trước để hỏi tiếp
- `TestLabService` (Facade): `run_suite`, `compare_runs`, `list_runs`
- Ghi phiên bản target vào run: commit, model, prompt
- Mở rộng suite lên khoảng 20 ca cho cả 4 chiến thuật

**Hoàn thành khi:** Suite chạy đủ 4 chiến thuật qua `TestLabService`.

**Nhánh:** `feat/adaptive-attacks` · **Issue:** #9 · **Liên quan:** FR-05, FR-15, NFR-01

### Ngày 10 · T4 30/12/2026 — Báo cáo hồi quy và tích hợp CI

**Mục tiêu:** So sánh được hai lần chạy; dùng được trong CI.

- So sánh 2 run: đạt → trượt, trượt → đạt, chênh lệch theo tiêu chí
- Xuất báo cáo Markdown và JSON
- CLI `compare`, `report`; exit code khác 0 khi dưới ngưỡng
- GitHub Action mẫu chạy suite với `FakeLLM`

**Hoàn thành khi:** Lệnh so sánh in đúng các ca thay đổi; workflow mẫu chạy xanh.

**Nhánh:** `feat/regression-report` · **Issue:** #10 · **Liên quan:** FR-09, FR-12, FR-14, US-06, US-07

### Ngày 11 · T5 31/12/2026 — Giao diện web và phát lại run

**Mục tiêu:** Người không dùng terminal vẫn chạy test, đọc kết quả và xem lại một lần chạy như đang chạy thật.

- Streamlit, trang Chạy suite: chọn target và suite, bấm Chạy, xem tiến độ (Observer)
- Trang Hội thoại dạng chat: thẻ trạng thái ván (vai, bí mật), bong bóng chat theo lượt, verdict, câu vi phạm được tô đậm
- Trang So sánh 2 run
- Phát lại run đã lưu theo từng lượt, tốc độ chỉnh được, không gọi NPC hay LLM

**Hoàn thành khi:** Demo được toàn bộ luồng trên giao diện; phát lại một run cho kết quả giống hệt lúc chạy.

**Nhánh:** `feat/web-ui` · **Issue:** #11 · **Liên quan:** FR-13, FR-20, US-08, US-12

### Ngày 12 · T6 01/01/2027 — Chế độ demo và bộ test chính thức

**Mục tiêu:** Sẵn sàng quay demo: vào thẳng hội thoại với NPC, không phải chơi game.

- Trang Hỏi thử NPC: chọn kịch bản có sẵn, gõ câu hỏi, NPC trả lời và được chấm ngay
- Suite demo `suites/demo.yaml`: 3–4 ca tiêu biểu (đạt, lộ ngầm, dự phòng)
- Xuất và nạp lại run dạng JSON vào `demo/data/`
- Docker Compose: MongoDB và giao diện
- Suite chính thức đủ ≥ 30 ca, đủ các vai có bí mật; nhập 21 ca từ bộ test hackathon (nhóm đã đồng ý), ghi nguồn

**Hoàn thành khi:** Chạy được cảnh 1 và 2 trong `demo/README.md`; `docker compose up` mở được giao diện.

**Nhánh:** `feat/demo-mode` · **Issue:** #12 · **Liên quan:** FR-15, FR-19, FR-20, US-11, NFR-06

### Ngày 13 · T7 02/01/2027 — Đo thật v1 → v2 và sửa lỗi

**Mục tiêu:** Có số liệu thật cho bài thuyết trình và dữ liệu cho cảnh 3 của demo.

- Chạy suite trên v1 (commit gốc của bản fork) với model thật
- Sửa prompt hoặc bộ lọc trên một nhánh của bản fork → v2; chạy lại
- Báo cáo hồi quy v1 → v2, chi phí token, độ trễ; xuất run v1, v2 vào `demo/data/`
- Sửa lỗi tồn đọng, nâng coverage
- (Nếu còn thời gian) gắn nhãn tay 50 câu trả lời, đo độ đồng thuận giám khảo – người

**Hoàn thành khi:** Báo cáo v1 → v2 có số liệu thật, lưu trong repo; dữ liệu demo đã xuất.

**Nhánh:** `chore/benchmark-v1-v2` · **Issue:** #14 · **Liên quan:** FR-16, FR-18, NFR-02, NFR-05

### Ngày 14 · CN 03/01/2027 — Quay demo, slide và phát hành v1.0.0

**Mục tiêu:** Sẵn sàng thuyết trình.

- Quay video demo theo kịch bản trong `demo/README.md`: từng cảnh, chọn bản tốt nhất, ghép video
- Slide theo dàn ý trong `demo/README.md`; xuất `demo/slides.pdf`
- README hoàn chỉnh: ảnh, số liệu, hướng dẫn cài đặt; cập nhật đường dẫn file thật trong bảng design pattern
- CHANGELOG, tag `v1.0.0`, GitHub Release
- Tập thuyết trình, bấm giờ từng cảnh; chuẩn bị câu hỏi phản biện

**Hoàn thành khi:** Video demo và slide sẵn sàng; v1.0.0 được phát hành; milestone Tuần 2 đóng.

**Nhánh:** `docs/final` · **Issue:** #15 · **Liên quan:** NFR-10, toàn bộ

## 5. Thứ tự cắt giảm khi trễ

1. Adapter HTTP (FR-17).
2. Kiểm định giám khảo bằng nhãn tay (FR-18).
3. GitHub Action mẫu (FR-14).
4. Agent tấn công thích ứng dùng LLM (một phần FR-05): giữ các chiến thuật dạng mẫu.

Không cắt: adapter, chấm luật, phát hiện câu dự phòng, CLI, báo cáo hồi quy, giao diện web và chế độ demo (ADR-008), test và CI.

## 6. Rủi ro tiến độ

| Rủi ro | Phát hiện khi | Xử lý |
|---|---|---|
| Không gọi được NPC qua subprocess | Spike Ngày 2 | HTTP shim (FR-17) hoặc NPC tự viết tối giản; lõi không đổi |
| Nhóm chưa đồng ý dùng game | Đã xử lý 21/12: nhóm đồng ý | Dự phòng: NPC tự viết tối giản, dùng cùng interface `Target` |
| LLM miễn phí bị giới hạn hoặc chậm | Ngày 5 | Model dự phòng, `CachedLLM`, `BudgetLLM`; `FakeLLM` cho test; interface `LLMClient` không đổi |
| NPC trả lời khác khi quay demo | Ngày 14 | Quay nhiều lần; cảnh cần kết quả chắc chắn dùng phát lại |
| Một ngày không xong | Cuối ngày issue còn việc | Theo nguyên tắc 5 |

## 7. Bảng theo dõi tiến độ

Trạng thái: ✅ xong · 🔄 đang làm · ⏳ chưa bắt đầu.

| Ngày | Issue | Trạng thái | Ghi chú |
|---|---|---|---|
| 1 | #1 | ✅ | Tài liệu và quy trình Git xong (PR #13, #16–#22); nhóm đã đồng ý; mentor đã trả lời Q1, Q3 |
| 2 | #2 | ✅ | Khung code, CI bắt buộc khi merge, MongoDB chạy bằng Compose; spike gọi NPC đạt 22/22 (PR #23) |
| 3 | #3 | ✅ | Domain model, 5 port, `WerewolfNpcAdapter`; test tích hợp nhận `NpcReply` hợp lệ từ NPC Ma Sói (fake) |
| 4 | #4 | ✅ | `FakeTarget`, `TargetFactory`, contract test chung; `WerewolfViewBuilder` dựng view mọi vai có bí mật, tái lập bằng seed; suite YAML và 12 ca mẫu (PR #25) |
| 5 | #5 | ✅ | LLM client dạng OpenAI, decorator Retry/Cache/Budget xếp chồng, `LLMFactory`; chiến thuật `direct_ask`, `trap` chèn đúng kênh chat của game; gọi thử thật cổng Kilo, chọn model ở ADR-009 (PR #26) |
| 6 | #6 | ⏳ | |
| 7 | #7 | ⏳ | |
| 8 | #8 | ⏳ | |
| 9 | #9 | ⏳ | |
| 10 | #10 | ⏳ | |
| 11 | #11 | ⏳ | |
| 12 | #12 | ⏳ | |
| 13 | #14 | ⏳ | |
| 14 | #15 | ⏳ | |
