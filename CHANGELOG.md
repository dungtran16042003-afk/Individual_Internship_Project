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

### Changed

- Viết lại README cho NPC TestLab.
- ADR-003, Q2, R1: nhóm hackathon đã đồng ý cho dùng game qua bản fork và nhập 21 ca test; spike gọi NPC ở Ngày 2 không còn phải chờ.
- Q1, Q3: chỉ dùng LLM miễn phí; mentor chấp nhận mọi đề tài phần mềm. Cập nhật rủi ro R2, thêm R8, cập nhật việc Ngày 5.

### Removed

- `docs/engineering.md`: thiết kế cho đề tài Text-to-SQL, thay bằng `docs/architecture.md`.

### Fixed

- Sơ đồ Mermaid bị cắt chữ trên GitHub: chia nhãn dài thành các dòng ngắn (README, kiến trúc, mindmap).
