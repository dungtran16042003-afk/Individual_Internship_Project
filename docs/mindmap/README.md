# Mindmap top-down

Đi từ mục tiêu xuống chi tiết: vấn đề → người dùng → tính năng → kiến trúc → kỹ thuật → đo lường → kế hoạch → demo → rủi ro.

- **File XMind:** [npc-testlab.xmind](npc-testlab.xmind). Mở bằng XMind để chỉnh sửa; xuất ảnh thành `npc-testlab.png` trong thư mục này.
- **Bản xem nhanh** (Mermaid, GitHub tự vẽ):

```mermaid
mindmap
  root((NPC TestLab))
    Vấn đề
      Kiểm thử NPC bằng tay, một lượt
      Lộ ngầm và bịa sự kiện khó bắt
      Câu dự phòng che lỗi
      Không đo được hồi quy
      Bằng chứng từ game Ma Sói
    Người dùng
      Lập trình viên game AI
      QA game
    Tính năng
      MVP v0.1.0
        Adapter NPC Ma Sói
        Sinh kịch bản
        Tấn công nhiều lượt
        Chấm bằng luật
        CLI
      v1.0.0
        LLM giám khảo
        Chạy lặp N lần
        Báo cáo hồi quy
        Giao diện web
        GitHub Action mẫu
        Hỏi thử NPC và phát lại
    Kiến trúc
      Domain
      Application
      Infrastructure
      Interface CLI và Web
    Kỹ thuật phần mềm
      SOLID
      10 design pattern
      Unit test và CI
      GitHub Flow
    Đo lường
      Tỉ lệ đạt
      Tỉ lệ rò rỉ
      Tỉ lệ câu dự phòng
      Đồng thuận giám khảo và người
      Chi phí và độ trễ
    Kế hoạch 14 ngày
      Tuần 1 MVP v0.1.0
      Tuần 2 v1.0.0
    Demo
      Luật chơi 1–2 câu
      Hỏi thử NPC
      Chạy bộ test tự động
      So sánh v1 và v2
      Quay video từng cảnh
    Rủi ro
      Chi phí API
      Giám khảo chấm sai
      Phụ thuộc game của nhóm
```

| Nhánh | Tài liệu chi tiết |
|---|---|
| Vấn đề, người dùng | [Nghiên cứu S1](../research/07-npc-testlab.md) |
| Tính năng, đo lường, rủi ro | [Đặc tả yêu cầu](../requirements.md) |
| Kiến trúc, kỹ thuật phần mềm | [Kiến trúc](../architecture.md) |
| Kế hoạch | [Kế hoạch 14 ngày](../plan.md) |
| Demo | [Kịch bản demo](../../demo/README.md) |
