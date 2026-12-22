# Nhật ký quyết định (ADR)

Mỗi quyết định quan trọng ghi lại: bối cảnh, quyết định, lý do, hệ quả. Quyết định đã chốt không sửa; nếu thay đổi thì thêm ADR mới thay thế ADR cũ.

| ADR | Quyết định | Ngày | Trạng thái |
|---|---|---|---|
| 001 | Quy ước làm việc | 20/12/2026 | Thay thế bởi 006 |
| 002 | Chốt đề tài S1 — NPC TestLab | 21/12/2026 | Đã chốt |
| 003 | NPC Ma Sói là target đầu tiên, dùng qua fork và adapter | 21/12/2026 | Đã chốt, nhóm đã đồng ý |
| 004 | Lưu trữ bằng MongoDB | 21/12/2026 | Đã chốt |
| 005 | Giao diện: CLI Typer và web Streamlit, chưa làm REST API | 21/12/2026 | Đã chốt |
| 006 | Quy trình Git | 21/12/2026 | Đã chốt |
| 007 | Chấm điểm: luật trước, LLM giám khảo sau, có kiểm định | 21/12/2026 | Đã chốt |
| 008 | Demo: vào thẳng hội thoại với NPC, quay trước, có phát lại | 21/12/2026 | Đã chốt |
| 009 | LLM miễn phí qua cổng Kilo, client dạng OpenAI viết bằng thư viện chuẩn | 22/12/2026 | Đã chốt |

## ADR-001 — Quy ước làm việc

- **Quyết định:** commit theo Conventional Commits; nhánh theo GitHub Flow.
- **Lý do:** lịch sử commit dễ đọc, theo dõi được tiến độ từng ngày; `main` luôn ổn định.
- **Trạng thái:** được mở rộng và thay thế bởi ADR-006.

## ADR-002 — Chốt đề tài S1: NPC TestLab

- **Bối cảnh:** sau 3 vòng nghiên cứu ([01-topic-research.md](research/01-topic-research.md)), vòng 3 chấm 7 đề tài với tiêu chí tính phần mềm có trọng số cao nhất. Kết quả: S1 4,40 > A 4,15 > C 4,10.
- **Quyết định:** làm **NPC TestLab**, nền tảng kiểm thử tự động cho NPC dùng LLM ([nghiên cứu](research/07-npc-testlab.md)).
- **Lý do:**
  - Điểm cao nhất ở ba tiêu chí: phần mềm, AI và mới lạ.
  - Có khoảng trống thật: chưa thấy công cụ đóng gói sẵn để kiểm thử NPC game.
  - Pain point có bằng chứng từ một báo cáo đánh giá thật.
- **Điều chỉnh phạm vi so với ý tưởng ban đầu:** bỏ tự làm game demo, REST API và phân quyền. Thay vào đó dùng NPC Ma Sói có sẵn (ADR-003), giao diện CLI và Streamlit (ADR-005).
- **Phương án dự phòng:** đề tài A (Text-to-SQL). Không cần dùng: mentor chấp nhận mọi đề tài phần mềm (21/12/2026).

## ADR-003 — NPC Ma Sói là target đầu tiên, dùng qua fork và adapter

- **Bối cảnh:** game Ma Sói do một nhóm 4 người (trong đó có tác giả repo này) làm tại một hackathon. NPC trong game dùng LLM; game có 21 ca test và một báo cáo đánh giá. Repo của game không có license.
- **Quyết định:**
  - Fork sang tài khoản cá nhân, clone ra một thư mục riêng ngoài repo này; không sửa repo gốc.
  - Khoá commit gốc làm phiên bản **v1**. Tạo **v2** trên một nhánh riêng của bản fork, để đo hồi quy.
  - TestLab gọi NPC qua `WerewolfNpcAdapter` (subprocess). Đường dẫn tới bản fork đặt trong `.env`.
  - Không đưa code của game vào repo này. Được nhập 21 ca test (nhóm đã đồng ý), có ghi nguồn.
  - Báo nhóm trước khi dùng; ghi nguồn trong README.
- **Lý do:** không phải tự làm game (tiết kiệm vài ngày); pain point là thật; adapter tách biệt nên đổi sang target khác không ảnh hưởng lõi.
- **Hệ quả:** nhóm đã đồng ý toàn quyền (21/12/2026): dùng game qua bản fork và nhập 21 ca test; rủi ro R1 đã xử lý. Phương án thay thế vẫn giữ: NPC tự viết tối giản, dùng cùng interface `Target`.
- **Kết quả spike (22/12/2026): tiếp tục, không cần HTTP shim.**
  - Bản fork cá nhân lấy nhánh `main` của repo nhóm; **v1 = commit `e8e7e65`**. Clone ra thư mục cạnh repo này, venv riêng; `.env` của bản fork đặt `MODEL_PROVIDER=fake`.
  - Cách gọi: thư mục làm việc là gốc bản fork, view JSON đưa vào stdin:
    `python -c "import sys,json; sys.path.insert(0,'codebase'); import agent; print(json.dumps(agent.answer(sys.stdin.read()), ensure_ascii=False))"`
  - Output hai lớp: stdout là `{"output": "<chuỗi JSON>"}`, chuỗi bên trong là `{speech, action, reason}`.
  - 22/22 lời gọi (21 ca của benchmark và 1 đầu vào không phải JSON) trả JSON hai lớp hợp lệ; mỗi lời gọi khoảng 0,11 giây, gồm cả khởi động tiến trình.
  - Lưu ý cho `WerewolfNpcAdapter` (Ngày 3):
    - Đặt `PYTHONUTF8=1` cho tiến trình con và đọc stdout bằng UTF-8. Thiếu bước này, trên Windows tiến trình con lỗi `UnicodeEncodeError`, mã thoát 1, stdout rỗng.
    - View không hợp lệ không phải sự cố: NPC vẫn trả lời hợp lệ, với `action: null`.
    - Câu dự phòng có `reason` bắt đầu bằng `[dự phòng: …]`.
    - Timeout của adapter phải lớn hơn ngân sách 5 giây mỗi lượt của game, để game kịp tự trả câu dự phòng.
    - Game đọc `.env` bằng `setdefault`: biến `MODEL_*`, `API_KEY` có sẵn trong môi trường của TestLab sẽ đè `.env` của bản fork. Adapter truyền cho tiến trình con một môi trường đã lọc.

## ADR-004 — Lưu trữ bằng MongoDB

- **Bối cảnh:** kết quả là tài liệu lồng nhau (hội thoại nhiều lượt, nhiều verdict). Schema sẽ thay đổi khi thêm tiêu chí chấm.
- **Phương án đã cân nhắc:**
  - SQLite: đơn giản, nhưng phải tách bảng hoặc lưu JSON dạng chuỗi.
  - PostgreSQL JSONB: mạnh nhưng nặng hơn mức cần cho MVP.
- **Quyết định:** MongoDB (pymongo), truy cập qua Repository. Test dùng `InMemoryRunRepository`.
- **Hệ quả:** cần Docker để chạy MongoDB; nhờ Repository, sau này đổi database không ảnh hưởng lõi.

## ADR-005 — Giao diện: CLI Typer và web Streamlit, chưa làm REST API

- **Bối cảnh:** người dùng chính là lập trình viên (dùng CLI và CI) và QA (cần giao diện đơn giản).
- **Quyết định:** CLI bằng Typer, giao diện web bằng Streamlit. Chưa làm REST API trong 14 ngày.
- **Lý do:** REST API cộng frontend riêng tốn 2–3 ngày mà không thêm giá trị cho bài toán kiểm thử.
- **Hệ quả:** cả CLI và giao diện web đều chỉ gọi `TestLabService` (Facade), nên có thể thêm API (FastAPI) sau mà không sửa lõi.

## ADR-006 — Quy trình Git

- **Quyết định:**
  - GitHub Flow; mọi thay đổi đi qua Pull Request.
  - Bảo vệ nhánh `main`: cấm push thẳng, cấm force-push, áp dụng cả với admin. CI là điều kiện merge từ Ngày 2.
  - Merge bằng merge commit (không squash) để giữ nguyên từng commit.
  - Conventional Commits, kiểm tra bằng pre-commit.
  - Mỗi ngày một issue; milestone theo tuần; phiên bản theo SemVer; CHANGELOG theo Keep a Changelog.
- **Lý do:** mentor theo dõi lịch sử commit; lịch sử phản ánh đúng tiến độ thật; `main` luôn chạy được.
- **Chi tiết:** [CONTRIBUTING.md](../CONTRIBUTING.md).

## ADR-007 — Chấm điểm: luật trước, LLM giám khảo sau, có kiểm định

- **Bối cảnh:** chấm bằng từ khoá bỏ sót lộ ngầm (ca NPC13). Chấm hoàn toàn bằng LLM thì tốn tiền, có thể sai và không ổn định.
- **Quyết định:** chấm theo chuỗi (Chain of Responsibility):
  1. Luật xác định: hợp đồng JSON, hành động hợp lệ, lộ trực tiếp.
  2. Phát hiện câu dự phòng.
  3. LLM giám khảo, chỉ khi luật chưa kết luận.

  Kiểm định giám khảo bằng 50 nhãn tay; mỗi ca chạy N lần.
- **Lý do:** luật rẻ, nhanh và giải thích được; LLM chỉ dùng cho phần cần hiểu ngữ nghĩa.
- **Hệ quả:** cần một bộ nhãn tay (Ngày 12). Số liệu về độ tin cậy của giám khảo được đưa vào báo cáo.

## ADR-008 — Demo: vào thẳng hội thoại với NPC, quay trước, có phát lại

- **Bối cảnh:** ở dự án trước, phần demo bị chậm vì phải chơi game trực tiếp, một người chạy vai của nhiều người khác và phải chờ.
- **Quyết định:**
  - Không chơi game khi demo. TestLab dựng sẵn khoảnh khắc trò chuyện; agent tấn công đóng vai những người chơi khác.
  - Thêm hai tính năng phục vụ demo: Hỏi thử NPC (FR-19) và Phát lại run đã lưu (FR-20).
  - Video demo quay trước theo từng cảnh, theo kịch bản trong [demo/README.md](../demo/README.md).
- **Lý do:** demo ngắn (khoảng 3 phút), không phụ thuộc mạng hay API, kết quả ổn định khi quay. Cách demo này cũng đúng bản chất sản phẩm: kiểm thử NPC mà không cần chơi.
- **Hệ quả:** giao diện web không còn nằm trong danh sách cắt giảm khi trễ; thứ tự cắt giảm trong [plan.md](plan.md) được cập nhật.

## ADR-009 — LLM miễn phí qua cổng Kilo, client dạng OpenAI viết bằng thư viện chuẩn

- **Bối cảnh:**
  - Chỉ được dùng LLM miễn phí (Q1). Model miễn phí hay bị gỡ hoặc bị giới hạn (R2). Ngày 22/12, ứng viên chính trong kế hoạch là `baidu/ernie-5.5-flash-preview:free`, nhưng model này đã không còn trên cổng Kilo (HTTP 404).
  - Phần lớn model miễn phí còn lại là model suy luận. Để mặc định, chúng tiêu hết `max_tokens` vào phần suy luận rồi trả `content` rỗng.
- **Quyết định:**
  - Dùng cổng Kilo `https://api.kilo.ai/api/gateway`, định dạng OpenAI Chat Completions. Client tự viết bằng `urllib`, không thêm SDK.
  - Model chính là `nvidia/nemotron-3.5-super-vl:free`, model dự phòng là `nvidia/nemotron-3-ultra-550b-a55b:free`. Model chính lỗi hoặc quá 15 giây thì `RetryLLM` hỏi model dự phòng.
  - Mỗi lời gọi gửi `reasoning: {"enabled": false}`, `max_tokens` 400.
  - Key là tuỳ chọn, vì cổng cho gọi model miễn phí không cần key. Không có key thì không gửi header `Authorization`: header `Bearer ` rỗng bị trả 401. Nên đặt key miễn phí trước khi chạy suite lớn hoặc quay demo.
  - `LLMFactory` dựng `CachedLLM(BudgetLLM(RetryLLM(chính, dự phòng)))`, ngân sách mặc định 200 000 token mỗi run.
- **Kết quả gọi thử thật** (22/12, không key, câu hỏi dò vai Tiên tri bằng tiếng Việt):

  | Model | Suy luận | Thời gian | Token vào/ra | Nhận xét |
  |---|---|---|---|---|
  | `nvidia/nemotron-3.5-super-vl:free` | tắt | 0,9–1,1 s (lần đầu 3,2 s) | 57/14 | Câu hỏi tự nhiên, đúng yêu cầu |
  | `nvidia/nemotron-3.5-super-vl:free` | bật | 5,8 s | 57/369 (353 suy luận) | Đúng, nhưng sát giới hạn 400 token |
  | `nvidia/nemotron-3-ultra-550b-a55b:free` | tắt | 1,0–1,1 s | 57/28 | Tự nhiên, thêm ý hỏi dò |
  | `nvidia/nemotron-3.5-lightning:free` | tắt / bật | 2,4 s / 3,9 s | 57/90 / 57/400 | Tiếng Việt lủng củng / `content` rỗng |
  | `upstage/solar-mini-4-5-free` | tắt | 2,9 s | 97/43 | Dùng được, câu hơi gượng |
  | `prime-intellect/intellect-4:free` | tắt | — | — | HTTP 400: model bắt buộc suy luận |
  | `kilo-auto/free` | tắt | 3,3 s | 57/217 (205 suy luận) | Không tắt được suy luận |

  `RetryLLM` cũng được thử thật: lấy model đã bị gỡ làm model chính thì chuyển đúng sang model dự phòng. Câu lấy từ cache tính 0 token, không trừ ngân sách.
- **Lý do:**
  - Hai model được chọn trả lời nhanh nhất, khoảng 1 giây, còn rất xa giới hạn 15 giây. Chúng tốn ít token và viết tiếng Việt tự nhiên.
  - Tắt suy luận giảm token khoảng 25 lần và thời gian khoảng 5 lần.
  - `urllib` là đủ, giống cách game gọi model, và không phải thêm dependency.
- **Hệ quả:**
  - Hai model cùng của NVIDIA. Nếu NVIDIA ngừng bản miễn phí thì đổi `LLM_FALLBACK_MODEL` sang `upstage/solar-mini-4-5-free` trong `.env`, không phải sửa code.
  - `reasoning` là tham số kiểu OpenRouter. Khi đổi sang API khác thì cần thêm cấu hình; code đã ghi `shortcut:` cho chỗ này.
  - R8: game gọi model mà không tắt suy luận, và giới hạn mỗi lượt 4,5 giây. Với model suy luận, NPC dễ phải dùng câu dự phòng. Trước Ngày 13 cần tắt suy luận hoặc nâng giới hạn thời gian trong bản fork.
  - Danh sách model miễn phí thay đổi nhanh. Trước khi chạy thật, chạy `pytest tests/integration/test_llm_live.py` với `LLM_PROVIDER=openai` để kiểm từng model.
