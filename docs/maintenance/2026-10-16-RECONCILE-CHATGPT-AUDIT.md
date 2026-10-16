# Reconcile audit ChatGPT full-system — bảng quyết định (2026-10-16)

Nguồn: `~/workspace/chatgpt-full-audit-2026-10-16.md` (Engineering Audit — officialneaven/instructions, 144 dòng, 20KB).
Ủy quyền: ba nói "con đọc và quyết" (2026-10-16 11:02). Nguyên tắc: **luật nhà ba đã chốt thì giữ**, chỉ bổ sung phạm vi/ngoại lệ theo C14; mâu thuẫn quy trình thì con quyết; mọi quyết định ghi ở đây để ba đảo ngược khi cần.

## P0 — đã xử lý

| ID | Vấn đề | Quyết định | File đổi |
|---|---|---|---|
| GOV-01 | Drive vs repo ai là canonical | **GIỮ** luật hai nguồn của ba; bổ sung C15: phiên bản áp dụng = ngày đồng bộ mirror local, task ghi ngày mirror đã đọc | AGENTS.md |
| GOV-02 | 10 vòng sạch vs dừng khi hết findings vs LAP-10X | **Reconcile:** task vẫn đủ 10 vòng; hết findings → dừng fix-cycle, các vòng còn lại thành vòng hồi quy/edge | QUY-TRINH-AUDIT-THEO-VONG.md |
| GOV-03 | ≤3 câu hỏi vs risk-based | **Theo gợi ý của ChatGPT:** 3 = cỡ batch/đợt giao tiếp; câu hỏi critical/blocker luôn được hỏi | INPUT-PROTOCOL.md, AGENTS.md C12 |
| GOV-04 | Ownership thiếu BT-CC-06/07, BT-ARC-06 | **Đã sửa trước** (push 2026-10-16 ~11:00) | RULE-OWNERSHIP.md |
| FE-01 | Cấm scroll trang (BT-PG-06) | **GIỮ luật nhà**; thêm ngoại lệ: trang đọc (blog/article/docs) dùng document scroll bình thường | KY-NANG-PAGE-CONTRACT.md |
| FE-02 | Truncate vs bảo toàn thông tin | **GIỮ luật nhà**; thêm: thông tin quyết định (giá/tên/CTA/trạng thái) không bao giờ truncate | KY-NANG-COMPONENT-CONTRACT.md |
| FE-03 | Lưới 20px sai số học + cứng nhắc | **GIỮ luật nhà** (đã sửa 91→96); thêm phạm vi: hoạch định tỉ lệ tại breakpoint, không thay responsive CSS | KY-NANG-CAN-CHINH.md |
| SEC-01 | Agent isolation chưa rõ | Bổ sung: secret theo lease + thu hồi; hành động không đảo ngược cần human approve | KY-NANG-SECURITY-REVIEW.md |
| QC-01 | Test tự chứng nhận sửa của mình | Bổ sung: evidence gắn build hash/version; người build không tự approve release | QUY-TRINH-AUDIT-THEO-VONG.md |
| REL-01 | Gates declarative | **Ghi nhận** — đã thừa nhận trong DANH-GIA-ONE-SHOT; không đổi doc | — |

## P1 — đã xử lý

| ID | Vấn đề | Quyết định | File đổi |
|---|---|---|---|
| ENG-01 | BE-03 "lưu mọi output" | **Đã được SAAS-10 xử lý từ trước** ("không đồng nhất lưu mọi output với lưu vô hạn dữ liệu nhạy cảm"); không đổi | — |
| ENG-02 | G-DT-01 bắt rollback mọi migration | Ưu tiên expand-contract + forward-compatible; rollback chỉ khi đã test + có backup/recovery plan | GATING-ARCHITECT.md |
| FE-04 | Animate bắt buộc mọi show/appear | **GIỮ luật nhà** (BT-CP-10); thêm: motion phục vụ nhận biết trạng thái; không animate lại toàn list khi 1 item đổi | KY-NANG-COMPONENT-CONTRACT.md |
| FE-05 | Rule-of-5 cứng nhắc | **GIỮ luật nhà**; thêm ngoại lệ: an toàn/hành động chờ/trạng thái khẩn được vượt 5 | FE-INFORMATION-HIERARCHY.md |
| FE-06 | id/class bắt buộc mọi block | **GIỮ luật nhà** (BT-CP-07); thêm: ưu tiên semantic HTML trước | KY-NANG-COMPONENT-CONTRACT.md |
| FE-07 | Audit bằng grep vs AST | Grep = tạm thời; thay dần bằng Stylelint/token validator | FE-ONE-SHOT-FRAMEWORK.md |
| ENG-03 | One-feature-at-a-time khóa throughput | **GIỮ luật của ba** (WIP limit = 1 tự nó đã là WIP limit); không đổi | — |
| GOV-05 | C14 không áp nhất quán | Đợt này đã bổ sung phạm vi/ngoại lệ cho mọi luật nhà mới (BT-CC-06/07, BT-PG-06, BT-CP-07/08/10/11, rule-of-5) | nhiều file |
| QA-02 | Checklist 500 mục quá tải | Bộ 500 = catalogue chọn theo rủi ro, không phải suite bắt buộc | QCAgent/skills/README.md |
| GOV-06 | ☐/☑ hai trạng thái mất thông tin | Thêm tag [BLOCKED]/[SUPERSEDED]; phân biệt verified vs released | STATUS-TRACKER.md |
| GOV-07 | roundXX/LAP-10X/audit_N ghi trùng | **Hoãn** — ghi nhận trùng lặp; chưa tách event store (việc lớn, cần ba duyệt scope) | — |
| SPECS-01 | "dưới 5 tap" mơ hồ | Rõ nghĩa: <5 tap ⟺ ≤4 tap | ke-hoach-hoa-don-60-giay.md |
| DATA-01 | Thiếu golden vertical slice | **Ghi nhận** — đã thừa nhận trong DANH-GIA-ONE-SHOT; không đổi | — |

## P2 — đã xử lý

| ID | Vấn đề | Quyết định | File đổi |
|---|---|---|---|
| FE-08 | BT-CP-11 cỡ card tĩnh | **GIỮ luật nhà**; rõ nghĩa: ~6 là ngân sách variant, variant mới thay variant cũ | KY-NANG-COMPONENT-CONTRACT.md |
| QA-03 | Screenshot coverage cố định | **Đã có** ma trận BT-CC-05 (320/375/768/1440, text 200%, themes); không đổi | — |
| SEC-02 | .env vs secret store mơ hồ | `.env` chỉ cho dev/local tooling; production dùng vault + rotation | AGENTS.md C9 |

## 4 đề xuất cũ (đợt ChatGPT đầu) — quyết đợt này

| Đề xuất | Quyết định |
|---|---|
| Thay LAP-10X bằng adaptive/risk-based | **TỪ CHỐI thay thế** — LAP-10X là luật lõi của ba; đã reconcile qua GOV-02 (vòng sau hết findings thành vòng hồi quy) |
| `green_bug_free` → `verified_for_release` + residual risks | **Giữ tên gọi của ba, sửa ngữ nghĩa:** `green_bug_free` = mọi cổng pass có bằng chứng + residual risks đã log + ba chấp nhận release |
| Demote chấm 1–5 thành advisory | **Giữ chấm điểm + làm rõ:** điểm 1–5 là diagnostic; gates pass/fail mới quyết định release; điểm <3 luôn kéo review lại gate |
| Mobile parity = parity thông tin/chức năng | **CHẤP NHẬN** — ghi định nghĩa vào luật convert |

## Chưa làm (cần việc lớn / ba duyệt scope)

- GOV-07: event store thống nhất (thay roundXX/LAP-10X/audit_N rời rạc)
- Backlog ChatGPT: RULE-001 registry machine-readable, APP-001 vertical slice chạy thật, SEC-001 sandbox runtime
