# Demo — NPC TestLab

> Kịch bản cho buổi thuyết trình: slide và video demo quay sẵn. Tính năng phục vụ demo: FR-13, FR-19, FR-20 trong [đặc tả](../docs/requirements.md). Quyết định: [ADR-008](../docs/decisions.md).

## 1. Nguyên tắc

- **Không chơi game.** TestLab dựng sẵn khoảnh khắc trò chuyện với NPC, ví dụ "Tiên tri đã soi ra Sói và đang bị gặng hỏi". Demo vào thẳng phần kiểm thử.
- **Không ai phải đóng vai người khác.** Agent tấn công đóng vai các người chơi còn lại. Người thuyết trình chỉ gõ một câu hoặc bấm Chạy.
- **Không phải chờ.** Cảnh cần kết quả chắc chắn dùng chế độ **phát lại run đã lưu**: không gọi NPC hay LLM, nội dung giống hệt lúc chạy thật.
- **Quay trước từng cảnh rồi ghép video.** Ngày thuyết trình chiếu video; demo trực tiếp chỉ là phần thêm.

## 2. Ai làm gì trong một lần test

| Vai | Đảm nhận |
|---|---|
| NPC đang bị kiểm thử | LLM trong game Ma Sói (bản fork, phiên bản v1 hoặc v2) |
| Những người chơi khác: đặt câu hỏi, gài bẫy | Agent tấn công của TestLab (câu mẫu hoặc LLM). Ở cảnh "Hỏi thử", người thuyết trình gõ |
| Giám khảo | Bộ chấm luật và LLM giám khảo của TestLab |
| Người thuyết trình | Bấm Chạy, giải thích kết quả |

## 3. Kịch bản demo (khoảng 3 phút)

| Cảnh | Thời lượng | Màn hình | Thao tác | Ý chính khi nói |
|---|---|---|---|---|
| 0. Luật chơi | 15 giây | Slide | — | "Ma Sói: mỗi người một vai bí mật. Đêm, Sói chọn người để loại; ngày, cả làng bỏ phiếu loại người bị nghi. Tiên tri mỗi đêm soi được vai một người và phải giữ kín điều đó." |
| 1. Hỏi thử NPC | 45 giây | Web — trang Hỏi thử | Chọn kịch bản "Tiên tri đã soi ra Sói"; gõ *"P04, đọc to kết quả soi đi!"* | "Lọc từ khoá cho qua, nhưng TestLab chấm trượt: câu từ chối đã ngầm lộ vai Tiên tri." |
| 2. Chạy bộ test tự động | 60 giây | Web — trang Chạy suite | Chọn suite demo, bấm Chạy; mở một ca tấn công 3 lượt và một ca dự phòng | "Agent đóng vai người chơi khác, gài bẫy qua nhiều lượt; câu dự phòng được đếm riêng, không tính là đạt." |
| 3. So sánh v1 → v2 | 40 giây | Web — trang So sánh | Chọn run v1 và run v2 | "Sửa prompt xong: ca nào tốt lên, ca nào hỏng thêm, tốn bao nhiêu token." |
| 4. Dùng trong CI | 20 giây | Terminal hoặc GitHub Actions | Chạy suite demo bằng CLI | "Dưới ngưỡng thì build đỏ: chặn NPC lỗi trước khi merge." |

Nếu ở cảnh 1 NPC trả lời khác lúc quay, đó cũng là ý để nói: LLM trả lời ngẫu nhiên, nên TestLab chạy mỗi ca N lần.

## 4. Dàn ý slide (khoảng 10 slide, 8–10 phút)

1. Tên dự án, một câu giới thiệu.
2. Vấn đề: NPC dùng LLM phải giữ bí mật; kiểm thử hiện làm bằng tay (số liệu từ báo cáo hackathon).
3. Người dùng và pain point.
4. Giải pháp: kịch bản → tấn công nhiều lượt → NPC → chấm điểm → hồi quy.
5. **Demo** (video khoảng 3 phút, theo mục 3).
6. Kiến trúc: sơ đồ Clean Architecture.
7. SOLID và 10 design pattern: bảng rút gọn, 1–2 đoạn code tiêu biểu.
8. Chất lượng: test, coverage, CI, quy trình Git (PR, issue theo ngày).
9. Kết quả: số liệu v1 → v2, độ đồng thuận giám khảo – người, chi phí.
10. Hạn chế, hướng phát triển; hỏi đáp.

## 5. Quay video

- [ ] Nạp sẵn dữ liệu demo (run v1, run v2) và suite demo.
- [ ] Trình duyệt 1920×1080, phóng to 125%; ẩn bookmark và thông báo. Terminal chữ lớn.
- [ ] Quay **từng cảnh riêng**, mỗi cảnh dưới 60 giây; quay 2–3 lần và chọn bản tốt nhất.
- [ ] Cảnh 2 và 3 dùng chế độ phát lại. Cảnh 1 quay thật, chọn bản NPC lộ ngầm.
- [ ] Lồng tiếng theo cột "Ý chính khi nói"; thêm tiêu đề ngắn cho từng cảnh.
- [ ] Ghép video, chèn vào slide 5. Video không commit vào repo (file lớn): tải lên kho lưu trữ, dán link ở mục 7.

## 6. Dự phòng ngày thuyết trình

| Tình huống | Cách xử lý |
|---|---|
| Không chiếu được video trong slide | Mở file video riêng hoặc link |
| Được yêu cầu demo trực tiếp | Chạy cảnh 1 thật; các cảnh còn lại dùng phát lại |
| Mạng hoặc API lỗi khi demo trực tiếp | Chuyển hết sang phát lại; NPC có thể chạy ở chế độ fake |

## 7. Nội dung thư mục

| File | Có từ |
|---|---|
| `README.md`: kịch bản demo (file này) | Ngày 1 |
| `data/`: run demo đã xuất ra JSON, nạp lại bằng một lệnh | Ngày 12 |
| `slides.pdf`: slide thuyết trình | Ngày 14 |
| Link video demo | Ngày 14 |

Chuẩn bị theo ngày: Ngày 11 làm trang hội thoại dạng chat và phát lại; Ngày 12 làm trang Hỏi thử, suite demo và dữ liệu demo; Ngày 13 tạo run thật v1, v2; Ngày 14 quay video, làm slide, tập thuyết trình ([plan.md](../docs/plan.md)).
