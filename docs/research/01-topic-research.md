# Nghiên cứu và lựa chọn đề tài

## Yêu cầu đề tài

- Phần mềm ứng dụng AI, dùng được thực tế, có người dùng và pain point rõ ràng.
- Đủ phức tạp để thể hiện kỹ năng kỹ thuật.
- Hoàn thành trong 2 tuần.
- Có chỗ để áp dụng clean code, SOLID và design pattern một cách tự nhiên.

## Tiêu chí đánh giá

1. **Độ sâu kỹ thuật**: có thử thách kỹ thuật thật, không chỉ gọi API.
2. **Khả thi**: làm xong MVP trong 2 tuần.
3. **Độc đáo**: không trùng các đề tài phổ biến.
4. **Khả năng demo**: thể hiện được giá trị trong vài phút.

## 10 đề tài đã xem xét

| # | Đề tài | Người dùng và pain point | Kỹ thuật chính | Đánh giá |
|---|---|---|---|---|
| 1 | Text-to-SQL: hỏi dữ liệu bằng tiếng Việt | Quản lý, nhân viên kinh doanh không biết SQL, phải chờ IT trích xuất số liệu | LLM sinh truy vấn, tự sửa lỗi, chặn lệnh nguy hiểm, tự vẽ biểu đồ, đánh giá độ chính xác | ★★★★★ |
| 2 | Phân tích rủi ro hợp đồng | Doanh nghiệp nhỏ, freelancer ký hợp đồng không có luật sư | Đọc PDF/DOCX, tách điều khoản, chấm rủi ro, so sánh phiên bản, RAG trên văn bản luật | ★★★★★ |
| 3 | Tự động nhập hóa đơn | Kế toán nhập tay hàng trăm hóa đơn mỗi tháng | OCR, bóc tách dữ liệu có cấu trúc, kiểm tra hợp lệ, màn hình duyệt lại | ★★★★☆ |
| 4 | Phân loại ticket hỗ trợ khách hàng | Đội CSKH quá tải, ticket chuyển sai bộ phận | Phân loại, mức ưu tiên, RAG soạn câu trả lời, cảnh báo trễ hạn | ★★★★☆ |
| 5 | Dự báo tồn kho cửa hàng nhỏ | Chủ shop nhập hàng theo cảm tính | Dự báo chuỗi thời gian, phát hiện bất thường, LLM giải thích | ★★★★☆ |
| 6 | Lọc CV theo mô tả công việc | HR đọc thủ công hàng trăm CV | Đọc CV, so khớp embedding, chấm điểm có giải thích | ★★★☆☆ |
| 7 | Biên bản họp từ ghi âm | Không ai muốn ghi biên bản, việc sau họp bị quên | Speech-to-text, nhận diện người nói, tóm tắt | ★★★☆☆ |
| 8 | Theo dõi đánh giá sản phẩm TMĐT | Shop không đọc xuể review | Phân tích cảm xúc theo khía cạnh, dashboard xu hướng | ★★★☆☆ |
| 9 | Tạo câu hỏi ôn tập từ tài liệu | Nhân viên mới học tài liệu nội bộ, nhanh quên | Sinh câu hỏi, lặp lại ngắt quãng, chấm tự luận | ★★★☆☆ |
| 10 | Quản lý chi tiêu từ sao kê | Cá nhân không biết tiền tiêu vào đâu | Phân loại giao dịch, phát hiện bất thường | ★★☆☆☆ |

Năm đề tài dẫn đầu (1–5) được đưa vào vòng 2 để nghiên cứu sâu. Các đề tài 6–10 bị loại vì phổ biến, khó lấy dữ liệu, hoặc chưa đủ độ sâu kỹ thuật.

## Vòng 2: nghiên cứu sâu 5 đề tài

| | Đề tài | Tài liệu nghiên cứu |
|---|---|---|
| A | Text-to-SQL: hỏi dữ liệu bằng tiếng Việt | [02-text-to-sql.md](02-text-to-sql.md) |
| B | Phân tích rủi ro hợp đồng | [03-contract-risk.md](03-contract-risk.md) |
| C | Số hóa chứng từ chi phí | [04-expense-documents.md](04-expense-documents.md) |
| D | Phân loại và điều phối ticket CSKH | [05-ticket-triage.md](05-ticket-triage.md) |
| E | Dự báo nhu cầu và gợi ý nhập hàng | [06-demand-forecast.md](06-demand-forecast.md) |

Mỗi tài liệu gồm: người dùng và pain point, user story, phạm vi MVP, sản phẩm tương tự, hiện trạng nghiên cứu và dữ liệu, kiến trúc dự kiến, thách thức kỹ thuật, cách đánh giá, thí nghiệm kiểm chứng đầu tiên.

### Điều chỉnh sau nghiên cứu

- **Đề tài 3 (tự động nhập hóa đơn) → C (số hóa chứng từ chi phí):** hóa đơn điện tử dạng XML bắt buộc từ 01/07/2022, nên OCR hóa đơn VAT ít giá trị. Trọng tâm chuyển sang chứng từ dạng ảnh (biên lai, hóa đơn bán lẻ) kết hợp đọc XML.

### Ma trận đánh giá có trọng số

Thang điểm 1–5 cho mỗi tiêu chí, nhân trọng số.

| Tiêu chí | Trọng số | A | B | C | D | E |
|---|---|---|---|---|---|---|
| Độ sâu kỹ thuật | 25% | 5 | 4 | 4 | 4 | 4 |
| Khả thi trong 2 tuần | 20% | 4 | 3 | 4 | 4 | 4 |
| Dữ liệu đánh giá sẵn có | 20% | 5 | 2 | 4 | 3 | 5 |
| Khác biệt và giá trị thực tế | 15% | 4 | 5 | 3 | 3 | 4 |
| Khả năng demo | 10% | 5 | 4 | 4 | 4 | 4 |
| Mức an toàn (rủi ro thấp) | 10% | 4 | 2 | 4 | 4 | 4 |
| **Tổng** | | **4,55** | **3,35** | **3,85** | **3,65** | **4,20** |

Căn cứ chấm điểm chính:

| Đề tài | Điểm mạnh | Điểm yếu |
|---|---|---|
| A | Kết quả kiểm chứng tự động (so sánh kết quả truy vấn); benchmark và database mẫu có sẵn | Độ chính xác giảm mạnh với database phức tạp (Spider 2.0) |
| B | Khoảng trống thị trường rõ cho người không chuyên luật | Phải tự gắn nhãn dữ liệu pháp lý; trách nhiệm khi đưa nhận định pháp lý |
| C | Có dữ liệu biên lai tiếng Việt (MC-OCR 2021); so sánh được OCR + LLM với VLM | Đã có công cụ OCR tiếng Việt; hóa đơn điện tử thu hẹp phạm vi |
| D | Bài toán cân bằng chi phí – độ chính xác có chiều sâu | Chưa có dữ liệu ticket CSKH tiếng Việt công khai; Zendesk đã làm tốt |
| E | Dữ liệu giàu (Favorita, M5); so sánh 3 thế hệ mô hình; khoảng trống rõ ở phần mềm bán hàng Việt Nam | Vai trò của LLM chỉ là giải thích, phần lõi là ML chuỗi thời gian |

### Kết luận vòng 2

Thứ hạng: **A (4,55) > E (4,20) > C (3,85) > D (3,65) > B (3,35)**.

Quyết định cuối cùng ghi trong [decisions.md](../decisions.md).

## Vòng 3: đánh giá lại theo tiêu chí phần mềm

Lý do mở vòng 3:

- Muốn tìm đề tài mới lạ hơn, nên xem thêm 7 ý tưởng về game, thời tiết và môi trường.
- Bổ sung tiêu chí **tính phần mềm** với trọng số cao nhất, vì đây là trọng tâm của ngành. Một đề tài đạt tiêu chí này khi là ứng dụng hoàn chỉnh (không chỉ là notebook hay một mô hình), có nghiệp vụ và lưu trữ dữ liệu, AI chỉ là một thành phần, và có chỗ áp dụng tự nhiên kiến trúc, pattern, test, CI.

### 7 ý tưởng mới

| Ý tưởng | Tính phần mềm | Lý do |
|---|---|---|
| Game trinh thám với NPC là AI | ⚠️ | Game giải trí, ít nghiệp vụ. Chuyển hướng thành **S1** |
| AI tự chơi thử game để tìm lỗi thiết kế | ⚠️ | Lõi là học tăng cường; phải tự làm thêm game |
| Sinh màn chơi kèm kiểm chứng chơi được | ⚠️ | Thiên về thuật toán, phần mềm mỏng |
| Dự báo bụi mịn PM2.5 cho Hà Nội | ❌ | Lõi là mô hình ML; IQAir và HanoiAir đã dự báo nhiều ngày |
| Dự báo sản lượng điện mặt trời áp mái | ❌ | Lõi là mô hình ML |
| Biến dự báo thời tiết thành lời khuyên cho nông dân | ⚠️ | Khó đo lời khuyên đúng hay sai. Chuyển hướng thành **S2** |
| Dự báo mưa trong 0–2 giờ | ❌ | Nghiên cứu thuần, khó lấy dữ liệu |

Hai hướng mới lấy phần mềm làm chủ đạo:

- **S1 — Kiểm thử NPC AI cho game:** "unit test cho NPC". Viết bộ test cho nhân vật, tự chạy lại mỗi lần sửa prompt hoặc đổi model, báo ca nào bị hỏng (kiểm thử hồi quy). Chi tiết: [07-npc-testlab.md](07-npc-testlab.md).
- **S2 — Cảnh báo thời tiết cho vận hành doanh nghiệp:** doanh nghiệp khai báo lịch việc và quy tắc, ví dụ "mưa trên 5 mm trong 6 giờ sau khi đổ bê tông thì hoãn". Hệ thống quét dự báo, gửi cảnh báo và đề xuất ngày thay thế. AI chỉ chuyển quy tắc viết bằng tiếng Việt thành quy tắc có cấu trúc.

### Ma trận 7 đề tài

| Tiêu chí | Trọng số | S1 | A | C | D | S2 | E | B |
|---|---|---|---|---|---|---|---|---|
| Tính phần mềm | 25% | 5 | 4 | 5 | 5 | 5 | 2 | 4 |
| Độ sâu AI | 20% | 5 | 5 | 4 | 4 | 2 | 4 | 4 |
| Mới lạ | 15% | 5 | 2 | 3 | 2 | 4 | 4 | 4 |
| Khả thi trong 2 tuần | 15% | 3 | 4 | 4 | 4 | 4 | 4 | 2 |
| Dữ liệu và đo lường | 15% | 3 | 5 | 4 | 3 | 3 | 5 | 2 |
| Demo | 10% | 5 | 5 | 4 | 4 | 4 | 4 | 4 |
| **Tổng** | | **4,40** | **4,15** | **4,10** | **3,80** | **3,70** | **3,65** | **3,40** |

Thay đổi so với vòng 2:

- **A** bị trừ điểm mới lạ, vì Snowflake, Databricks, Chat2DB, Vanna đều đã làm Text-to-SQL.
- **E** tụt hạng, vì lõi là mô hình ML, phần mềm chỉ là dashboard.
- **C** tăng hạng nhờ luồng nghiệp vụ đầy đủ: nộp chứng từ → kiểm tra chính sách → duyệt.

### Kết luận vòng 3

Chọn **S1 (4,40)**. Điểm yếu của S1 là khả thi (3) và dữ liệu (3).

Sau khi chấm, tôi nhận ra có thể dùng NPC của một game Ma Sói có sẵn, kèm 21 ca test và một báo cáo đánh giá thật. Điều này giảm đúng hai điểm yếu trên và bỏ được việc tự làm game demo. Điểm số được giữ nguyên, để không chấm lại theo hướng có lợi cho lựa chọn của mình.

Phương án dự phòng: **A**. Quyết định ghi trong ADR-002 và ADR-003 ([decisions.md](../decisions.md)).

## Kết quả

| Đầu ra | Tài liệu |
|---|---|
| Nghiên cứu sâu đề tài đã chốt | [07-npc-testlab.md](07-npc-testlab.md) |
| Đặc tả yêu cầu | [requirements.md](../requirements.md) |
| Kiến trúc, SOLID, design pattern | [architecture.md](../architecture.md) |
| Mindmap top-down | [mindmap/](../mindmap/README.md) |
| Kế hoạch 14 ngày | [plan.md](../plan.md) |
