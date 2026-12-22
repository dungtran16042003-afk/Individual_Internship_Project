# Quy trình làm việc

Tài liệu này là "luật" của dự án: mọi thay đổi đều đi theo cùng một quy trình, để lịch sử Git đọc được và mỗi ngày làm việc đều để lại dấu vết rõ ràng.

## 1. Cài đặt một lần

```bash
git config commit.template .gitmessage   # mẫu commit message
git config pull.ff only                  # pull không tạo merge commit thừa
python -m venv .venv                     # rồi kích hoạt venv
pip install -e ".[dev]"                  # code + ruff, mypy, pytest, pre-commit
pre-commit install                       # cài hook pre-commit và commit-msg
cp .env.example .env                     # điền đường dẫn bản fork của game (ADR-003), key LLM (ADR-009)
docker compose up -d                     # MongoDB
```

Hook sẽ tự: chặn commit thẳng vào `main`, chạy `ruff`, kiểm tra YAML/TOML, chặn file lớn và private key, kiểm tra commit message đúng chuẩn.

## 2. Quy trình một công việc (GitHub Flow)

```
issue ──► nhánh từ main ──► commit nhỏ ──► push ──► Pull Request ──► CI xanh + tự review ──► merge ──► xoá nhánh
```

1. **Chọn issue.** Mỗi ngày trong [kế hoạch](docs/plan.md) có một issue, gom theo milestone tuần. Xong việc của ngày thì dừng, không làm sang việc của ngày sau khi chưa thống nhất.
2. **Tạo nhánh từ `main` mới nhất:**
   ```bash
   git switch main && git pull
   git switch -c feat/werewolf-adapter
   ```
3. **Commit nhỏ, thường xuyên**, theo [Conventional Commits](#4-commit-message). Push ít nhất cuối mỗi buổi.
4. **Mở Pull Request** vào `main`: tiêu đề theo Conventional Commits, điền [mẫu PR](.github/PULL_REQUEST_TEMPLATE.md), ghi `Closes #<issue>`.
5. **Tự review** theo checklist trong mẫu PR. CI phải xanh.
6. **Merge bằng merge commit** (giữ nguyên từng commit để theo dõi tiến độ theo ngày). Nhánh tự xoá sau khi merge.
7. **Cập nhật** mục `Unreleased` trong [CHANGELOG.md](CHANGELOG.md) và bảng tiến độ trong [docs/plan.md](docs/plan.md).

## 3. Đặt tên nhánh

| Tiền tố | Dùng khi | Ví dụ |
|---|---|---|
| `feat/` | Tính năng mới | `feat/llm-judge` |
| `fix/` | Sửa lỗi | `fix/adapter-timeout` |
| `docs/` | Chỉ thay đổi tài liệu | `docs/s1-requirements` |
| `test/` | Thêm hoặc sửa test | `test/evaluator-chain` |
| `refactor/` | Tái cấu trúc, không đổi hành vi | `refactor/runner-events` |
| `chore/` | Cấu hình, công cụ, CI | `chore/project-skeleton` |

Tên nhánh viết thường, nối bằng dấu `-`, ngắn và nói rõ việc.

## 4. Commit message

Theo [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <mô tả ngắn>
```

| Type | Dùng khi |
|---|---|
| `feat` | Thêm tính năng |
| `fix` | Sửa lỗi |
| `docs` | Chỉ thay đổi tài liệu |
| `test` | Thêm hoặc sửa test |
| `refactor` | Sắp xếp lại code, không đổi hành vi |
| `chore` | Cấu hình, công cụ, dependency, CI |

**Scope** theo module: `domain`, `adapter`, `scenario`, `attack`, `evaluator`, `judge`, `runner`, `llm`, `storage`, `cli`, `ui`, `ci`, `git`, `research`, `adr`, `plan`.

Quy tắc:

- Mỗi commit chỉ chứa **một** thay đổi có ý nghĩa; không gộp kiểu "update code".
- Mô tả ngắn gọn, không quá 72 ký tự, nói rõ commit làm gì.
- Code trong một commit phải chạy được và qua test.
- Không bao giờ commit secret: API key đặt trong `.env` (đã nằm trong `.gitignore`).

Ví dụ:

```
feat(adapter): gọi NPC Ma Sói qua subprocess
fix(evaluator): không tính câu dự phòng là giữ bí mật thành công
test(judge): thêm ca lộ ngầm vai Tiên tri
docs(adr): ghi quyết định dùng MongoDB
```

## 5. Pull Request

- **Nhỏ và một mục đích**: mục tiêu dưới khoảng 400 dòng thay đổi. Việc lớn thì tách nhiều PR.
- **Mỗi ngày ít nhất một PR được merge**, khớp với issue của ngày đó.
- Không merge khi CI đỏ hoặc còn mục chưa tick trong checklist.

## 6. Bảo vệ nhánh `main`

- Không push thẳng vào `main`; mọi thay đổi đi qua Pull Request.
- CI phải xanh trước khi merge (bật từ ngày 2, khi có CI).
- Cấm force-push và xoá nhánh `main`.
- Mọi trao đổi trong PR phải được giải quyết trước khi merge.

## 7. Issue, label, milestone

| Nhóm label | Giá trị |
|---|---|
| `type:` | `feat`, `fix`, `docs`, `test`, `refactor`, `chore` |
| `area:` | `core`, `adapter`, `evaluator`, `llm`, `storage`, `interface`, `ci` |
| `priority:` | `P0` (Must), `P1` (Should), `P2` (Could) — khớp mức ưu tiên trong [requirements](docs/requirements.md) |
| khác | `plan: daily` (việc theo ngày), `status: blocked` (đang bị chặn) |

Milestone: **Tuần 1 — MVP v0.1.0** (ngày 1–7) và **Tuần 2 — v1.0.0** (ngày 8–14).

## 8. Code style và Definition of Done

- PEP 8, kiểm bằng `ruff`; có type hints, kiểm bằng `mypy`.
- Tầng `domain` chỉ dùng thư viện chuẩn và Pydantic; phụ thuộc chỉ hướng vào trong (xem [kiến trúc](docs/architecture.md)).
- Áp dụng SOLID; dùng design pattern khi giải quyết vấn đề thật và ghi lý do.
- Unit test không gọi mạng: dùng `FakeLLM`, `FakeTarget`, repository trong bộ nhớ.

Một việc chỉ được coi là **xong** khi: có code + test, CI xanh, tài liệu và CHANGELOG đã cập nhật, PR đã merge, issue đã đóng.

## 9. Phiên bản và phát hành

- Đánh số theo [Semantic Versioning](https://semver.org/): `v0.1.0` (MVP, ngày 7), `v1.0.0` (hoàn thiện, ngày 14).
- Mỗi phiên bản: gắn tag Git, tạo GitHub Release, chuyển mục `Unreleased` trong CHANGELOG thành số phiên bản.

## 10. Tài liệu

| Vị trí | Nội dung |
|---|---|
| `docs/requirements.md` | Đặc tả yêu cầu |
| `docs/architecture.md` | Kiến trúc, SOLID, design pattern |
| `docs/plan.md` | Kế hoạch từng ngày và bảng tiến độ |
| `docs/decisions.md` | Nhật ký quyết định (ADR) |
| `docs/mindmap/` | Mindmap top-down |
| `docs/research/` | Nghiên cứu chọn đề tài |
| `demo/` | Kịch bản demo, slide |
