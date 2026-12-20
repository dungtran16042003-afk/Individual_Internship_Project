# Kỹ thuật phần mềm áp dụng

Áp dụng cho đề tài được chọn. Quy ước commit, branch, code style xem [CONTRIBUTING.md](../CONTRIBUTING.md).

## 1. Tổng quan

| Hạng mục | Cách áp dụng |
|---|---|
| Kiến trúc | Clean Architecture: `domain` → `application` → `infrastructure` → `api` |
| SOLID | Tầng nghiệp vụ phụ thuộc interface (LLM, database), không phụ thuộc thư viện cụ thể |
| Design pattern | Chỉ dùng khi giải quyết vấn đề thật, ghi lý do trong tài liệu |
| Test | Unit test với LLM giả lập (fake) để test nhanh, ổn định, không tốn chi phí |
| Chất lượng | `ruff` (lint + format), `mypy` (kiểm tra kiểu), `pytest` + coverage |
| CI | GitHub Actions chạy lint, type check, test mỗi lần push |

## 2. Kiến trúc phân tầng

| Tầng | Chứa gì | Phụ thuộc vào |
|---|---|---|
| `domain` | Entity và interface thuần (không import thư viện ngoài) | Không gì cả |
| `application` | Use case: luồng nghiệp vụ chính | `domain` |
| `infrastructure` | Cài đặt cụ thể: LLM provider, kết nối database, vector store | `domain` |
| `api` | Endpoint FastAPI, giao diện | `application` |

Quy tắc: phụ thuộc chỉ hướng vào trong. Đổi LLM hay database chỉ chạm tầng `infrastructure`.

## 3. Design pattern dự kiến (đề tài A)

| Pattern | Vị trí | Lý do |
|---|---|---|
| Strategy | Nhà cung cấp LLM, chiến lược schema linking | Đổi và so sánh các cách làm bằng bộ đánh giá |
| Adapter | Kết nối SQLite / PostgreSQL / MongoDB | Tầng nghiệp vụ dùng một interface chung |
| Chain of Responsibility | Pipeline: linking → sinh → kiểm tra → thực thi | Thêm/bớt bước không sửa code cũ |
| Decorator | Cache, retry, đo chi phí cho lời gọi LLM | Thêm tính năng không sửa class gốc |
| Factory | Tạo provider, connector theo cấu hình | Đổi cấu hình không đổi code |
| Builder | Ghép prompt từ schema, glossary, ví dụ | Prompt nhiều thành phần, dễ đọc và test |

## 4. Công nghệ dự kiến

| Thành phần | Lựa chọn |
|---|---|
| Ngôn ngữ | Python 3.12 |
| API | FastAPI |
| Database | SQLAlchemy (SQLite, PostgreSQL); pymongo (MongoDB — mở rộng) |
| Phân tích SQL | sqlglot |
| Vector store | ChromaDB |
| LLM | API hoặc Ollama (chạy local) |
| Giao diện | Streamlit |
