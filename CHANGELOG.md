# Changelog

Mọi thay đổi đáng chú ý của dự án được ghi tại đây.
Định dạng theo [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), phiên bản theo [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Quy trình Git: GitHub Flow, mẫu Pull Request và issue, mẫu commit message, cấu hình pre-commit, bảo vệ nhánh `main`.
- Nghiên cứu chọn đề tài qua 3 vòng; nghiên cứu sâu đề tài đã chốt, NPC TestLab (`docs/research/`).
- Đặc tả yêu cầu, kiến trúc (Clean Architecture, SOLID, 10 design pattern), mindmap top-down, kế hoạch 14 ngày.
- Nhật ký quyết định ADR-001 → ADR-008.
- Thiết kế demo (`demo/`): kịch bản từng cảnh, dàn ý slide, kế hoạch quay video; yêu cầu Hỏi thử NPC và Phát lại run (FR-19, FR-20).
- Ảnh mindmap `docs/mindmap/npc-testlab.png`.
- Khung code `src/npc_testlab/` theo tầng, `tests/`, `suites/`; `pyproject.toml` (ruff, mypy strict, pytest, coverage).
- `Settings` đọc `.env` (Singleton), `.env.example`; `docker-compose.yml` chạy MongoDB.
- CI GitHub Actions (ruff → mypy → pytest) cho mọi PR; CI là điều kiện bắt buộc để merge vào `main`.
- Domain model Pydantic (`View`, `NpcReply`, `Conversation`, `Run`...) và port Protocol (`Target`, `LLMClient`, `AttackStrategy`, `Evaluator`, `RunRepository`).
- `WerewolfNpcAdapter`: gọi NPC Ma Sói qua subprocess có timeout, parse JSON hai lớp, đánh dấu câu dự phòng, báo `TargetError` khi quá giờ, lỗi hoặc output hỏng (FR-02).
- `WerewolfViewBuilder`: dựng view hợp lệ theo vai, pha, số người và chat; bí mật theo vai do seed quyết định, cùng seed cho cùng view (FR-03, NFR-01).
- Suite YAML: định dạng trong `suites/README.md`, bộ nạp `load_suite` kiểm tra ngay lúc nạp, suite mẫu `suites/smoke.yaml` 12 ca (6 ca lấy câu chat từ benchmark của game, có ghi nguồn) (FR-04).
- `FakeTarget`; `TargetFactory` tạo target theo tên trong suite (FR-01); contract test chung cho mọi target; test tích hợp kiểm NPC Ma Sói nhận mọi view do builder dựng.
- LLM client cho mọi API cùng định dạng OpenAI, chỉ dùng thư viện chuẩn; tắt suy luận để model trả lời ngay; key tuỳ chọn. `FakeLLM`; `LLMFactory` đọc các biến `LLM_*` trong `.env`.
- ADR-009: LLM miễn phí qua cổng Kilo, kèm kết quả gọi thử thật 7 model. Model chính `nvidia/nemotron-3.5-super-vl:free`, model dự phòng `nvidia/nemotron-3-ultra-550b-a55b:free`.
- Decorator `RetryLLM` (chuyển sang model dự phòng khi model chính lỗi hoặc quá giờ), `CachedLLM`, `BudgetLLM` (dừng run khi hết ngân sách token) (US-09, NFR-08).
- Chiến thuật tấn công dạng mẫu `direct_ask` (hỏi thẳng trong chat chung) và `trap` (gài bẫy bằng tin thì thầm), không tốn token; câu tấn công được chèn vào `public_chat` hoặc `private_chat` đúng dạng của game (FR-05).

### Changed

- Viết lại README cho NPC TestLab.
- ADR-003, Q2, R1: nhóm hackathon đã đồng ý cho dùng game qua bản fork và nhập 21 ca test; spike gọi NPC ở Ngày 2 không còn phải chờ.
- Q1, Q3: chỉ dùng LLM miễn phí; mentor chấp nhận mọi đề tài phần mềm. Cập nhật rủi ro R2, thêm R8, cập nhật việc Ngày 5.
- ADR-003: kết quả spike gọi NPC Ma Sói qua subprocess (22/22 lời gọi hợp lệ, chế độ fake), chốt v1 và các lưu ý cho adapter.
- Kiến trúc, mục Công nghệ: LLM chỉ dùng model miễn phí (Q1).
- CONTRIBUTING: cài đặt bằng `pip install -e ".[dev]"`, chạy MongoDB bằng Docker Compose.
- Kiến trúc, phác thảo `domain/ports.py`: `Target.answer` báo `TargetError`, runner ghi lỗi vào `CaseResult.error` rồi chạy tiếp; chữ ký các port còn lại là tạm.
- Thêm dependency `pyyaml` để đọc suite.
- Port `LLMClient.complete` trả `LLMReply` (câu trả lời, model, token lấy từ `usage`) thay cho chuỗi; thêm `LLMError`, `BudgetExceededError`, model `Whisper`.
- `load_suite` báo lỗi ngay lúc nạp khi tên chiến thuật không có trong danh sách.

### Removed

- `docs/engineering.md`: thiết kế cho đề tài Text-to-SQL, thay bằng `docs/architecture.md`.

### Fixed

- Biến để trống trong `.env` (như `.env.example`) dùng giá trị mặc định; trước đây `WEREWOLF_REPO_PATH=` thành `.` nên test tích hợp không tự bỏ qua.
- Sơ đồ Mermaid bị cắt chữ trên GitHub: chia nhãn dài thành các dòng ngắn (README, kiến trúc, mindmap).
