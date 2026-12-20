# Đề tài B — Phân tích rủi ro hợp đồng

Người dùng tải lên hợp đồng (PDF/DOCX), hệ thống tách từng điều khoản, đánh dấu điều khoản rủi ro và giải thích có trích dẫn.

## 1. Người dùng và pain point

| Người dùng | Tình huống | Pain point |
|---|---|---|
| Chủ doanh nghiệp nhỏ | Ký hợp đồng với nhà cung cấp, khách hàng | Không có bộ phận pháp chế; thuê luật sư cho từng hợp đồng tốn kém |
| Freelancer | Nhận hợp đồng dịch vụ từ khách hàng | Không nhận ra điều khoản bất lợi (phạt vi phạm, sở hữu trí tuệ, chấm dứt) |
| Nhân viên mua hàng / hành chính | Xử lý nhiều hợp đồng mẫu mỗi tháng | Rà soát thủ công, dễ bỏ sót thay đổi giữa các phiên bản |

## 2. User story

- Là **chủ doanh nghiệp**, tôi muốn tải hợp đồng lên và thấy ngay các điều khoản rủi ro cao, để biết cần đàm phán lại điểm nào.
- Là **người dùng**, tôi muốn mỗi cảnh báo có trích dẫn điều khoản trong hợp đồng và căn cứ pháp luật, để tự kiểm chứng.
- Là **nhân viên mua hàng**, tôi muốn so sánh hai phiên bản hợp đồng, để thấy đối tác đã sửa gì.

## 3. Phạm vi tính năng

| MVP (bắt buộc) | Mở rộng (nếu còn thời gian) |
|---|---|
| Đọc hợp đồng PDF (có text) và DOCX | OCR cho PDF dạng ảnh scan |
| Tách hợp đồng thành từng điều khoản | So sánh hai phiên bản hợp đồng |
| Phân loại loại điều khoản (thanh toán, phạt vi phạm, chấm dứt...) | Gợi ý cách viết lại điều khoản |
| Chấm mức rủi ro kèm giải thích | Checklist rủi ro tùy chỉnh theo doanh nghiệp |
| Trích dẫn điều khoản gốc và căn cứ pháp luật | Xuất báo cáo PDF |

## 4. Sản phẩm tương tự trên thị trường

| Sản phẩm | Định vị | Hạn chế / khoảng trống |
|---|---|---|
| **Spellbook** | Add-in Word: rà soát, redline, soạn thảo theo playbook tùy chỉnh | Dành cho luật sư; tập trung pháp luật nước ngoài |
| **Kira (Litera)** | Trích xuất điều khoản số lượng lớn, phục vụ due diligence M&A | Dành cho công ty luật lớn; quá nặng cho doanh nghiệp nhỏ |
| **Luminance** | Phát hiện bất thường trong tập tài liệu lớn, hỗ trợ nhiều ngôn ngữ | Phân tích chuyên sâu, vượt nhu cầu rà soát đơn giản |
| **AI Luật** (Việt Nam) | Trợ lý pháp luật, có tính năng rà soát văn bản đối chiếu dự thảo | Tập trung tra cứu và văn bản pháp luật nói chung |

**Khoảng trống dự án nhắm tới:** công cụ rà soát hợp đồng **cho người không chuyên luật** tại Việt Nam — giải thích rủi ro bằng ngôn ngữ dễ hiểu, trích dẫn căn cứ pháp luật Việt Nam, có thể chạy local để bảo mật hợp đồng.

## 5. Kiến trúc dự kiến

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

## 6. Thách thức kỹ thuật và hướng giải quyết

| Thách thức | Hướng giải quyết |
|---|---|
| Cấu trúc hợp đồng không thống nhất (đánh số "Điều", "1.", "a)" lẫn lộn) | Kết hợp luật nhận dạng tiêu đề và LLM để tách điều khoản; test trên nhiều mẫu |
| AI "bịa" căn cứ pháp luật | Bắt buộc trích dẫn từ kho văn bản đã nạp; kiểm tra trích dẫn có tồn tại; hiển thị cảnh báo "chỉ mang tính tham khảo" |
| Hợp đồng chứa thông tin nhạy cảm | Tùy chọn LLM chạy local; không lưu hợp đồng sau khi xử lý |
| Văn bản pháp luật thay đổi | Ghi rõ phiên bản văn bản luật được dùng trong kho tri thức |

## 7. Dữ liệu và cách đánh giá

| Nguồn | Vai trò |
|---|---|
| **CUAD** — 510 hợp đồng thương mại, hơn 13.000 nhãn, 41 loại điều khoản do chuyên gia gắn nhãn (CC BY 4.0, tiếng Anh) | Tham khảo cách phân loại điều khoản và quy trình gắn nhãn |
| **Bộ luật Dân sự 2015**, **Luật Thương mại 2005** | Kho tri thức cho RAG, làm căn cứ trích dẫn |
| ~20 hợp đồng mẫu tiếng Việt công khai, tự gắn nhãn | Bộ đánh giá chính |

**Chỉ số:** precision/recall phát hiện điều khoản rủi ro · độ chính xác phân loại điều khoản · tỉ lệ trích dẫn hợp lệ (trích dẫn tồn tại thật trong nguồn).

## 8. Tài liệu tham khảo

- CUAD — [arXiv:2103.06268](https://arxiv.org/abs/2103.06268) · [Hugging Face](https://huggingface.co/datasets/theatticusproject/cuad)
- So sánh công cụ AI rà soát hợp đồng — [research.aimultiple.com/contract-review-software](https://research.aimultiple.com/contract-review-software)
- AI hỗ trợ rà soát pháp lý tại Việt Nam — [nhandan.vn](https://nhandan.vn/ai-ho-tro-ra-soat-phap-ly-post975081.html)
