# Đề tài C — Số hóa chứng từ chi phí

Nhân viên chụp ảnh biên lai, hóa đơn bán lẻ hoặc tải lên hóa đơn điện tử; hệ thống trích xuất dữ liệu, kiểm tra theo chính sách chi phí và đưa vào hàng chờ duyệt của kế toán.

## 0. Điều chỉnh hướng đề tài sau nghiên cứu

Ở vòng 1, đề tài là "tự động nhập hóa đơn bằng OCR". Nghiên cứu cho thấy:

- Từ **01/07/2022**, hóa đơn điện tử là **bắt buộc** theo Nghị định 123/2020/NĐ-CP; hóa đơn giấy chỉ dùng đến 30/06/2022.
- Hóa đơn điện tử có định dạng **XML** với cấu trúc dữ liệu do Tổng cục Thuế quy định (Quyết định 1450/QĐ-TCT).

→ Với hóa đơn VAT, đọc thẳng file XML chính xác hơn OCR. **Giá trị thật của OCR nằm ở chứng từ không có XML**: biên lai taxi, ăn uống, mua lẻ, vé gửi xe... mà nhân viên nộp khi thanh toán công tác phí. Đề tài được điều chỉnh thành **số hóa chứng từ chi phí**, xử lý cả hai nguồn.

> Nghị định 70/2025/NĐ-CP đã sửa đổi, bổ sung Nghị định 123 — cần đối chiếu văn bản hiện hành trước khi thiết kế phần kiểm tra hợp lệ.

## 1. Người dùng và pain point

| Người dùng | Tình huống | Pain point |
|---|---|---|
| Nhân viên đi công tác | Nộp hàng chục biên lai sau mỗi chuyến đi | Phải gõ lại từng khoản vào form, dán biên lai giấy, dễ thất lạc |
| Kế toán thanh toán | Duyệt đề nghị thanh toán của cả công ty | Đối chiếu thủ công từng ảnh với số liệu khai, dễ sót khoản trùng hoặc vượt định mức |
| Quản lý | Duyệt chi cho nhóm | Không có cái nhìn tổng hợp chi phí theo loại, theo người |

## 2. User story

- Là **nhân viên**, tôi muốn chụp ảnh biên lai và để hệ thống tự điền người bán, ngày, số tiền, để không phải gõ tay.
- Là **kế toán**, tôi muốn hệ thống tự cảnh báo chứng từ trùng lặp, vượt định mức hoặc thiếu thông tin, để chỉ cần xem các trường hợp bất thường.
- Là **kế toán**, tôi muốn thấy độ tin cậy của từng trường được trích xuất và sửa nhanh trường sai, để dữ liệu cuối cùng luôn chính xác.

## 3. Phạm vi tính năng

| MVP (bắt buộc) | Mở rộng (nếu còn thời gian) |
|---|---|
| Trích xuất từ ảnh biên lai: người bán, địa chỉ, thời gian, tổng tiền | Trích xuất từng dòng hàng (line item) |
| Đọc hóa đơn điện tử XML | Kiểm tra mã số thuế người bán |
| Kiểm tra theo chính sách: định mức, ngày hợp lệ, trùng lặp | Phân loại chi phí tự động (ăn uống, di chuyển...) |
| Màn hình duyệt: hiển thị ảnh + trường trích xuất + độ tin cậy, sửa được | Xuất Excel theo mẫu phần mềm kế toán |
| Bộ đánh giá độ chính xác trích xuất | Báo cáo chi phí theo người, theo loại |

## 4. Sản phẩm tương tự trên thị trường

| Sản phẩm | Định vị | Hạn chế / khoảng trống |
|---|---|---|
| **FPT.AI Reader** | OCR tiếng Việt; người dùng tự gắn nhãn trường và huấn luyện mô hình trích xuất cho từng loại tài liệu | Công cụ OCR tổng quát; không có sẵn quy trình kiểm tra chính sách chi phí và duyệt |
| **Phần mềm hóa đơn điện tử** (MISA meInvoice...) | Phát hành, quản lý hóa đơn điện tử XML | Không xử lý chứng từ dạng ảnh chụp |

**Khoảng trống dự án nhắm tới:** một luồng hoàn chỉnh từ **chứng từ hỗn hợp (ảnh + XML)** → **kiểm tra theo chính sách** → **duyệt có người trong vòng lặp**, thay vì chỉ OCR.

## 5. Hiện trạng nghiên cứu và dữ liệu

| Bộ dữ liệu | Đặc điểm | Ghi chú |
|---|---|---|
| **MC-OCR 2021** (RIVF 2021) | Biên lai **tiếng Việt** chụp bằng điện thoại; 2 nhiệm vụ: đánh giá chất lượng ảnh và trích xuất thông tin; tối đa 4 trường mỗi biên lai | Khoảng 2.400 ảnh theo ReceiptSense; tập huấn luyện ~1.155 ảnh |
| **Viet-Receipt-VQA** | Dẫn xuất từ MC-OCR, ~2.034 biên lai, dạng hỏi–đáp cho mô hình thị giác–ngôn ngữ | Dùng để huấn luyện Vintern-1B (VLM tiếng Việt) |
| **SROIE** (ICDAR 2019) | 626 ảnh train / 347 test, 4 trường: tên công ty, ngày, địa chỉ, tổng tiền | Tiếng Anh, chuẩn so sánh phổ biến |
| **CORD** | 800 / 100 / 100 ảnh, có trường dòng hàng (số lượng, đơn giá) | Khó hơn SROIE vì cần trích xuất chi tiết |

**Rút ra cho dự án:** có sẵn dữ liệu tiếng Việt (MC-OCR) để đánh giá khách quan. Có thể so sánh hai hướng: **OCR + LLM trích xuất** và **mô hình thị giác–ngôn ngữ (VLM) đọc trực tiếp ảnh**.

## 6. Kiến trúc dự kiến

```
Ảnh biên lai ──► Tiền xử lý ảnh ──► OCR / VLM ──► Trích xuất trường (JSON có cấu trúc)
                                                            │
File XML hóa đơn điện tử ──► Parser XML ────────────────────┤
                                                            ▼
                                             Kiểm tra theo chính sách
                                     (định mức · trùng lặp · ngày · thiếu trường)
                                                            │
                                                            ▼
                                  Hàng chờ duyệt: ảnh + dữ liệu + độ tin cậy + cảnh báo
```

## 7. Thách thức kỹ thuật và hướng giải quyết

| Thách thức | Hướng giải quyết |
|---|---|
| Ảnh chụp nghiêng, mờ, nhăn, thiếu sáng | Tiền xử lý (xoay, cắt, tăng tương phản); đánh giá chất lượng ảnh và yêu cầu chụp lại nếu quá kém |
| Định dạng biên lai không thống nhất giữa các cửa hàng | Dùng LLM/VLM trích xuất theo schema JSON thay vì luật cứng theo mẫu |
| Số tiền đọc sai một chữ số gây sai lệch lớn | Kiểm tra chéo (tổng = tổng dòng hàng); độ tin cậy thấp → bắt buộc người duyệt |
| Phát hiện chứng từ trùng (nộp lại cùng biên lai) | So khớp theo người bán + thời gian + số tiền, kết hợp độ tương đồng ảnh |

## 8. Cách đánh giá

| Chỉ số | Ý nghĩa |
|---|---|
| F1 theo từng trường | Độ chính xác trích xuất người bán, thời gian, tổng tiền trên MC-OCR |
| Độ chính xác tuyệt đối của tổng tiền | Trường quan trọng nhất, phải đúng từng chữ số |
| Tỉ lệ tự động thông qua | Bao nhiêu chứng từ không cần người sửa |
| Tỉ lệ phát hiện vi phạm chính sách | Trên bộ chứng từ cố ý gài lỗi (trùng, vượt định mức) |

## 9. Thí nghiệm kiểm chứng đầu tiên (nếu chọn đề tài)

1. Lấy 50 ảnh từ MC-OCR, chạy OCR + LLM trích xuất, đo F1 từng trường.
2. Chạy cùng 50 ảnh bằng VLM, so sánh độ chính xác và độ trễ.
3. Chọn hướng tốt hơn làm nền cho MVP.

## 10. Tài liệu tham khảo

- Nghị định 123/2020/NĐ-CP về hóa đơn, chứng từ — [luatvietnam.vn](https://luatvietnam.vn/thue-phi-le-phi/hoa-don-dien-tu-theo-nghi-dinh-123-565-27251-article.html) · [Thời báo Tài chính](https://thoibaotaichinhvietnam.vn/chinh-thuc-bat-buoc-ap-dung-hoa-don-dien-tu-tu-172022-40913.html)
- Quyết định 1450/QĐ-TCT về thành phần dữ liệu hóa đơn điện tử — [thuvienphapluat.vn](https://thuvienphapluat.vn/van-ban/thue-phi-le-phi/quyet-dinh-1450-qd-tct-2021-thanh-phan-chua-du-lieu-nghiep-vu-hoa-don-dien-tu-490526.aspx)
- MC-OCR Challenge 2021 — [preprint](https://people.cs.umu.se/sonvx/files/MCOCR_Preprint.pdf) · [dblp](https://dblp.org/rec/conf/rivf/BuiTVN21.html)
- ReceiptSense — [arXiv:2406.04493](https://arxiv.org/abs/2406.04493)
- Viet-Receipt-VQA — [Hugging Face](https://huggingface.co/datasets/5CD-AI/Viet-Receipt-VQA)
- Vintern-1B — [arXiv:2408.12480](https://arxiv.org/abs/2408.12480)
- Tổng quan trích xuất thông tin tài liệu (SROIE, CORD) — [arXiv:2408.06345](https://arxiv.org/abs/2408.06345)
- FPT.AI Reader — [fpt.ai](https://fpt.ai/blogs/how-to-use-fpt-ai-reader/)
