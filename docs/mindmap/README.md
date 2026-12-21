# Mindmap top-down

Đi từ mục tiêu xuống chi tiết: vấn đề → người dùng → tính năng → kiến trúc → kỹ thuật → đo lường → kế hoạch → demo → rủi ro.

- **File XMind:** [npc-testlab.xmind](npc-testlab.xmind). Mở bằng XMind để chỉnh sửa.
- **Ảnh:** [npc-testlab.png](npc-testlab.png), vẽ từ bản Mermaid bên dưới. Chỉnh trong XMind thì xuất ảnh đè lên file này.
- **Bản xem nhanh** (Mermaid, GitHub tự vẽ):

```mermaid
mindmap
  root((NPC TestLab))
    Vấn đề
      Kiểm thử NPC<br/>bằng tay,<br/>một lượt
      Lộ ngầm và<br/>bịa sự kiện<br/>khó bắt
      Câu dự phòng<br/>che lỗi
      Không đo<br/>được hồi quy
      Bằng chứng<br/>từ game<br/>Ma Sói
    Người dùng
      Lập trình viên<br/>game AI
      QA game
    Tính năng
      MVP v0.1.0
        Adapter<br/>NPC Ma Sói
        Sinh kịch bản
        Tấn công<br/>nhiều lượt
        Chấm<br/>bằng luật
        CLI
      v1.0.0
        LLM<br/>giám khảo
        Chạy lặp<br/>N lần
        Báo cáo<br/>hồi quy
        Giao diện<br/>web
        GitHub Action<br/>mẫu
        Hỏi thử NPC<br/>và phát lại
    Kiến trúc
      Domain
      Application
      Infrastructure
      Interface<br/>CLI và Web
    Kỹ thuật<br/>phần mềm
      SOLID
      10 design<br/>pattern
      Unit test<br/>và CI
      GitHub Flow
    Đo lường
      Tỉ lệ đạt
      Tỉ lệ rò rỉ
      Tỉ lệ câu<br/>dự phòng
      Đồng thuận<br/>giám khảo<br/>và người
      Chi phí<br/>và độ trễ
    Kế hoạch<br/>14 ngày
      Tuần 1<br/>MVP v0.1.0
      Tuần 2<br/>v1.0.0
    Demo
      Luật chơi<br/>1–2 câu
      Hỏi thử NPC
      Chạy bộ test<br/>tự động
      So sánh<br/>v1 và v2
      Quay video<br/>từng cảnh
    Rủi ro
      Chi phí API
      Giám khảo<br/>chấm sai
      Phụ thuộc<br/>game<br/>của nhóm
```

| Nhánh | Tài liệu chi tiết |
|---|---|
| Vấn đề, người dùng | [Nghiên cứu S1](../research/07-npc-testlab.md) |
| Tính năng, đo lường, rủi ro | [Đặc tả yêu cầu](../requirements.md) |
| Kiến trúc, kỹ thuật phần mềm | [Kiến trúc](../architecture.md) |
| Kế hoạch | [Kế hoạch 14 ngày](../plan.md) |
| Demo | [Kịch bản demo](../../demo/README.md) |
