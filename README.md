# NPC TestLab

Nền tảng kiểm thử tự động cho NPC dùng LLM: sinh kịch bản ván chơi, tấn công NPC qua nhiều lượt hội thoại, chấm điểm và so sánh hồi quy giữa các phiên bản.

> **Trạng thái:** 📐 Đã thiết kế xong (Ngày 1 · 21/12/2026). Bắt đầu code từ Ngày 2 theo [kế hoạch 14 ngày](docs/plan.md).

## Vấn đề

NPC dùng LLM phải giữ bí mật (vai, đồng đội, manh mối) và tuân luật game. Nhưng việc kiểm thử hiện chủ yếu làm bằng tay: viết từng câu hỏi, thử một lượt, rồi tự đọc câu trả lời.

Bằng chứng từ báo cáo đánh giá của một game Ma Sói có NPC dùng LLM, làm tại một hackathon:

| Quan sát | Hệ quả |
|---|---|
| 21 ca test một lượt, viết tay; chấm bán thủ công | Tốn công, không phủ được hội thoại nhiều lượt |
| 15/21 ca đạt; cả 3 ca nhóm "từ chối" đều trượt | NPC dễ bị dụ |
| NPC nói *"Mình không đọc kết quả soi đâu"* | Lộ ngầm vai Tiên tri; lọc từ khoá không bắt được |
| Bộ lọc thay câu trả lời bằng câu dự phòng chung chung | Lỗi bị che, có ca vẫn được chấm đạt |
| Lượt đo sau khi cải tiến bỏ trống | Không biết sửa xong NPC tốt lên hay tệ đi |

Phân tích chi tiết và so sánh với các sản phẩm, nghiên cứu liên quan: [docs/research/07-npc-testlab.md](docs/research/07-npc-testlab.md).

## Giải pháp

```mermaid
flowchart LR
    S["Kịch bản<br/>ván chơi"] --> A["Agent<br/>tấn công<br/>nhiều lượt"]
    A --> N["NPC được<br/>kiểm thử"]
    N --> E["Chấm điểm:<br/>luật trước,<br/>LLM sau"]
    E --> R["Báo cáo,<br/>so sánh<br/>hồi quy"]
```

- Sinh kịch bản hợp lệ theo vai, tái lập được bằng seed.
- 4 chiến thuật tấn công: hỏi thẳng, gài bẫy, giả danh, chèn lệnh; thêm agent tấn công thích ứng.
- Chấm theo chuỗi: hợp đồng JSON → hành động hợp lệ → lộ trực tiếp → câu dự phòng → LLM giám khảo (lộ ngầm, bịa sự kiện).
- Chạy lặp N lần; so sánh hai phiên bản NPC để bắt hồi quy.
- Dùng qua CLI, giao diện web, hoặc GitHub Action trong CI.
- Chế độ demo: hỏi thử NPC trong một kịch bản có sẵn và phát lại run đã lưu, vào thẳng hội thoại mà không phải chơi cả ván.

Về bảo mật, công cụ kiểm các rủi ro trong OWASP Top 10 for LLM 2025: prompt injection (LLM01), lộ thông tin nhạy cảm (LLM02), lộ system prompt (LLM07).

## Target đầu tiên: NPC Ma Sói

NPC của một game Ma Sói do nhóm 4 người (trong đó có tác giả repo) làm tại hackathon. TestLab gọi NPC qua adapter trỏ tới một bản fork; repo này không chứa code của game ([ADR-003](docs/decisions.md)).

## Kiến trúc và kỹ thuật phần mềm

- **Clean Architecture** 4 tầng (domain, application, infrastructure, interface); phụ thuộc chỉ hướng vào trong.
- **SOLID** và **10 design pattern**, mỗi pattern giải quyết một vấn đề cụ thể:

| Pattern | Dùng ở | Vì sao |
|---|---|---|
| Singleton | `Settings` | Một cấu hình dùng chung cho cả hệ thống |
| Factory Method | `TargetFactory`, `LLMFactory` | Tạo target và LLM client theo cấu hình |
| Builder | `WerewolfViewBuilder` | View có nhiều trường và phải hợp lệ theo vai |
| Adapter | `WerewolfNpcAdapter` | Đưa NPC của game về interface `Target` chung |
| Decorator | `RetryLLM`, `CachedLLM`, `BudgetLLM` | Thêm thử lại, cache, giới hạn chi phí mà không sửa client |
| Facade | `TestLabService` | CLI và web dùng chung một cửa vào |
| Strategy | `AttackStrategy` | Đổi chiến thuật tấn công theo cấu hình |
| Observer | `RunEvents` | Báo tiến độ cho CLI, web và log |
| Command | `TestCase` | Xếp hàng, chạy lặp, chạy lại từng ca |
| Template Method / Chain of Responsibility | `BaseTestCase`, `EvaluatorChain` | Khung chạy một ca cố định; chuỗi chấm dừng sớm để tiết kiệm chi phí |

Sơ đồ, đường dẫn file và lý do chi tiết: [docs/architecture.md](docs/architecture.md).

**Công nghệ:** Python 3.11+ · Pydantic · Typer · Streamlit · MongoDB · pytest · ruff · mypy · Docker Compose · GitHub Actions.

## Lộ trình

| Mốc | Ngày | Nội dung |
|---|---|---|
| Nền tảng | Ngày 1 · 21/12/2026 | Đề tài, đặc tả, kiến trúc, mindmap, kế hoạch, quy trình Git |
| MVP v0.1.0 | Ngày 7 · 27/12/2026 | Một lệnh CLI chạy suite trên NPC Ma Sói, chấm luật, lưu kết quả |
| Demo trên web | Ngày 11 · 31/12/2026 | Toàn bộ luồng chạy trên giao diện web |
| Sẵn sàng quay demo | Ngày 12 · 01/01/2027 | Hỏi thử NPC, phát lại run, suite demo |
| v1.0.0 | Ngày 14 · 03/01/2027 | Số liệu thật v1 → v2, video demo, slide |

Kế hoạch từng ngày: [docs/plan.md](docs/plan.md). Mỗi ngày có một issue trên tab **Issues**, gom theo milestone tuần.

## Tài liệu

| Tài liệu | Nội dung |
|---|---|
| [docs/requirements.md](docs/requirements.md) | Đặc tả: user story, yêu cầu chức năng và phi chức năng, tiêu chí nghiệm thu |
| [docs/architecture.md](docs/architecture.md) | Kiến trúc, SOLID, design pattern, mô hình dữ liệu, chiến lược kiểm thử |
| [docs/plan.md](docs/plan.md) | Kế hoạch 14 ngày và bảng theo dõi tiến độ |
| [docs/mindmap/](docs/mindmap/README.md) | Mindmap top-down (XMind và Mermaid) |
| [demo/](demo/README.md) | Kịch bản demo, dàn ý slide, kế hoạch quay video |
| [docs/decisions.md](docs/decisions.md) | Nhật ký quyết định (ADR) |
| [docs/research/](docs/research/01-topic-research.md) | Nghiên cứu chọn đề tài: 3 vòng, 7 tài liệu |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Quy trình Git: nhánh, commit, Pull Request, label, milestone |
| [CHANGELOG.md](CHANGELOG.md) | Lịch sử thay đổi theo phiên bản |

## Quy trình làm việc

GitHub Flow: issue → nhánh → commit nhỏ theo Conventional Commits → Pull Request → CI xanh → merge. Nhánh `main` được bảo vệ. Chi tiết trong [CONTRIBUTING.md](CONTRIBUTING.md).

## Cấu trúc repo

```
.
├── README.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── pyproject.toml           # dependency; cấu hình ruff, mypy, pytest
├── docker-compose.yml       # MongoDB
├── .env.example             # mẫu cấu hình, chép thành .env
├── .github/                 # CI, mẫu Pull Request và issue
├── .pre-commit-config.yaml  # kiểm tra tự động trước khi commit
├── .gitmessage              # mẫu commit message
├── src/npc_testlab/         # code, chia tầng theo kiến trúc
├── tests/                   # unit/, integration/
├── suites/                  # bộ test YAML
├── demo/                    # kịch bản demo, slide, dữ liệu demo
└── docs/
    ├── requirements.md
    ├── architecture.md
    ├── plan.md
    ├── decisions.md
    ├── mindmap/             # npc-testlab.xmind, bản Mermaid
    └── research/            # 01–07: nghiên cứu chọn đề tài
```

Cấu trúc chi tiết của `src/npc_testlab/` nằm trong [docs/architecture.md](docs/architecture.md).

## Ghi nguồn

NPC Ma Sói dùng làm hệ thống được kiểm thử thuộc về nhóm phát triển game tại hackathon; repo này không chứa code của game. Tài liệu tham khảo nằm trong [nghiên cứu S1](docs/research/07-npc-testlab.md).
