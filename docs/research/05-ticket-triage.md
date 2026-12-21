# Đề tài D — Phân loại và điều phối ticket chăm sóc khách hàng

Ticket (email, form, chat) đi vào hệ thống được tự động phân loại chủ đề, mức ưu tiên, cảm xúc khách hàng, chuyển đúng bộ phận và kèm bản nháp trả lời dựa trên tài liệu nội bộ.

## 1. Người dùng và pain point

| Người dùng | Tình huống | Pain point |
|---|---|---|
| Nhân viên CSKH | Xử lý hàng trăm ticket mỗi ngày | Mất thời gian đọc, phân loại, tra cứu FAQ trước khi trả lời |
| Trưởng nhóm CSKH | Điều phối ticket cho các nhóm | Ticket chuyển sai bộ phận phải chuyển lại; ticket khẩn bị chìm |
| Khách hàng | Gửi yêu cầu hỗ trợ | Chờ lâu, bị chuyển qua nhiều người |

## 2. User story

- Là **trưởng nhóm**, tôi muốn ticket được tự gắn chủ đề và mức ưu tiên ngay khi đến, để ticket khẩn được xử lý trước.
- Là **nhân viên CSKH**, tôi muốn có bản nháp trả lời kèm nguồn tài liệu, để chỉ cần kiểm tra và gửi.
- Là **trưởng nhóm**, tôi muốn biết khi nào hệ thống **không chắc chắn**, để ticket đó được người phân loại thay vì đoán sai.

## 3. Phạm vi tính năng

| MVP (bắt buộc) | Mở rộng (nếu còn thời gian) |
|---|---|
| Phân loại chủ đề và mức ưu tiên ticket tiếng Việt | Phát hiện khách hàng đang bức xúc, cảnh báo sớm |
| Điều phối lai: bộ phân loại nhẹ trước, LLM xử lý ca khó | Gom nhóm ticket cùng sự cố |
| Ngưỡng tin cậy: không chắc → chuyển người | Cảnh báo sắp trễ hạn xử lý (SLA) |
| Bản nháp trả lời bằng RAG trên FAQ, có trích dẫn | Dashboard xu hướng chủ đề theo thời gian |
| Bộ đánh giá độ chính xác và chi phí | |

## 4. Sản phẩm tương tự trên thị trường

| Sản phẩm | Cách hoạt động | Hạn chế / khoảng trống |
|---|---|---|
| **Zendesk — Intelligent triage** | Tự dự đoán ý định (intent), cảm xúc, ngôn ngữ (~150 ngôn ngữ) của ticket mới, gắn tag để dựng luồng tự động; Zendesk công bố tiết kiệm 30–60 giây mỗi ticket | Cần gói Copilot trả phí; dự đoán intent chỉ hỗ trợ một số ngôn ngữ và ngành nhất định; gắn chặt với hệ sinh thái Zendesk |

**Khoảng trống dự án nhắm tới:** phân loại **tiếng Việt** cho doanh nghiệp không dùng Zendesk, với cơ chế **cân bằng chi phí – độ chính xác** minh bạch (biết khi nào dùng LLM, khi nào không).

## 5. Hiện trạng nghiên cứu và dữ liệu

**Phát hiện chính:** không phải ticket nào cũng cần LLM.

- Nghiên cứu về phân loại ticket IT (arXiv 2610.31657) cho thấy trong các phương pháp không dùng LLM, **encoder được fine-tune** cho kết quả tốt nhất; ngay cả **TF-IDF + SVM** đã đạt độ chính xác ~0,86.
- Mô hình phổ biến trong thực tế: **bộ phân loại nhẹ xử lý ca dễ, LLM chỉ xử lý ca bộ phân loại không chắc chắn** — giảm mạnh chi phí mà vẫn giữ độ chính xác.

| Bộ dữ liệu | Đặc điểm | Ghi chú |
|---|---|---|
| **Bitext Customer Support** | ~26.872 cặp câu hỏi–trả lời, 27 intent, 10–11 nhóm (tài khoản, đơn hàng, hoàn tiền, thanh toán...) | Tiếng Anh; giấy phép CDLA-Sharing-1.0 |
| **PhoATIS** (VinAI) | 5.871 câu tiếng Việt, 28 intent, 82 loại slot | Miền đặt vé máy bay, dịch từ ATIS |
| **UIT-VSFC** | ~16.000 câu phản hồi tiếng Việt, nhãn cảm xúc (3 lớp) và chủ đề (4 lớp) | Phản hồi sinh viên, dùng cho bài toán cảm xúc |

**Khoảng trống dữ liệu:** chưa có bộ dữ liệu ticket CSKH tiếng Việt công khai → cần xây bộ dữ liệu bằng cách dịch/sinh lại từ Bitext và gắn nhãn kiểm tra thủ công. Đây vừa là rủi ro vừa là một đóng góp của dự án.

## 6. Kiến trúc dự kiến

```
Ticket mới
    │
    ▼
Bộ phân loại nhẹ (TF-IDF/PhoBERT) ──► độ tin cậy cao? ──có──► Gắn chủ đề, ưu tiên
    │                                                              │
    └──────────── không ──► LLM phân loại ──► vẫn không chắc? ──► Chuyển người
                                                                   │
                                                                   ▼
                                              RAG trên FAQ ──► Bản nháp trả lời + trích dẫn
```

## 7. Thách thức kỹ thuật và hướng giải quyết

| Thách thức | Hướng giải quyết |
|---|---|
| Thiếu dữ liệu tiếng Việt | Dịch và sinh biến thể từ Bitext, kiểm tra thủ công một mẫu để đo chất lượng |
| Chọn ngưỡng tin cậy | Hiệu chỉnh xác suất (calibration), vẽ đường cong độ chính xác – tỉ lệ chuyển LLM – chi phí |
| Ticket nhiều chủ đề cùng lúc | Cho phép đa nhãn, ưu tiên chủ đề khẩn nhất |
| Bản nháp trả lời sai chính sách | Bắt buộc trích dẫn FAQ; không có nguồn → không sinh nháp |

## 8. Cách đánh giá

| Chỉ số | Ý nghĩa |
|---|---|
| Macro-F1 phân loại chủ đề | Công bằng giữa các chủ đề hiếm và phổ biến |
| Chi phí trên 1.000 ticket | So sánh: chỉ LLM · chỉ bộ phân loại nhẹ · điều phối lai |
| Tỉ lệ chuyển người | Bao nhiêu ticket hệ thống tự nhận "không chắc" |
| Tỉ lệ trích dẫn hợp lệ của bản nháp | Bản nháp có dựa trên FAQ thật không |

## 9. Thí nghiệm kiểm chứng đầu tiên (nếu chọn đề tài)

1. Dịch 500 câu Bitext sang tiếng Việt, kiểm tra thủ công 50 câu.
2. Huấn luyện TF-IDF + SVM, đo macro-F1.
3. Chạy LLM zero-shot trên cùng tập, so sánh độ chính xác và chi phí → chọn ngưỡng cho điều phối lai.

## 10. Tài liệu tham khảo

- Zendesk — Automatically detecting customer intent, sentiment and language — [support.zendesk.com](https://support.zendesk.com/hc/en-us/articles/4550640560538)
- Cost-Aware Abstention for LLM-Based IT Ticket Classification — [arXiv:2610.31657](https://arxiv.org/abs/2610.31657)
- Bitext Customer Support dataset — [Hugging Face](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset)
- PhoATIS: Intent Detection and Slot Filling for Vietnamese — [arXiv:2104.02021](https://arxiv.org/abs/2104.02021)
- UIT-VSFC — [Hugging Face](https://huggingface.co/datasets/uitnlp/vietnamese_students_feedback)
