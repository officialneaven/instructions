# Plan và checkpoint — Git trước, triển khai cuốn chiếu

**Ngày:** 2026-10-19, Asia/Saigon. **Owner:** Architect/Lead trong phiên này; reviewer tách tác vụ, cùng model/runtime. **Phạm vi:** sửa bộ instruction, không triển khai một sản phẩm hoặc deploy production. Bản local đã đọc ngày 2026-10-19; base `main` tại `27c9a58`, remote `origin` của `officialneaven/instructions`.

## 1. Yêu cầu và cách hiểu

Nguồn: yêu cầu mới nhất của người dùng: kiểm Git → pull khi remote mới hơn → plan → recheck plan thêm một lượt → commit trên branch mới → push → triển khai phần 1, kiểm/commit xong mới sang phần 2.

| Mã | Yêu cầu và mở rộng để thực thi được |
|---|---|
| REQ-GIT-01 | Kiểm đúng repo/root, branch/upstream, working tree và remote; fetch rồi so sánh. Remote đi trước thì chỉ fast-forward khi an toàn. Local dirty/diverged không tự stash, reset, rebase hoặc ghi đè; xử lý blocker trong scope trước. |
| REQ-GIT-02 | Plan có thứ tự phần việc, owner, boundaries, dependencies, acceptance, checks và rủi ro; recheck thêm đúng một lượt trước baseline commit. Finding chặn chưa đóng thì sửa plan rồi xác minh closure, không coi đủ số lượt là PASS. |
| REQ-GIT-03 | Sau plan/recheck, tạo branch mới từ base đã đồng bộ, commit đúng plan và push branch; xác minh remote SHA trước implementation. Không commit plan lên main. |
| REQ-GIT-04 | WIP triển khai = 1 phần/TASK-ID. Có nhiều vai trò nhưng không mở nhiều phần implementation đồng thời; review/phân tích chỉ hỗ trợ phần hiện tại. Chỉ mở phần tiếp theo khi acceptance/checks, state và commit của phần trước đầy đủ. |
| REQ-GIT-05 | Mỗi phần commit riêng, chỉ stage owned paths và kiểm staged diff. Push checkpoint theo quyền/contract; trong nhiệm vụ này push từng checkpoint lên branch mới và xác minh SHA. Git checkpoint không thay QA/QC, merge hoặc deploy. |
| REQ-GIT-06 | Checkpoint ghi branch/base/HEAD, plan version/recheck, phần đang làm/tiếp theo, kiểm đã chạy, staged/uncommitted, remote SHA và blocker. Khi resume phải kiểm trạng thái thực tế; lỗi push không được báo đã lên remote. |

**5W:** What = cập nhật quy trình Git/cuốn chiếu; Where = repository instruction và nhánh mới; When = sau sync Git, trước mọi implementation; How = plan/recheck/commit-push baseline rồi ba phần tuần tự có checks; Who = Lead writer, reviewer chỉ đọc.

**3Q tại lập plan:** Missing = nội dung chuẩn cần tích hợp; Bottleneck = plan chưa recheck/chưa có remote baseline; OK = working tree sạch, fetch thành công, `HEAD...origin/main = 0/0`.

## 2. Plan thực hiện — không triển khai song song

| Phần | Output và file owner | Acceptance / kiểm | Trạng thái |
|---|---|---|---|
| P0 — baseline plan | Lead giữ file này và HTML tương ứng. Reviewer chỉ đọc, trả findings. Sau recheck tạo `docs/git-sequential-workflow-20261019`, commit/push plan. | Recheck thực tế, closure findings, checker tài liệu, commit chỉ chứa plan và render; remote SHA khớp HEAD. | ☑ Done — `efa3894` đã push và xác minh SHA remote |
| P1 — nguồn quy trình chung | Lead sửa `framework/CHU-TRINH-XAY-DUNG.md`, `framework/QUY-TRINH-MULTI-AGENT.md`, Architect `KY-NANG-DIEU-PHOI-REVIEW.md`, file này và HTML. | Một nơi định nghĩa Git gate có scope/ngoại lệ/cách thực thi/fail/evidence; loại mâu thuẫn cho phép nhiều phần build song song; không đổi các cổng nghiệm thu sản phẩm. Sync/check, xem diff, commit/push checkpoint. | ☑ Done — `2b1e5b2` đã kiểm/commit/push và so SHA remote trước P2 |
| P2 — lối vào và checkpoint | Lead sửa `AGENTS.md`, `README.md`, `skills/INPUT-PROTOCOL.md`, `skills/STATUS-TRACKER.md`, `docs/PROJECT-STATUS.md`, Platform `KY-NANG-RELEASE-OPERATIONS.md`, QC `skills/README.md` để xử lý đúng một link hỏng nền, file này và HTML. | Entry points dẫn về nguồn chung; checkpoint có Git/plan/part fields; mẫu trạng thái không giả product Done; catalogue QC chưa có file được ghi đúng là chưa có, không tạo proof/500 mục giả. Sync/check, review scoped diff, commit/push checkpoint. | ☑ Done — `da83d90` đã kiểm/commit/push và so SHA remote trước P3 |
| P3 — kiểm tích hợp và bàn giao | Lead cập nhật `docs/maintenance/README.md` và file này cùng HTML; reviewer đọc thay đổi toàn nhánh. | Review không còn finding chặn; sync/check/render thật; `git diff --check`, git clean sau commit; push và remote SHA đúng. Ghi commit/checks/giới hạn, bàn giao branch. | ☑ Done — `494483f` đã push, remote SHA khớp và working tree sạch |

Chỉ bắt đầu P1 sau P0 đã lên remote; P2 sau P1 được kiểm và commit; P3 sau P2 được kiểm và commit. Mỗi phần push trong nhiệm vụ này. Không merge main, deploy, sửa kho `-old/`, thay các luật UI hoặc dựng hệ thống orchestration tự động.

## 3. Recheck plan bổ sung

**Trạng thái:** ☑ Done — đã thực hiện đúng một lượt recheck bổ sung bởi reviewer `/root/video_review` (chỉ đọc, tách tác vụ/context, cùng model/runtime). Kết quả PASS, không có blocker về thứ tự hoặc phạm vi. Plan trước ghi kết quả có SHA-256 `631a094c9817506c6d91b1a53a289a23e5378151af0703822e9d1409f5909a99`.

Reviewer xác nhận P0 lên remote trước P1, WIP triển khai = 1, một writer, bảo toàn dirty/diverged, commit/push từng checkpoint và lỗi nền được công bố. Lưu ý phải đưa vào chuẩn P1: không force-push; push bị từ chối thì dừng và reconcile, không sửa lịch sử remote để vượt chặn. Đây là review plan/tài liệu, không phải nghiệm thu một sản phẩm.

## 4. Bằng chứng và checkpoint hiện hành

- Git preflight: `git fetch origin` thành công; `git status --short --branch` sạch trên `main...origin/main`; `git rev-list --left-right --count HEAD...origin/main` trả `0 0`. Không có remote commit mới để pull.
- Baseline plan: commit `efa3894a48f21bff32c6156d827bf88607e99b52`; đã push branch mới và so SHA remote với HEAD trước P1. Chỉ plan `.md/.html` nằm trong commit.
- Check tài liệu tại P0: 74 cặp, 330 links; có một lỗi nền ở QC skills README dẫn tới `CHECKLIST-500-LOI-TRINH-BAY-THONG-TIN.md` không tồn tại. File QC README đang sạch trong Git; lỗi không do plan mới. P2 sẽ thay dangling link bằng trạng thái thiếu tài liệu rõ ràng, không tự tạo catalogue mới. Các phần trước P2 phải báo lỗi nền còn mở, không ghi full checker PASS.
- Kiểm dự kiến theo repository: `python scripts/sync-md-html.py <files>`; `python scripts/check-docs.py`; `git diff --check`; kiểm staged diff; so sánh `HEAD` với SHA branch trên remote.
- Giới hạn: đây là task biên tập instruction. Build FE–BE–DB, runtime SaaS, production release và kiểm sau deploy không áp dụng; không phát `green_bug_free` cho sản phẩm.
- P1: commit `2b1e5b2c4250a14d5adbba65c941ed3ddcd96c0a` đã lên remote đúng SHA; working tree sạch trước P2. Sync 4 cặp và diff check đạt, checker có 74 cặp/332 links, chỉ còn đúng lỗi nền QC đã ghi; không tự gọi full checker PASS.
- P2: commit `da83d90e4059546cd285ffe308194bb5b4cf8e76` đã lên remote đúng SHA; working tree sạch trước P3. Sync/diff check đạt; checker toàn repo PASS: 74 cặp, 339 links, 8 skills entries, 59 archive hashes, 13 original reference mappings và 25 adaptation mappings. Template tracker HTML không tự đọc Git, checkpoint dẫn từ báo cáo hiện hành.
- P3 đã đóng: commit `494483fdef526d567b8bc71bd156add078f58c35` đã push, remote đúng SHA và working tree sạch sau checkpoint. Integration review `/root/video_review` PASS trên `main...da83d90`, không có blocker P1/P2. Review này kiểm instruction/ba checkpoint, không nghiệm thu runtime sản phẩm hoặc các dòng log cuối. Checker sau thêm index PASS: 74 cặp, 340 links, 8 skills entries, 59 archive hashes, 13 original reference mappings và 25 adaptation mappings; `git diff --check` đạt.
- Browser: đã mở 12 trang HTML thay đổi trên Chromium, mỗi trang ở 390 và 1440px; 24/24 checks không lỗi runtime/console, không overflow document, title hợp lệ. Đã xem ảnh phần GIT-01–08 desktop và plan mobile. Log/ảnh local ở `scripts/.qa-git-sequential/` (ignored, không coi là evidence đã push); kết quả tóm tắt nằm trong báo cáo này. Lượt thử harness đầu lỗi selector ID bắt đầu bằng số; đã sửa phép định vị bằng DOM ID và chạy lại đủ 24 checks, không sửa sản phẩm để né check.
- Next action: bàn giao branch `docs/git-sequential-workflow-20261019`. Bản ghi đóng này lưu kết quả checkpoint P3 đã xác minh; commit metadata chứa chính bản ghi được đọc từ Git HEAD/upstream sau khi tạo và push, không nhúng hash của chính nó hoặc mở phần implementation mới.

**3Q lúc đóng:** Missing = không còn phần implementation trong scope này; Bottleneck = không còn blocker của task, catalogue QC chưa có nguồn vẫn là giới hạn đã công bố; OK = plan/recheck/branch/push baseline và P1–P3 tuần tự có commit/remote proof, checks tài liệu đạt, `-old/` giữ nguyên. Chưa merge main hoặc deploy.

## 5. Review tích hợp và giới hạn kết luận

Reviewer xác nhận đúng thứ tự Git → plan/recheck → branch mới/push plan → một phần active → kiểm/state/commit; có xử lý dirty/diverged/push lỗi, không force-push; template giữ chưa khởi tạo và QC catalogue thiếu được ghi trung thực. Các SHA-256 nguồn đã review:

| Nguồn | SHA-256 |
|---|---|
| `framework/CHU-TRINH-XAY-DUNG.md` | `6d5886f8b0dcbb924d4ac4e533f0fdc8dfed65da1fb1a998b2503d888379eb29` |
| `framework/QUY-TRINH-MULTI-AGENT.md` | `29e15e11b411c0de925bc84e8b148862eae7a6a80334ecc5b5b37c058b74f03e` |
| `AGENTS.md` | `5a0377ffc61b265e48f617a0418a6f56c9ec4a174321b9deba5e9f3ece63c403` |
| `docs/PROJECT-STATUS.md` | `ed5bc0da08c1d7edd3630a2fa695cfe4f6b8232145970eda1423e43568494dc4` |

Không tạo pipeline tự enforce Git policy trong nhiệm vụ này; đây là instruction và bằng chứng đã làm theo thứ tự cho chính task tài liệu. Không merge main hoặc phát hành SaaS. Vòng/điểm kiểm sản phẩm trong các mẫu vẫn chờ dự án thật, không suy từ checker tài liệu sang `green_bug_free`.
