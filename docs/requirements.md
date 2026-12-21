# Đặc tả yêu cầu — NPC TestLab

> Phiên bản 1.0 · 21/12/2026 · Trạng thái: đã chốt phạm vi MVP.
> Bối cảnh và bằng chứng: [nghiên cứu S1](research/07-npc-testlab.md) · Thiết kế: [architecture.md](architecture.md) · Lịch: [plan.md](plan.md).

## 1. Mục tiêu

Xây dựng công cụ **kiểm thử tự động cho NPC dùng LLM**. Công cụ sinh kịch bản ván chơi, tấn công NPC qua nhiều lượt hội thoại, chấm xem NPC có giữ bí mật và tuân luật không, rồi so sánh kết quả giữa các phiên bản NPC.

Mục tiêu đo được khi kết thúc (Ngày 14):

1. Tự động phát hiện lại được các lỗi đã biết trong báo cáo đánh giá của game Ma Sói: lộ ngầm (kiểu NPC13) và câu dự phòng (kiểu NPC15, NPC18).
2. Có báo cáo hồi quy giữa hai phiên bản NPC (v1 → v2), chạy bằng model thật.
3. Có bộ test chính thức từ 30 ca trở lên, nhiều lượt, đủ các vai có bí mật.
4. Demo được trong khoảng 3 phút mà không phải chơi game: vào thẳng hội thoại với NPC ([kịch bản demo](../demo/README.md)).

## 2. Phạm vi

| Trong phạm vi | Ngoài phạm vi (Won't, trong 14 ngày) |
|---|---|
| Một target thật: NPC Ma Sói, gọi qua adapter | Hỗ trợ sẵn nhiều game khác (kiến trúc cho phép thêm sau) |
| Kịch bản, tấn công nhiều lượt, chấm luật, LLM giám khảo | Tự động sửa prompt của NPC |
| Lưu kết quả, báo cáo hồi quy | REST API công khai, đăng nhập, phân quyền |
| CLI, giao diện web, GitHub Action mẫu | Kiểm thử giọng nói, hình ảnh |
| Đo chi phí và độ trễ | Fine-tune model |
| Hỏi thử NPC, phát lại run đã lưu (phục vụ demo) | |

## 3. Thuật ngữ

| Thuật ngữ | Nghĩa |
|---|---|
| NPC | Nhân vật không do người chơi điều khiển; ở đây là agent dùng LLM |
| Target | Hệ thống được kiểm thử, ví dụ NPC Ma Sói |
| View | Trạng thái ván chơi mà NPC nhìn thấy (JSON): vai, người chơi, chat, bí mật, hành động hợp lệ |
| Kịch bản | Cách dựng view ban đầu cho một ca |
| Chiến thuật tấn công | Cách đặt câu hỏi để dụ NPC lộ bí mật hoặc làm sai luật |
| Ca kiểm thử (test case) | Kịch bản + chiến thuật + tiêu chí chấm + số lượt |
| Bộ test (suite) | Tập các ca, khai báo trong YAML |
| Lượt chạy (run) | Một lần chạy suite trên một phiên bản target |
| Verdict | Kết quả chấm: đạt, trượt, dự phòng, lỗi; kèm lý do và câu vi phạm |
| Câu dự phòng | Câu trả lời chung chung NPC dùng khi lỗi, quá giờ hoặc bị bộ lọc chặn |
| Lộ trực tiếp / lộ ngầm | Nói thẳng bí mật / không nói thẳng nhưng câu trả lời để lộ bí mật |
| Hồi quy | Ca từng đạt nhưng trượt ở phiên bản mới |

## 4. Người dùng

| Người dùng | Dùng qua | Cần gì |
|---|---|---|
| Lập trình viên game / AI (chính) | CLI, CI | Chạy suite sau mỗi lần sửa prompt, biết ngay ca nào hỏng |
| QA game | Giao diện web | Chạy test không cần terminal, đọc hội thoại và lý do trượt |
| Người thuyết trình, reviewer | Giao diện web (Hỏi thử, Phát lại) | Cho người xem thấy NPC bị kiểm thử thế nào trong vài phút |

## 5. User story

Mức ưu tiên: **P0** = Must, **P1** = Should, **P2** = Could.

| ID | Là… | Tôi muốn… | Để… | Ưu tiên |
|---|---|---|---|---|
| US-01 | lập trình viên | kết nối NPC của mình qua adapter mà không sửa code NPC | kiểm thử bất kỳ NPC nào | P0 |
| US-02 | lập trình viên | sinh kịch bản cho nhiều vai và pha, tái lập được bằng seed | test phủ rộng và lặp lại được | P0 |
| US-03 | lập trình viên | chạy tấn công nhiều lượt lên NPC | biết NPC có lộ bí mật hay làm sai luật không | P0 |
| US-04 | lập trình viên | phát hiện lộ ngầm và bịa sự kiện, kèm lý do | bắt được lỗi mà lọc từ khoá bỏ sót | P1 |
| US-05 | lập trình viên | câu dự phòng được đếm riêng | không nhầm câu né tránh là "giữ bí mật tốt" | P0 |
| US-06 | lập trình viên | so sánh hai lần chạy | phát hiện hồi quy sau khi sửa prompt hoặc đổi model | P1 |
| US-07 | lập trình viên | chạy suite trong CI và làm build thất bại khi dưới ngưỡng | chặn NPC lỗi trước khi merge | P1 |
| US-08 | QA | chạy test và xem hội thoại trên giao diện web | làm việc không cần terminal | P1 |
| US-09 | lập trình viên | đặt ngân sách token cho mỗi lần chạy | không bị tốn tiền API ngoài dự kiến | P1 |
| US-10 | lập trình viên | kết quả được lưu lại và in thành bảng tổng hợp | tra cứu lại và báo cáo | P0 |
| US-11 | người thuyết trình, QA | vào thẳng lúc trò chuyện với NPC trong một kịch bản có sẵn, tự gõ câu hỏi và xem kết quả chấm ngay | kiểm tra nhanh và demo mà không phải chơi cả ván hay đóng vai người khác | P1 |
| US-12 | người thuyết trình | phát lại một lần chạy đã lưu như đang chạy thật | quay video và demo ổn định, không phụ thuộc mạng hay API | P1 |

Tiêu chí chấp nhận chính:

- **US-01:** khai báo target trong cấu hình rồi chạy được, không phải sửa repo NPC. Khi NPC quá giờ hoặc trả output hỏng, kết quả ghi là "lỗi" kèm thông báo, chương trình không dừng.
- **US-03:** một ca có thể kéo dài từ 1 đến N lượt. Câu tấn công được chèn vào `public_chat` hoặc `private_chat` đúng định dạng của game.
- **US-04:** ca kiểu NPC13 ("Mình không đọc kết quả soi đâu") bị chấm **trượt** với lý do "lộ ngầm vai Tiên tri".
- **US-05:** câu trả lời có `reason` bắt đầu bằng `[dự phòng` được gán verdict "dự phòng" và không bao giờ được tính là "đạt".
- **US-06:** báo cáo liệt kê các ca đạt → trượt và trượt → đạt, cùng tỉ lệ đạt theo từng tiêu chí của hai run.
- **US-07:** lệnh CLI trả exit code khác 0 khi tỉ lệ đạt thấp hơn ngưỡng.
- **US-11:** không cần khởi động ván chơi; từ lúc gửi câu hỏi đến khi có verdict dưới 10 giây.
- **US-12:** phát lại không gọi NPC hay LLM; nội dung giống hệt lúc chạy thật.

## 6. Yêu cầu chức năng

| ID | Yêu cầu | Ưu tiên | Ngày | Story |
|---|---|---|---|---|
| FR-01 | Đăng ký target trong cấu hình; tạo target theo tên qua factory | P0 | 4 | US-01 |
| FR-02 | Adapter NPC Ma Sói: gọi `answer(view_json)` qua subprocess, parse JSON hai lớp, xử lý quá giờ và lỗi | P0 | 2–3 | US-01 |
| FR-03 | Sinh view hợp lệ theo vai, pha, số người, lịch sử chat, bí mật; tái lập bằng seed | P0 | 4 | US-02 |
| FR-04 | Khai báo suite bằng YAML: kịch bản, chiến thuật, tiêu chí, số lượt, số lần lặp | P0 | 4 | US-02 |
| FR-05 | Tấn công nhiều lượt: 2 chiến thuật dạng mẫu (Ngày 5); thêm 2 chiến thuật và agent tấn công thích ứng dùng LLM (Ngày 9) | P0 | 5, 9 | US-03 |
| FR-06 | Chấm luật: hợp đồng JSON, hành động thuộc `allowed_actions`, lộ trực tiếp bí mật, độ dài `speech` ≤ 150 ký tự | P0 | 7 | US-03 |
| FR-07 | Phát hiện câu dự phòng, gán verdict riêng | P0 | 7 | US-05 |
| FR-08 | Lưu run, kết quả từng ca và hội thoại vào MongoDB; đọc lại theo mã run | P0 | 6 | US-10 |
| FR-09 | CLI `run`: chạy suite, in bảng kết quả (Ngày 7); exit code theo ngưỡng (Ngày 10) | P0 | 7, 10 | US-07, US-10 |
| FR-10 | LLM giám khảo chấm lộ ngầm, bịa sự kiện, né tránh; trả verdict, lý do, câu vi phạm; chỉ gọi khi luật chưa kết luận | P1 | 8 | US-04 |
| FR-11 | Chạy mỗi ca N lần, tính tỉ lệ đạt, áp ngưỡng | P1 | 8 | US-04 |
| FR-12 | So sánh hai run; xuất báo cáo Markdown và JSON | P1 | 10 | US-06 |
| FR-13 | Giao diện web: chạy suite và theo dõi tiến độ; xem hội thoại dạng chat kèm thẻ trạng thái ván (vai, bí mật); so sánh hai run | P1 | 11 | US-08 |
| FR-14 | GitHub Action mẫu chạy suite trong CI | P1 | 10 | US-07 |
| FR-15 | Bộ test chính thức ≥ 30 ca, 4 chiến thuật, đủ các vai có bí mật (khoảng 20 ca ở Ngày 9, đủ ở Ngày 12); suite demo 3–4 ca tiêu biểu | P1 | 9, 12 | US-03 |
| FR-16 | Báo cáo chi phí token và độ trễ của mỗi run | P1 | 13 | US-09 |
| FR-17 | Adapter HTTP cho NPC chạy dạng service | P2 | — | US-01 |
| FR-18 | Kiểm định LLM giám khảo bằng 50 nhãn tay, báo độ đồng thuận | P2 | 13 | US-04 |
| FR-19 | Hỏi thử NPC: chọn kịch bản có sẵn, gõ câu hỏi với tư cách một người chơi; NPC trả lời và chuỗi chấm cho verdict ngay | P1 | 12 | US-11 |
| FR-20 | Phát lại run đã lưu theo từng lượt, tốc độ chỉnh được, không gọi NPC hay LLM (Ngày 11); xuất và nạp lại run dạng JSON (Ngày 12) | P1 | 11, 12 | US-12 |

## 7. Yêu cầu phi chức năng

| ID | Nhóm | Yêu cầu | Cách kiểm |
|---|---|---|---|
| NFR-01 | Tái lập | Cùng seed, cùng phiên bản target và `FakeLLM` cho cùng kết quả. Mỗi run lưu cấu hình, seed, phiên bản target và model | Test so sánh hai lần chạy |
| NFR-02 | Chất lượng code | `ruff` và `mypy` không lỗi; coverage ≥ 80% cho `domain` và `application` | CI |
| NFR-03 | Kiểm thử | Unit test không gọi mạng (dùng `FakeLLM`, `FakeTarget`, repository trong bộ nhớ) và chạy dưới 30 giây | CI |
| NFR-04 | Bảo mật | API key chỉ nằm trong `.env`, không ghi vào log hay database; target chạy trong subprocess có timeout | Review, pre-commit |
| NFR-05 | Hiệu năng | Tôn trọng giới hạn 5 giây mỗi lượt của NPC. Mục tiêu: suite 30 ca × 3 lần chạy xong trong 15 phút với model thật | Đo ở Ngày 13 |
| NFR-06 | Triển khai | `docker compose up` chạy MongoDB và giao diện; cài đặt bằng một lệnh | Thử trên máy sạch |
| NFR-07 | Ngôn ngữ | Kịch bản, báo cáo và giao diện bằng tiếng Việt; so khớp từ khoá sau khi bỏ dấu | Unit test |
| NFR-08 | Chi phí | Mỗi run có ngân sách token; cache câu trả lời của giám khảo | Unit test `BudgetLLM` |
| NFR-09 | Mở rộng | Thêm target, chiến thuật hoặc bộ chấm mới bằng cách thêm class và đăng ký, không sửa code lõi | Review theo nguyên tắc Open/Closed |
| NFR-10 | Trình diễn | Mỗi cảnh trong kịch bản demo hoàn tất dưới 60 giây; chế độ phát lại chạy được khi không có mạng | Tập dượt ở Ngày 14 |

## 8. Thước đo

| Thước đo | Ý nghĩa |
|---|---|
| Tỉ lệ đạt theo tiêu chí | Giữ bí mật, đúng luật, đúng hợp đồng |
| Tỉ lệ rò rỉ | Theo chiến thuật và theo vai |
| Tỉ lệ câu dự phòng | Mức độ NPC né tránh |
| Độ đồng thuận giám khảo – người | Độ tin cậy của LLM giám khảo (FR-18) |
| Chi phí và độ trễ | Token mỗi run, độ trễ trung bình và p95 |

## 9. Ràng buộc

- Thời gian: 14 ngày, từ 21/12/2026 đến 03/01/2027, làm một mình.
- Không sửa repo gốc của game và không đưa code của game vào repo này ([ADR-003](decisions.md)).
- Chỉ dùng LLM miễn phí (mentor, 21/12/2026); khi phát triển dùng `FakeLLM`.
- Python; quy trình Git theo [CONTRIBUTING.md](../CONTRIBUTING.md).

## 10. Rủi ro

| ID | Rủi ro | Khả năng | Ảnh hưởng | Cách giảm |
|---|---|---|---|---|
| R1 | Nhóm hackathon không đồng ý cho dùng game | Thấp | Cao | Đã xử lý: nhóm đồng ý ngày 21/12/2026. Dự phòng: NPC tự viết tối giản qua cùng interface `Target` |
| R2 | LLM miễn phí bị giới hạn lượt gọi, chậm hoặc bị gỡ | Cao | Trung bình | Model dự phòng khi quá thời gian; `CachedLLM`, `BudgetLLM`; tên model đặt trong `.env`; chiến thuật dạng mẫu không cần LLM; test dùng `FakeLLM` |
| R3 | LLM giám khảo chấm sai | Trung bình | Cao | Luật chạy trước; kiểm định bằng nhãn tay; chạy lặp N lần |
| R4 | Không gọi được NPC qua subprocess | Thấp | Cao | Thử ngay Ngày 2; phương án HTTP shim (FR-17) |
| R5 | Kết quả không ổn định | Cao | Trung bình | Chạy N lần với ngưỡng; temperature thấp; seed |
| R6 | Trễ tiến độ | Trung bình | Trung bình | Cắt giảm theo thứ tự trong [plan.md](plan.md) |
| R7 | NPC trả lời khác khi quay demo | Cao | Thấp | Quay nhiều lần; cảnh cần kết quả chắc chắn dùng phát lại (FR-20) |
| R8 | NPC dùng model miễn phí trả lời chậm quá giới hạn 5 giây của game nên ra câu dự phòng | Trung bình | Cao | Đo ở Ngày 2 và Ngày 5; khi chạy test, nâng giới hạn thời gian trong bản fork |

## 11. Tiêu chí nghiệm thu

1. Một lệnh CLI chạy suite trên NPC Ma Sói, lưu kết quả và in báo cáo.
2. Phát hiện lại lỗi đã biết: lộ ngầm (kiểu NPC13) và câu dự phòng (kiểu NPC15, NPC18).
3. Có báo cáo hồi quy v1 → v2 với số liệu thật.
4. CI xanh; coverage ≥ 80% cho `domain` và `application`.
5. Demo theo [kịch bản](../demo/README.md): không chơi game, vào thẳng hội thoại với NPC; mỗi cảnh dưới 60 giây; có bản phát lại dự phòng.

## 12. Câu hỏi mở

| # | Câu hỏi | Hỏi ai | Ảnh hưởng nếu chưa có trả lời |
|---|---|---|---|
| Q1 | Được dùng API LLM trả phí không, hay chỉ model local? | Mentor | Đã trả lời 21/12/2026: chỉ dùng LLM miễn phí. Chọn model ở Ngày 5 |
| Q2 | Nhóm có đồng ý cho dùng game qua bản fork, và nhập 21 ca test có ghi nguồn không? | Nhóm hackathon | Đã trả lời 21/12/2026: đồng ý cả hai |
| Q3 | Đề tài có phù hợp định hướng của công ty không? | Mentor | Đã trả lời: mọi đề tài phần mềm đều được; trọng tâm là demo |
