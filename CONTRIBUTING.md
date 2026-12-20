# Quy ước làm việc

Tài liệu này là "luật" của dự án. Mọi commit, branch và dòng code đều tuân theo các quy ước dưới đây.

## 1. Commit — Conventional Commits

Cú pháp:

```
<type>(<phạm vi>): <mô tả ngắn>
```

| Type | Dùng khi |
|---|---|
| `feat` | Thêm tính năng mới |
| `fix` | Sửa lỗi |
| `docs` | Chỉ thay đổi tài liệu |
| `test` | Thêm hoặc sửa test |
| `refactor` | Sắp xếp lại code, không đổi hành vi |
| `chore` | Cấu hình, công cụ, dependency |

Quy tắc:

- Mỗi commit chỉ chứa **một** thay đổi có ý nghĩa, không gộp "update code".
- Mô tả ngắn gọn, nói rõ commit làm gì (không quá 72 ký tự).
- Mỗi ngày làm việc có ít nhất một commit phản ánh tiến độ.
- Không commit secret (API key, mật khẩu) — dùng file `.env` (đã nằm trong `.gitignore`).

Ví dụ:

```
docs(research): nghiên cứu và đánh giá 10 đề tài
feat(sql): sinh câu truy vấn từ câu hỏi tiếng Việt
fix(api): xử lý khi LLM trả về kết quả rỗng
test(validator): thêm test chặn câu lệnh DROP/DELETE
```

## 2. Branch — GitHub Flow

- `main` luôn ở trạng thái chạy được.
- Mỗi tính năng làm trên một branch riêng: `feature/<tên>`, `fix/<tên>`, `docs/<tên>`.
- Gộp vào `main` qua Pull Request, có mô tả thay đổi.

## 3. Code style (áp dụng khi bắt đầu code)

- Tuân thủ PEP 8, kiểm tra bằng `ruff`.
- Có type hints cho hàm public.
- Đặt tên rõ nghĩa; mỗi hàm làm một việc.
- Logic chính phải có unit test (`pytest`).
- Áp dụng SOLID; dùng design pattern khi giải quyết vấn đề thật, ghi lý do trong tài liệu.

## 4. Tài liệu

| Vị trí | Nội dung |
|---|---|
| `docs/research/` | Nghiên cứu đề tài, sản phẩm tương tự |
| `docs/decisions.md` | Nhật ký quyết định kỹ thuật và lý do |
| `docs/mindmap/` | Mindmap top-down (XMind + ảnh PNG) |
