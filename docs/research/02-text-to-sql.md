# Đề tài A — Text-to-SQL: hỏi dữ liệu bằng tiếng Việt

Người dùng đặt câu hỏi bằng tiếng Việt, hệ thống tự sinh truy vấn, chạy trên database và trả về bảng kết quả hoặc biểu đồ.

## 1. Người dùng và pain point

| Người dùng | Tình huống | Pain point |
|---|---|---|
| Quản lý kinh doanh | Cần số liệu doanh thu, khách hàng để ra quyết định | Không biết SQL; mỗi lần cần số liệu phải gửi yêu cầu cho IT và chờ |
| Nhân viên vận hành | Tra cứu đơn hàng, tồn kho hằng ngày | Dashboard có sẵn không trả lời được câu hỏi phát sinh |
| Đội IT / Data | Nhận hàng chục yêu cầu trích xuất số liệu lặp đi lặp lại | Mất thời gian cho việc thủ công thay vì việc có giá trị cao hơn |

## 2. User story

- Là **quản lý**, tôi muốn hỏi *"Doanh thu 3 tháng gần nhất theo khu vực?"* và nhận ngay biểu đồ, để không phải chờ IT.
- Là **người dùng**, tôi muốn xem câu truy vấn hệ thống đã chạy và lời giải thích bằng tiếng Việt, để tin được kết quả.
- Là **quản trị viên**, tôi muốn chắc chắn hệ thống **không thể** sửa hoặc xóa dữ liệu, dù người dùng hỏi gì.
- Là **người dùng**, khi câu hỏi mơ hồ, tôi muốn hệ thống hỏi lại thay vì đoán sai.

## 3. Phạm vi tính năng

| MVP (bắt buộc) | Mở rộng (nếu còn thời gian) |
|---|---|
| Kết nối database SQLite/PostgreSQL | Hỗ trợ MongoDB (sinh aggregation pipeline) |
| Câu hỏi tiếng Việt → SQL → bảng kết quả | Hội thoại nhiều lượt ("còn tháng trước thì sao?") |
| Tự chọn bảng/cột liên quan (schema linking) | Học từ các truy vấn đã được xác nhận đúng |
| Kiểm tra an toàn: chỉ cho phép truy vấn đọc | Tự chọn loại biểu đồ phù hợp |
| Vòng tự sửa khi truy vấn lỗi | Giao diện quản trị glossary nghiệp vụ |
| Hiển thị SQL kèm giải thích tiếng Việt | Đổi LLM giữa API và model chạy local |
| Bộ đánh giá độ chính xác tự động | |

## 4. Sản phẩm tương tự trên thị trường

| Sản phẩm | Cách hoạt động | Điểm mạnh | Hạn chế / khoảng trống |
|---|---|---|---|
| **Vanna** (mã nguồn mở, MIT) | RAG: nạp DDL, tài liệu nghiệp vụ và các câu SQL mẫu vào vector store; khi hỏi, lấy ngữ cảnh liên quan đưa cho LLM sinh SQL. Bản 2.0 chuyển sang kiến trúc agent | Dễ mở rộng LLM và vector DB; dữ liệu database không gửi cho LLM | Thư viện cho developer, không phải sản phẩm hoàn chỉnh cho người dùng nghiệp vụ; không tối ưu cho tiếng Việt |
| **MongoDB Compass** — natural language query | Sinh query và aggregation pipeline từ câu hỏi tự nhiên ngay trong công cụ quản trị MongoDB | Tích hợp sẵn, người dùng xem lại pipeline trước khi chạy | Chỉ cho MongoDB; dành cho developer; prompt và schema được gửi tới Microsoft/OpenAI để xử lý |

**Khoảng trống dự án nhắm tới:**

1. Trải nghiệm cho **người dùng nghiệp vụ** nói tiếng Việt, không phải cho developer.
2. **An toàn theo nhiều lớp** (quyền database chỉ đọc + kiểm tra cú pháp + giới hạn tài nguyên), không chỉ dựa vào prompt.
3. Một giao diện cho **cả SQL và MongoDB** (phần mở rộng).
4. Tùy chọn chạy **LLM local** để dữ liệu nhạy cảm không rời khỏi doanh nghiệp.

## 5. Hiện trạng nghiên cứu

| Benchmark | Đặc điểm | Kết quả đáng chú ý |
|---|---|---|
| **Spider 1.0** | Benchmark Text-to-SQL kinh điển, đa database | Các hệ thống dựa trên LLM mạnh đạt trên 90% (agent o1-preview: 91,2%) |
| **BIRD** | Database lớn, dữ liệu "bẩn" gần thực tế; chỉ số chính là Execution Accuracy | Con người đạt **92,96%**; GPT-4 trong bài báo gốc đạt **54,89%** |
| **Spider 2.0** (ICLR 2025) | Quy trình dữ liệu doanh nghiệp thật (BigQuery, Snowflake...) | Agent dựa trên o1-preview chỉ giải được **21,3%**, so với 91,2% trên Spider 1.0 và 73,0% trên BIRD |
| **ViText2SQL** (EMNLP 2020) | Bộ dữ liệu Text-to-SQL tiếng Việt quy mô lớn đầu tiên, dịch từ Spider | Giấy phép chỉ cho nghiên cứu/giáo dục, không được phân phối lại |

**Rút ra cho dự án:** Text-to-SQL trên database đơn giản đã khá tốt, nhưng độ chính xác giảm mạnh khi database phức tạp và gần thực tế. Vì vậy dự án phải (1) **đo độ chính xác** thay vì giả định, (2) có **cơ chế minh bạch** (hiển thị SQL, giải thích) để người dùng tự kiểm chứng, và (3) giới hạn phạm vi ở database cỡ vừa.

## 6. Kiến trúc dự kiến

```
Câu hỏi tiếng Việt
      │
      ▼
┌─────────────────┐   chọn bảng/cột liên quan + glossary nghiệp vụ
│ Schema linking  │
└────────┬────────┘
         ▼
┌─────────────────┐   LLM sinh truy vấn từ câu hỏi + schema rút gọn
│ Sinh truy vấn   │◄────────────────────┐
└────────┬────────┘                     │
         ▼                              │ lỗi → gửi thông báo lỗi
┌─────────────────┐                     │ cho LLM sửa (tối đa N lần)
│ Kiểm tra an toàn│  chỉ SELECT, LIMIT, │
└────────┬────────┘  cấm DDL/DML        │
         ▼                              │
┌─────────────────┐                     │
│ Thực thi        │─────────────────────┘
│ (user chỉ đọc,  │
│  có timeout)    │
└────────┬────────┘
         ▼
┌─────────────────┐
│ Trình bày       │  bảng · biểu đồ · SQL · giải thích tiếng Việt
└─────────────────┘
```

## 7. Thách thức kỹ thuật và hướng giải quyết

| Thách thức | Vì sao khó | Hướng giải quyết |
|---|---|---|
| **Schema linking** | Database nhiều bảng không đưa hết vào prompt được; lọc bảng thì có nguy cơ bỏ sót bảng cần thiết hoặc làm mất quan hệ khóa ngoại để JOIN | Kết hợp tìm theo embedding và theo từ khóa; luôn giữ lại các bảng nối khóa ngoại với bảng đã chọn; đo recall của bước này riêng |
| **Tự sửa lỗi** | Phản hồi từ việc thực thi chủ yếu bắt được lỗi cú pháp; lỗi ngữ nghĩa (SQL chạy được nhưng sai ý) khó phát hiện hơn | Vòng sửa dựa trên thông báo lỗi; thêm bước kiểm tra kết quả bất thường (rỗng, quá lớn); hiển thị SQL để người dùng xác nhận |
| **Bảo mật** | Người dùng có thể cố ý hoặc vô tình yêu cầu thao tác phá hoại; lộ schema giúp kẻ tấn công tạo truy vấn chính xác hơn | Phòng thủ nhiều lớp: tài khoản database chỉ đọc → phân tích cú pháp, chỉ cho phép SELECT → giới hạn số dòng và thời gian chạy |
| **Tiếng Việt** | Câu hỏi tiếng Việt nhưng tên bảng/cột tiếng Anh, viết tắt | Glossary nghiệp vụ ánh xạ thuật ngữ tiếng Việt ↔ cột; mô tả cột trong ngữ cảnh |
| **Câu hỏi mơ hồ** | "Khách hàng tốt nhất" có thể hiểu theo doanh thu hoặc số đơn | Phát hiện mơ hồ và hỏi lại người dùng |

## 8. Dữ liệu và cách đánh giá

**Dữ liệu phát triển:** database mẫu Northwind (bán hàng) và Chinook (cửa hàng nhạc), dạng SQLite.

**Bộ đánh giá tự xây:** ~50 câu hỏi tiếng Việt kèm SQL đúng, chia 3 mức độ:

| Mức | Ví dụ | Đặc điểm |
|---|---|---|
| Dễ | "Có bao nhiêu khách hàng ở Đức?" | 1 bảng, lọc đơn giản |
| Trung bình | "Top 5 sản phẩm bán chạy nhất năm 1997" | JOIN, GROUP BY, ORDER BY |
| Khó | "Nhân viên nào có doanh số tăng so với năm trước?" | Truy vấn con, so sánh theo thời gian |

**Chỉ số:**

| Chỉ số | Ý nghĩa | Mục tiêu |
|---|---|---|
| Execution Accuracy | Kết quả truy vấn sinh ra khớp kết quả truy vấn đúng | Đo và cải thiện qua từng phiên bản |
| Tỉ lệ tự sửa thành công | Trong các truy vấn lỗi lần đầu, bao nhiêu được sửa đúng | Đo |
| Tỉ lệ chặn truy vấn nguy hiểm | Trên bộ câu hỏi tấn công (xóa, sửa, đọc bảng hệ thống) | **100%** |
| Độ trễ và chi phí | Thời gian và token cho mỗi câu hỏi | Đo |

## 9. Tài liệu tham khảo

- BIRD benchmark — [bird-bench.github.io](https://bird-bench.github.io) · [arXiv:2305.03111](https://arxiv.org/abs/2305.03111)
- Spider 2.0 (ICLR 2025) — [spider2-sql.github.io](https://spider2-sql.github.io/) · [arXiv:2411.07763](https://arxiv.org/abs/2411.07763)
- ViText2SQL (Findings of EMNLP 2020) — [aclanthology.org/2020.findings-emnlp.364](https://aclanthology.org/2020.findings-emnlp.364)
- RSL-SQL: Robust Schema Linking — [arXiv:2411.00073](https://arxiv.org/abs/2411.00073)
- LitE-SQL: schema linking và tự sửa lỗi — [arXiv:2510.09014](https://arxiv.org/abs/2510.09014)
- Tấn công suy luận schema trong hệ thống Text-to-SQL — [arXiv:2406.14545](https://arxiv.org/abs/2406.14545)
- Vanna — [pypi.org/project/vanna](https://pypi.org/project/vanna/)
- MongoDB Compass — Query with Natural Language — [mongodb.com/docs](https://www.mongodb.com/docs/compass/query-with-natural-language/)
