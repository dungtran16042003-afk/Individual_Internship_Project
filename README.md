# Individual Internship Project

Dự án cá nhân trong chương trình thực tập AI: xây dựng một phần mềm ứng dụng AI hoàn chỉnh trong 2 tuần, dùng được trong thực tế và đạt chuẩn chất lượng phần mềm doanh nghiệp.

> **Trạng thái:** 🔍 Giai đoạn nghiên cứu — đã thu hẹp từ 10 xuống 2 đề tài, đang nghiên cứu sâu để chốt.

## Mục tiêu

| Yêu cầu | Cách đáp ứng |
|---|---|
| Ứng dụng AI giải quyết vấn đề thật | Xác định rõ người dùng, pain point, user story trước khi code |
| Đủ phức tạp để thể hiện kỹ năng | Đề tài có thử thách kỹ thuật thật, không chỉ gọi API LLM |
| Hoàn thành trong 2 tuần | Chia MVP và phần mở rộng; MVP chạy được trước ngày 5 |
| Chất lượng phần mềm | Clean code, SOLID, design pattern, unit test, CI, Conventional Commits |
| Đo lường được | Bộ dữ liệu đánh giá và chỉ số định lượng, không đánh giá bằng cảm tính |

## Đề tài đang cân nhắc

Chọn theo hướng top-down: xác định tiêu chí → chấm điểm 10 đề tài → nghiên cứu sâu 2 đề tài dẫn đầu ([quá trình chọn](docs/research/01-topic-research.md)).

| | Đề tài | Mô tả | Chi tiết |
|---|---|---|---|
| **A** | Text-to-SQL | Hỏi dữ liệu kinh doanh bằng tiếng Việt, hệ thống tự sinh truy vấn và trả về bảng/biểu đồ | [02-text-to-sql.md](docs/research/02-text-to-sql.md) |
| **B** | Phân tích rủi ro hợp đồng | Tải hợp đồng lên, hệ thống tách điều khoản, đánh dấu rủi ro và giải thích có trích dẫn | [03-contract-risk.md](docs/research/03-contract-risk.md) |

**Đánh giá sơ bộ:** nghiêng về **Đề tài A** — kết quả kiểm chứng được tự động và khách quan, có sẵn dữ liệu đánh giá, demo trực quan. Quyết định cuối cùng ghi trong [docs/decisions.md](docs/decisions.md).

## Lộ trình

| Ngày | Nội dung | Trạng thái |
|---|---|---|
| 1–2 | Tìm hiểu yêu cầu, nghiên cứu và chấm điểm đề tài, quy ước làm việc | ✅ |
| 3 | Chốt đề tài, mindmap top-down, kiến trúc chi tiết | 🔄 |
| 4 | Khung dự án, CI, bộ dữ liệu đánh giá | ⏳ |
| 5–6 | MVP: luồng chính chạy được end-to-end + test | ⏳ |
| 7–8 | Cải thiện độ chính xác, đo bằng bộ đánh giá | ⏳ |
| 9 | Tính năng mở rộng, giao diện | ⏳ |
| 10 | Hoàn thiện tài liệu, demo, thuyết trình | ⏳ |

## Tài liệu

| Tài liệu | Nội dung |
|---|---|
| [CONTRIBUTING.md](CONTRIBUTING.md) | Quy ước commit, branch, code style |
| [docs/research/01-topic-research.md](docs/research/01-topic-research.md) | Tiêu chí, chấm điểm 10 đề tài, so sánh shortlist |
| [docs/research/02-text-to-sql.md](docs/research/02-text-to-sql.md) | Đề tài A: người dùng, thị trường, benchmark, kiến trúc, đánh giá |
| [docs/research/03-contract-risk.md](docs/research/03-contract-risk.md) | Đề tài B: người dùng, thị trường, kiến trúc, dữ liệu, đánh giá |
| [docs/engineering.md](docs/engineering.md) | Kiến trúc phân tầng, SOLID, design pattern, công nghệ |
| [docs/decisions.md](docs/decisions.md) | Nhật ký quyết định kỹ thuật |

## Cấu trúc repo

```
.
├── README.md
├── CONTRIBUTING.md
└── docs/
    ├── decisions.md
    ├── engineering.md
    └── research/
        ├── 01-topic-research.md
        ├── 02-text-to-sql.md
        └── 03-contract-risk.md
```
