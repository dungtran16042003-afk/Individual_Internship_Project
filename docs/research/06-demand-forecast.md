# Đề tài E — Dự báo nhu cầu và gợi ý nhập hàng

Từ lịch sử bán hàng, hệ thống dự báo nhu cầu từng sản phẩm, tính lượng hàng cần nhập kèm khoảng tin cậy, và giải thích lý do bằng tiếng Việt cho chủ cửa hàng.

## 1. Người dùng và pain point

| Người dùng | Tình huống | Pain point |
|---|---|---|
| Chủ cửa hàng bán lẻ / tạp hóa | Quyết định nhập bao nhiêu hàng mỗi tuần | Nhập theo cảm tính: hàng bán chạy thì hết, hàng chậm thì tồn, chôn vốn |
| Nhân viên kho | Lên đơn nhập hàng | Phải tự cộng trừ tồn kho, không tính được mùa vụ, khuyến mãi, ngày lễ |
| Quản lý chuỗi | Phân bổ hàng giữa các cửa hàng | Không biết cửa hàng nào sắp thiếu hàng |

## 2. User story

- Là **chủ cửa hàng**, tôi muốn mỗi tuần nhận danh sách "cần nhập gì, bao nhiêu", để không bị hết hàng bán chạy.
- Là **chủ cửa hàng**, tôi muốn biết **vì sao** hệ thống gợi ý như vậy (sắp Tết, đang khuyến mãi...), để tin và điều chỉnh khi cần.
- Là **quản lý**, tôi muốn chọn mức an toàn (chấp nhận rủi ro hết hàng 5% hay 10%), để cân bằng giữa tồn kho và mất doanh thu.

## 3. Phạm vi tính năng

| MVP (bắt buộc) | Mở rộng (nếu còn thời gian) |
|---|---|
| Nhập dữ liệu bán hàng (CSV) | Kết nối trực tiếp phần mềm bán hàng |
| Dự báo nhu cầu theo sản phẩm × cửa hàng, có khoảng tin cậy | Mô phỏng "nếu khuyến mãi 20% thì sao" |
| So sánh nhiều mô hình bằng backtest | Phát hiện bất thường doanh số |
| Tính điểm đặt hàng và lượng hàng an toàn | Hỏi đáp về số liệu bằng tiếng Việt |
| Giải thích gợi ý bằng tiếng Việt (LLM) | |
| Dashboard gợi ý nhập hàng | |

## 4. Sản phẩm tương tự trên thị trường (Việt Nam)

| Sản phẩm | Cách hoạt động | Hạn chế / khoảng trống |
|---|---|---|
| **Sapo** | "Báo cáo gợi ý nhập hàng" dựa trên định mức tồn tối thiểu/tối đa do người dùng tự đặt cho từng sản phẩm | Dựa trên ngưỡng cố định, không dự báo theo mùa vụ, ngày lễ |
| **Nhanh.vn POS** | "Dự báo nhập hàng" dựa trên sản lượng bán gần đây | Nhà cung cấp ghi rõ chỉ mang tính tham khảo |
| **KiotViet** | Quản lý tồn kho thời gian thực | Chưa tìm thấy tài liệu về tính năng dự báo nhập hàng |

**Khoảng trống dự án nhắm tới:** thay ngưỡng cố định bằng **dự báo có khoảng tin cậy**, tính đến mùa vụ, ngày lễ, khuyến mãi, và **giải thích được** cho người không chuyên.

## 5. Hiện trạng nghiên cứu và dữ liệu

| Nguồn | Phát hiện |
|---|---|
| **Cuộc thi M5** (dữ liệu Walmart) | Cuộc thi dự báo lớn nhất đến nay: 5.507 đội ở hạng mục Accuracy. Giải nhất dùng nhiều mô hình **LightGBM**; toàn bộ top 50 dùng phương pháp ML học chéo giữa các chuỗi. Tuy nhiên phương pháp đơn giản (exponential smoothing) vẫn vượt ~92,5% số đội |
| **Chronos** (Amazon, 2024) | Mô hình nền tảng cho chuỗi thời gian: lượng tử hóa giá trị thành token, huấn luyện kiến trúc ngôn ngữ (T5, 20M–710M tham số). Dự báo **zero-shot** trên 42 bộ dữ liệu, ngang hoặc hơn mô hình huấn luyện riêng. Chronos-Bolt nhanh hơn tới 250 lần |
| **Favorita Store Sales** (Kaggle) | ~1.800 chuỗi doanh số (cửa hàng × nhóm sản phẩm) 2013–2017, kèm khuyến mãi, ngày lễ, giá dầu |

**Rút ra cho dự án:** (1) luôn có **mô hình nền đơn giản** để so sánh — không giả định mô hình phức tạp tốt hơn; (2) so sánh ba thế hệ: thống kê → LightGBM → mô hình nền tảng zero-shot; (3) dữ liệu Favorita đủ giàu để demo ảnh hưởng của ngày lễ và khuyến mãi.

## 6. Kiến trúc dự kiến

```
Lịch sử bán hàng (CSV) ──► Làm sạch, tạo đặc trưng (lễ, khuyến mãi, mùa vụ)
                                         │
               ┌─────────────────────────┼─────────────────────────┐
               ▼                         ▼                         ▼
     Mô hình nền (ETS,          LightGBM toàn cục           Chronos zero-shot
     seasonal naive)
               └─────────────────────────┼─────────────────────────┘
                                         ▼
                           Backtest, chọn mô hình theo nhóm hàng
                                         │
                                         ▼
                 Dự báo phân vị ──► Điểm đặt hàng + lượng an toàn ──► LLM giải thích
                                         │
                                         ▼
                              Dashboard gợi ý nhập hàng
```

## 7. Thách thức kỹ thuật và hướng giải quyết

| Thách thức | Hướng giải quyết |
|---|---|
| Hàng bán không đều (nhiều ngày bán 0) | Dùng chỉ số phù hợp (MASE, WAPE thay vì MAPE); mô hình riêng cho nhu cầu gián đoạn |
| Rò rỉ dữ liệu tương lai khi đánh giá | Backtest theo thời gian (rolling origin), không chia ngẫu nhiên |
| Từ dự báo sang quyết định nhập hàng | Dùng dự báo phân vị để tính lượng an toàn theo mức rủi ro người dùng chọn |
| LLM giải thích sai số liệu | LLM chỉ diễn giải số liệu do hệ thống tính sẵn, không tự tính |

## 8. Cách đánh giá

| Chỉ số | Ý nghĩa |
|---|---|
| WAPE, MASE | Sai số dự báo, so với mô hình nền đơn giản |
| Độ phủ khoảng tin cậy | Khoảng 90% có thực sự chứa ~90% giá trị thật |
| Mô phỏng tồn kho | Áp gợi ý lên dữ liệu quá khứ: số ngày hết hàng và lượng tồn dư so với cách nhập theo ngưỡng cố định |

## 9. Thí nghiệm kiểm chứng đầu tiên (nếu chọn đề tài)

1. Lấy 50 chuỗi từ Favorita, backtest seasonal naive và ETS.
2. Chạy Chronos zero-shot trên cùng chuỗi, so sánh WAPE.
3. Nếu chênh lệch rõ → đủ câu chuyện "cải tiến có số liệu" cho MVP.

## 10. Tài liệu tham khảo

- M5 Accuracy competition: results, findings and conclusions — [PDF](https://statmodeling.stat.columbia.edu/wp-content/uploads/2021/10/M5_accuracy_competition.pdf)
- Chronos: Learning the Language of Time Series — [arXiv:2403.07815](https://arxiv.org/abs/2403.07815)
- Chronos-Bolt và AutoGluon — [AWS blog](https://aws.amazon.com/blogs/machine-learning/fast-and-accurate-zero-shot-forecasting-with-chronos-bolt-and-autogluon/)
- Favorita dataset — [Nixtla datasetsforecast](https://nixtlaverse.nixtla.io/datasetsforecast/favorita.html)
- Sapo — báo cáo gợi ý nhập hàng — [sapo.vn](https://www.sapo.vn/blog/giai-phap-quan-ly-kho)
- Nhanh.vn — dự báo nhập hàng — [pos.manual.nhanh.vn](https://pos.manual.nhanh.vn/pos/kho-hang/du-bao-nhap-hang)
