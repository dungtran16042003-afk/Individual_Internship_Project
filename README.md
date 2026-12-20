# Individual Internship Project

Dự án cá nhân trong chương trình thực tập AI: xây dựng một phần mềm ứng dụng AI hoàn chỉnh trong 2 tuần, dùng được trong thực tế và đạt chuẩn chất lượng phần mềm doanh nghiệp.

> **Trạng thái:** 🔍 Giai đoạn nghiên cứu — đã thu hẹp từ 10 xuống 2 đề tài, đang nghiên cứu sâu để chốt.

## Mục lục

1. [Mục tiêu dự án](#1-mục-tiêu-dự-án)
2. [Quá trình chọn đề tài](#2-quá-trình-chọn-đề-tài)
3. [Đề tài A — Text-to-SQL: hỏi dữ liệu bằng tiếng Việt](#3-đề-tài-a--text-to-sql-hỏi-dữ-liệu-bằng-tiếng-việt)
4. [Đề tài B — Phân tích rủi ro hợp đồng](#4-đề-tài-b--phân-tích-rủi-ro-hợp-đồng)
5. [So sánh hai đề tài](#5-so-sánh-hai-đề-tài)
6. [Kỹ thuật phần mềm áp dụng](#6-kỹ-thuật-phần-mềm-áp-dụng)
7. [Lộ trình](#7-lộ-trình)
8. [Cấu trúc repo và tài liệu](#8-cấu-trúc-repo-và-tài-liệu)
9. [Tài liệu tham khảo](#9-tài-liệu-tham-khảo)

---

## 1. Mục tiêu dự án

| Yêu cầu | Cách đáp ứng |
|---|---|
| Ứng dụng AI giải quyết vấn đề thật | Xác định rõ người dùng, pain point, user story trước khi code |
| Đủ phức tạp để thể hiện kỹ năng | Chọn đề tài có thử thách kỹ thuật thật, không chỉ gọi API LLM |
| Hoàn thành trong 2 tuần | Chia MVP và phần mở rộng; MVP phải chạy được trước ngày 5 |
| Chất lượng phần mềm | Clean code, SOLID, design pattern, unit test, CI, Conventional Commits |
| Đo lường được | Có bộ dữ liệu đánh giá và chỉ số định lượng, không đánh giá bằng cảm tính |

## 2. Quá trình chọn đề tài

Áp dụng cách tiếp cận top-down: xác định tiêu chí → liệt kê ứng viên → chấm điểm → nghiên cứu sâu nhóm dẫn đầu.

**Tiêu chí:** độ sâu kỹ thuật · khả thi trong 2 tuần · độ khác biệt · khả năng demo · có dữ liệu để đánh giá.

**Kết quả vòng 1:** 10 đề tài được chấm điểm (chi tiết: [docs/research/01-topic-research.md](docs/research/01-topic-research.md)). Hai đề tài đạt điểm cao nhất được chọn để nghiên cứu sâu:

| | Đề tài | Một câu mô tả |
|---|---|---|
| **A** | Text-to-SQL | Hỏi dữ liệu kinh doanh bằng tiếng Việt, hệ thống tự sinh truy vấn và trả về bảng/biểu đồ |
| **B** | Phân tích rủi ro hợp đồng | Tải hợp đồng lên, hệ thống tách điều khoản, đánh dấu rủi ro và giải thích có trích dẫn |

---

## 3. Đề tài A — Text-to-SQL: hỏi dữ liệu bằng tiếng Việt

### 3.1. Người dùng và pain point

| Người dùng | Tình huống | Pain point |
|---|---|---|
| Quản lý kinh doanh | Cần số liệu doanh thu, khách hàng để ra quyết định | Không biết SQL; mỗi lần cần số liệu phải gửi yêu cầu cho IT và chờ |
| Nhân viên vận hành | Tra cứu đơn hàng, tồn kho hằng ngày | Dashboard có sẵn không trả lời được câu hỏi phát sinh |
| Đội IT / Data | Nhận hàng chục yêu cầu trích xuất số liệu lặp đi lặp lại | Mất thời gian cho việc thủ công thay vì việc có giá trị cao hơn |

### 3.2. User story

- Là **quản lý**, tôi muốn hỏi *"Doanh thu 3 tháng gần nhất theo khu vực?"* và nhận ngay biểu đồ, để không phải chờ IT.
- Là **người dùng**, tôi muốn xem câu truy vấn hệ thống đã chạy và lời giải thích bằng tiếng Việt, để tin được kết quả.
- Là **quản trị viên**, tôi muốn chắc chắn hệ thống **không thể** sửa hoặc xóa dữ liệu, dù người dùng hỏi gì.
- Là **người dùng**, khi câu hỏi mơ hồ, tôi muốn hệ thống hỏi lại thay vì đoán sai.

### 3.3. Phạm vi tính năng

| MVP (bắt buộc) | Mở rộng (nếu còn thời gian) |
|---|---|
| Kết nối database SQLite/PostgreSQL | Hỗ trợ MongoDB (sinh aggregation pipeline) |
| Câu hỏi tiếng Việt → SQL → bảng kết quả | Hội thoại nhiều lượt ("còn tháng trước thì sao?") |
| Tự chọn bảng/cột liên quan (schema linking) | Học từ các truy vấn đã được xác nhận đúng |
| Kiểm tra an toàn: chỉ cho phép truy vấn đọc | Tự chọn loại biểu đồ phù hợp |
| Vòng tự sửa khi truy vấn lỗi | Giao diện quản trị glossary nghiệp vụ |
| Hiển thị SQL kèm giải thích tiếng Việt | Đổi LLM giữa API và model chạy local |
| Bộ đánh giá độ chính xác tự động | |

### 3.4. Sản phẩm tương tự trên thị trường

| Sản phẩm | Cách hoạt động | Điểm mạnh | Hạn chế / khoảng trống |
|---|---|---|---|
| **Vanna** (mã nguồn mở, MIT) | RAG: nạp DDL, tài liệu nghiệp vụ và các câu SQL mẫu vào vector store; khi hỏi, lấy ngữ cảnh liên quan đưa cho LLM sinh SQL. Bản 2.0 chuyển sang kiến trúc agent | Dễ mở rộng LLM và vector DB; dữ liệu database không gửi cho LLM | Thư viện cho developer, không phải sản phẩm hoàn chỉnh cho người dùng nghiệp vụ; không tối ưu cho tiếng Việt |
| **MongoDB Compass** — natural language query | Sinh query và aggregation pipeline từ câu hỏi tự nhiên ngay trong công cụ quản trị MongoDB | Tích hợp sẵn, người dùng xem lại pipeline trước khi chạy | Chỉ cho MongoDB; dành cho developer; prompt và schema được gửi tới Microsoft/OpenAI để xử lý |

**Khoảng trống dự án nhắm tới:**

1. Trải nghiệm cho **người dùng nghiệp vụ** nói tiếng Việt, không phải cho developer.
2. **An toàn theo nhiều lớp** (quyền database chỉ đọc + kiểm tra cú pháp + giới hạn tài nguyên), không chỉ dựa vào prompt.
3. Một giao diện cho **cả SQL và MongoDB** (phần mở rộng).
4. Tùy chọn chạy **LLM local** để dữ liệu nhạy cảm không rời khỏi doanh nghiệp.

### 3.5. Hiện trạng nghiên cứu

| Benchmark | Đặc điểm | Kết quả đáng chú ý |
|---|---|---|
| **Spider 1.0** | Benchmark Text-to-SQL kinh điển, đa database | Các hệ thống dựa trên LLM mạnh đạt trên 90% (agent o1-preview: 91,2%) |
| **BIRD** | Database lớn, dữ liệu "bẩn" gần thực tế; chỉ số chính là Execution Accuracy | Con người đạt **92,96%**; GPT-4 trong bài báo gốc đạt **54,89%** |
| **Spider 2.0** (ICLR 2025) | Quy trình dữ liệu doanh nghiệp thật (BigQuery, Snowflake...) | Agent dựa trên o1-preview chỉ giải được **21,3%**, so với 91,2% trên Spider 1.0 và 73,0% trên BIRD |
| **ViText2SQL** (EMNLP 2020) | Bộ dữ liệu Text-to-SQL tiếng Việt quy mô lớn đầu tiên, dịch từ Spider | Giấy phép chỉ cho nghiên cứu/giáo dục, không được phân phối lại |

**Rút ra cho dự án:** Text-to-SQL trên database đơn giản đã khá tốt, nhưng độ chính xác giảm mạnh khi database phức tạp và gần thực tế. Vì vậy dự án phải (1) **đo độ chính xác** thay vì giả định, (2) có **cơ chế minh bạch** (hiển thị SQL, giải thích) để người dùng tự kiểm chứng, và (3) giới hạn phạm vi ở database cỡ vừa.

### 3.6. Kiến trúc dự kiến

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

### 3.7. Thách thức kỹ thuật và hướng giải quyết

| Thách thức | Vì sao khó | Hướng giải quyết |
|---|---|---|
| **Schema linking** | Database nhiều bảng không đưa hết vào prompt được; lọc bảng thì có nguy cơ bỏ sót bảng cần thiết hoặc làm mất quan hệ khóa ngoại để JOIN | Kết hợp tìm theo embedding và theo từ khóa; luôn giữ lại các bảng nối khóa ngoại với bảng đã chọn; đo recall của bước này riêng |
| **Tự sửa lỗi** | Phản hồi từ việc thực thi chủ yếu bắt được lỗi cú pháp; lỗi ngữ nghĩa (SQL chạy được nhưng sai ý) khó phát hiện hơn | Vòng sửa dựa trên thông báo lỗi; thêm bước kiểm tra kết quả bất thường (rỗng, quá lớn); hiển thị SQL để người dùng xác nhận |
| **Bảo mật** | Người dùng có thể cố ý hoặc vô tình yêu cầu thao tác phá hoại; lộ schema giúp kẻ tấn công tạo truy vấn chính xác hơn | Phòng thủ nhiều lớp: tài khoản database chỉ đọc → phân tích cú pháp, chỉ cho phép SELECT → giới hạn số dòng và thời gian chạy |
| **Tiếng Việt** | Câu hỏi tiếng Việt nhưng tên bảng/cột tiếng Anh, viết tắt | Glossary nghiệp vụ ánh xạ thuật ngữ tiếng Việt ↔ cột; mô tả cột trong ngữ cảnh |
| **Câu hỏi mơ hồ** | "Khách hàng tốt nhất" có thể hiểu theo doanh thu hoặc số đơn | Phát hiện mơ hồ và hỏi lại người dùng |

### 3.8. Dữ liệu và cách đánh giá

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

---

## 4. Đề tài B — Phân tích rủi ro hợp đồng

### 4.1. Người dùng và pain point

| Người dùng | Tình huống | Pain point |
|---|---|---|
| Chủ doanh nghiệp nhỏ | Ký hợp đồng với nhà cung cấp, khách hàng | Không có bộ phận pháp chế; thuê luật sư cho từng hợp đồng tốn kém |
| Freelancer | Nhận hợp đồng dịch vụ từ khách hàng | Không nhận ra điều khoản bất lợi (phạt vi phạm, sở hữu trí tuệ, chấm dứt) |
| Nhân viên mua hàng / hành chính | Xử lý nhiều hợp đồng mẫu mỗi tháng | Rà soát thủ công, dễ bỏ sót thay đổi giữa các phiên bản |

### 4.2. User story

- Là **chủ doanh nghiệp**, tôi muốn tải hợp đồng lên và thấy ngay các điều khoản rủi ro cao, để biết cần đàm phán lại điểm nào.
- Là **người dùng**, tôi muốn mỗi cảnh báo có trích dẫn điều khoản trong hợp đồng và căn cứ pháp luật, để tự kiểm chứng.
- Là **nhân viên mua hàng**, tôi muốn so sánh hai phiên bản hợp đồng, để thấy đối tác đã sửa gì.

### 4.3. Phạm vi tính năng

| MVP (bắt buộc) | Mở rộng (nếu còn thời gian) |
|---|---|
| Đọc hợp đồng PDF (có text) và DOCX | OCR cho PDF dạng ảnh scan |
| Tách hợp đồng thành từng điều khoản | So sánh hai phiên bản hợp đồng |
| Phân loại loại điều khoản (thanh toán, phạt vi phạm, chấm dứt...) | Gợi ý cách viết lại điều khoản |
| Chấm mức rủi ro kèm giải thích | Checklist rủi ro tùy chỉnh theo doanh nghiệp |
| Trích dẫn điều khoản gốc và căn cứ pháp luật | Xuất báo cáo PDF |

### 4.4. Sản phẩm tương tự trên thị trường

| Sản phẩm | Định vị | Hạn chế / khoảng trống |
|---|---|---|
| **Spellbook** | Add-in Word: rà soát, redline, soạn thảo theo playbook tùy chỉnh | Dành cho luật sư; tập trung pháp luật nước ngoài |
| **Kira (Litera)** | Trích xuất điều khoản số lượng lớn, phục vụ due diligence M&A | Dành cho công ty luật lớn; quá nặng cho doanh nghiệp nhỏ |
| **Luminance** | Phát hiện bất thường trong tập tài liệu lớn, hỗ trợ nhiều ngôn ngữ | Phân tích chuyên sâu, vượt nhu cầu rà soát đơn giản |
| **AI Luật** (Việt Nam) | Trợ lý pháp luật, có tính năng rà soát văn bản đối chiếu dự thảo | Tập trung tra cứu và văn bản pháp luật nói chung |

**Khoảng trống dự án nhắm tới:** công cụ rà soát hợp đồng **cho người không chuyên luật** tại Việt Nam — giải thích rủi ro bằng ngôn ngữ dễ hiểu, trích dẫn căn cứ pháp luật Việt Nam, có thể chạy local để bảo mật hợp đồng.

### 4.5. Kiến trúc dự kiến

```
Hợp đồng (PDF/DOCX)
      │
      ▼
Trích xuất văn bản ──► Tách điều khoản ──► Phân loại loại điều khoản
                                                   │
                     ┌─────────────────────────────┘
                     ▼
            Đánh giá rủi ro ◄── Checklist rủi ro + RAG trên văn bản luật
                     │
                     ▼
     Báo cáo: mức rủi ro · giải thích · trích dẫn điều khoản · căn cứ pháp luật
```

### 4.6. Thách thức kỹ thuật và hướng giải quyết

| Thách thức | Hướng giải quyết |
|---|---|
| Cấu trúc hợp đồng không thống nhất (đánh số "Điều", "1.", "a)" lẫn lộn) | Kết hợp luật nhận dạng tiêu đề và LLM để tách điều khoản; test trên nhiều mẫu |
| AI "bịa" căn cứ pháp luật | Bắt buộc trích dẫn từ kho văn bản đã nạp; kiểm tra trích dẫn có tồn tại; hiển thị cảnh báo "chỉ mang tính tham khảo" |
| Hợp đồng chứa thông tin nhạy cảm | Tùy chọn LLM chạy local; không lưu hợp đồng sau khi xử lý |
| Văn bản pháp luật thay đổi | Ghi rõ phiên bản văn bản luật được dùng trong kho tri thức |

### 4.7. Dữ liệu và cách đánh giá

| Nguồn | Vai trò |
|---|---|
| **CUAD** — 510 hợp đồng thương mại, hơn 13.000 nhãn, 41 loại điều khoản do chuyên gia gắn nhãn (CC BY 4.0, tiếng Anh) | Tham khảo cách phân loại điều khoản và quy trình gắn nhãn |
| **Bộ luật Dân sự 2015**, **Luật Thương mại 2005** | Kho tri thức cho RAG, làm căn cứ trích dẫn |
| ~20 hợp đồng mẫu tiếng Việt công khai, tự gắn nhãn | Bộ đánh giá chính |

**Chỉ số:** precision/recall phát hiện điều khoản rủi ro · độ chính xác phân loại điều khoản · tỉ lệ trích dẫn hợp lệ (trích dẫn tồn tại thật trong nguồn).

---

## 5. So sánh hai đề tài

| Tiêu chí | A. Text-to-SQL | B. Rủi ro hợp đồng |
|---|---|---|
| Độ sâu kỹ thuật | ★★★★★ schema linking, tự sửa, bảo mật nhiều lớp | ★★★★☆ xử lý tài liệu, RAG, phân loại |
| Khả thi trong 2 tuần | ★★★★☆ | ★★★☆☆ khâu tách điều khoản tốn công |
| Độ khác biệt | ★★★★☆ | ★★★★★ ít sản phẩm cho người không chuyên luật tại VN |
| Khả năng demo | ★★★★★ hỏi → biểu đồ trong vài giây | ★★★★☆ |
| Dữ liệu đánh giá | ★★★★★ database mẫu có sẵn, kết quả kiểm chứng tự động | ★★★☆☆ phải tự gắn nhãn, cần kiến thức pháp lý |
| Rủi ro | Độ chính xác với câu hỏi phức tạp | Trách nhiệm khi đưa ra nhận định pháp lý |

**Đánh giá sơ bộ:** nghiêng về **Đề tài A** vì kiểm chứng kết quả được tự động và khách quan (so sánh kết quả truy vấn), phù hợp với mục tiêu "đo lường được". Quyết định cuối cùng sẽ được ghi trong [docs/decisions.md](docs/decisions.md).

---

## 6. Kỹ thuật phần mềm áp dụng

Áp dụng cho đề tài được chọn:

| Hạng mục | Cách áp dụng |
|---|---|
| Kiến trúc | Clean Architecture: `domain` → `application` → `infrastructure` → `api` |
| SOLID | Tầng nghiệp vụ phụ thuộc interface (LLM, database), không phụ thuộc thư viện cụ thể |
| Design pattern | Chỉ dùng khi giải quyết vấn đề thật, ghi lý do trong tài liệu (xem bảng dưới) |
| Test | Unit test với LLM giả lập (fake) để test nhanh, ổn định, không tốn chi phí |
| Chất lượng | `ruff` (lint + format), `mypy` (kiểm tra kiểu), `pytest` + coverage |
| CI | GitHub Actions chạy lint, type check, test mỗi lần push |
| Quy trình | Conventional Commits, GitHub Flow — xem [CONTRIBUTING.md](CONTRIBUTING.md) |

**Design pattern dự kiến (đề tài A):**

| Pattern | Vị trí | Lý do |
|---|---|---|
| Strategy | Nhà cung cấp LLM, chiến lược schema linking | Đổi và so sánh các cách làm bằng bộ đánh giá |
| Adapter | Kết nối SQLite / PostgreSQL / MongoDB | Tầng nghiệp vụ dùng một interface chung |
| Chain of Responsibility | Pipeline: linking → sinh → kiểm tra → thực thi | Thêm/bớt bước không sửa code cũ |
| Decorator | Cache, retry, đo chi phí cho lời gọi LLM | Thêm tính năng không sửa class gốc |
| Factory | Tạo provider, connector theo cấu hình | Đổi cấu hình không đổi code |
| Builder | Ghép prompt từ schema, glossary, ví dụ | Prompt nhiều thành phần, dễ đọc và test |

**Công nghệ dự kiến:** Python 3.12, FastAPI, SQLAlchemy, sqlglot (phân tích cú pháp SQL), ChromaDB, LLM qua API hoặc Ollama (local), giao diện Streamlit.

---

## 7. Lộ trình

| Ngày | Nội dung | Trạng thái |
|---|---|---|
| 1–2 | Tìm hiểu yêu cầu, nghiên cứu và chấm điểm đề tài, quy ước làm việc | ✅ |
| 3 | Chốt đề tài, mindmap top-down, kiến trúc chi tiết | 🔄 |
| 4 | Khung dự án, CI, bộ dữ liệu đánh giá | ⏳ |
| 5–6 | MVP: luồng chính chạy được end-to-end + test | ⏳ |
| 7–8 | Cải thiện độ chính xác, đo bằng bộ đánh giá | ⏳ |
| 9 | Tính năng mở rộng, giao diện | ⏳ |
| 10 | Hoàn thiện tài liệu, demo, thuyết trình | ⏳ |

## 8. Cấu trúc repo và tài liệu

```
.
├── README.md                         # Tổng quan dự án (file này)
├── CONTRIBUTING.md                   # Quy ước commit, branch, code style
└── docs/
    ├── decisions.md                  # Nhật ký quyết định kỹ thuật
    └── research/
        └── 01-topic-research.md      # Chấm điểm 10 đề tài ban đầu
```

## 9. Tài liệu tham khảo

**Text-to-SQL**

- BIRD benchmark — [bird-bench.github.io](https://bird-bench.github.io) · [arXiv:2305.03111](https://arxiv.org/abs/2305.03111)
- Spider 2.0 (ICLR 2025) — [spider2-sql.github.io](https://spider2-sql.github.io/) · [arXiv:2411.07763](https://arxiv.org/abs/2411.07763)
- ViText2SQL (Findings of EMNLP 2020) — [aclanthology.org/2020.findings-emnlp.364](https://aclanthology.org/2020.findings-emnlp.364)
- RSL-SQL: Robust Schema Linking — [arXiv:2411.00073](https://arxiv.org/abs/2411.00073)
- LitE-SQL: schema linking và tự sửa lỗi — [arXiv:2510.09014](https://arxiv.org/abs/2510.09014)
- Tấn công suy luận schema trong hệ thống Text-to-SQL — [arXiv:2406.14545](https://arxiv.org/abs/2406.14545)
- Vanna — [pypi.org/project/vanna](https://pypi.org/project/vanna/)
- MongoDB Compass — Query with Natural Language — [mongodb.com/docs](https://www.mongodb.com/docs/compass/query-with-natural-language/)

**Phân tích hợp đồng**

- CUAD — [arXiv:2103.06268](https://arxiv.org/abs/2103.06268) · [Hugging Face](https://huggingface.co/datasets/theatticusproject/cuad)
- So sánh công cụ AI rà soát hợp đồng — [research.aimultiple.com/contract-review-software](https://research.aimultiple.com/contract-review-software)
- AI hỗ trợ rà soát pháp lý tại Việt Nam — [nhandan.vn](https://nhandan.vn/ai-ho-tro-ra-soat-phap-ly-post975081.html)
