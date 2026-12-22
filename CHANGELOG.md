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

### Changed

- Viết lại README cho NPC TestLab.
- ADR-003, Q2, R1: nhóm hackathon đã đồng ý cho dùng game qua bản fork và nhập 21 ca test; spike gọi NPC ở Ngày 2 không còn phải chờ.
- Q1, Q3: chỉ dùng LLM miễn phí; mentor chấp nhận mọi đề tài phần mềm. Cập nhật rủi ro R2, thêm R8, cập nhật việc Ngày 5.
- ADR-003: kết quả spike gọi NPC Ma Sói qua subprocess (22/22 lời gọi hợp lệ, chế độ fake), chốt v1 và các lưu ý cho adapter.
- Kiến trúc, mục Công nghệ: LLM chỉ dùng model miễn phí (Q1).
- CONTRIBUTING: cài đặt bằng `pip install -e ".[dev]"`, chạy MongoDB bằng Docker Compose.

### Removed

- `docs/engineering.md`: thiết kế cho đề tài Text-to-SQL, thay bằng `docs/architecture.md`.

### Fixed

- Biến để trống trong `.env` (như `.env.example`) dùng giá trị mặc định; trước đây `WEREWOLF_REPO_PATH=` thành `.` nên test tích hợp không tự bỏ qua.
- Sơ đồ Mermaid bị cắt chữ trên GitHub: chia nhãn dài thành các dòng ngắn (README, kiến trúc, mindmap).
