# Individual Internship Project

Dự án cá nhân trong chương trình thực tập AI — xây dựng một phần mềm ứng dụng AI hoàn chỉnh trong 2 tuần.

**Tác giả**: Nguyễn Tấn Dũng — Cử nhân AI, Đại học FPT Hà Nội

## Trạng thái

🔍 **Giai đoạn nghiên cứu** — đang đánh giá và chốt đề tài.

## Đề tài đang cân nhắc

Từ 10 đề tài ban đầu, chọn ra 2 đề tài để nghiên cứu sâu (chi tiết: [Nghiên cứu đề tài](docs/research/01-topic-research.md)).

### 1. Text-to-SQL — hỏi dữ liệu kinh doanh bằng tiếng Việt

Người dùng đặt câu hỏi bằng tiếng Việt, hệ thống tự sinh truy vấn, chạy trên database và trả về bảng kết quả hoặc biểu đồ.

- **Người dùng**: quản lý, nhân viên kinh doanh không biết SQL.
- **Pain point**: muốn có số liệu phải nhờ bộ phận IT trích xuất, mất nhiều thời gian chờ.

Hướng nghiên cứu:

- **Sản phẩm tương tự**: các công cụ Text-to-SQL và BI hỏi đáp bằng ngôn ngữ tự nhiên (mã nguồn mở và thương mại) — điểm mạnh, điểm yếu, khoảng trống với tiếng Việt.
- **Kỹ thuật**: chọn đúng bảng liên quan khi database lớn (schema linking), vòng tự sửa khi truy vấn lỗi, kiểm soát an toàn (chỉ cho phép đọc), mở rộng sang MongoDB.
- **Dữ liệu**: database mẫu (Northwind, Chinook); bộ benchmark Spider, BIRD.
- **Đánh giá**: độ chính xác khi thực thi truy vấn trên bộ câu hỏi tiếng Việt tự xây.

### 2. Phân tích rủi ro hợp đồng

Người dùng tải lên hợp đồng (PDF/DOCX), hệ thống tách từng điều khoản, đánh dấu điều khoản rủi ro và giải thích lý do.

- **Người dùng**: chủ doanh nghiệp nhỏ, freelancer.
- **Pain point**: ký hợp đồng không có luật sư rà soát, dễ chịu điều khoản bất lợi.

Hướng nghiên cứu:

- **Sản phẩm tương tự**: các công cụ AI rà soát hợp đồng hiện có — mức hỗ trợ tiếng Việt và pháp luật Việt Nam.
- **Kỹ thuật**: đọc và tách cấu trúc PDF/DOCX, phân loại điều khoản theo mức rủi ro, RAG trên văn bản luật (Bộ luật Dân sự 2015, Luật Thương mại 2005), so sánh hai phiên bản hợp đồng.
- **Dữ liệu**: mẫu hợp đồng công khai; bộ dữ liệu CUAD (tiếng Anh) để tham khảo cách gắn nhãn.
- **Đánh giá**: độ chính xác phát hiện điều khoản rủi ro trên bộ hợp đồng tự gắn nhãn.

### Tiêu chí chốt đề tài

Sau khi nghiên cứu, chọn đề tài dựa trên: độ sâu kỹ thuật, khả năng hoàn thành MVP trong 2 tuần, mức độ khác biệt so với sản phẩm hiện có, và khả năng có dữ liệu để đánh giá.

## Lộ trình

| Giai đoạn | Nội dung | Trạng thái |
|---|---|---|
| Nghiên cứu | Đánh giá đề tài, nghiên cứu sản phẩm tương tự, mindmap | 🔄 Đang làm |
| Thiết kế | Người dùng, pain point, tính năng MVP, kiến trúc | ⏳ |
| Phát triển MVP | Tính năng cốt lõi kèm test | ⏳ |
| Hoàn thiện | Tính năng mở rộng, đánh giá, tài liệu, demo | ⏳ |

## Tài liệu

- [Quy ước làm việc](CONTRIBUTING.md) — commit, branch, code style
- [Nghiên cứu đề tài](docs/research/01-topic-research.md)
- [Nhật ký quyết định](docs/decisions.md)
