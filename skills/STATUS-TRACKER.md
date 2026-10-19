# Quy cách — File HTML theo dõi tình trạng công việc (Architect generate)

> **Ba Danny chốt 2026-10-16:** Architect phải generate file HTML để **theo dõi tình trạng công việc liên tục**. Đây là "bảng điều khiển" duy nhất — nhìn vào là biết việc nào đang ở đâu, ai chịu trách nhiệm, điểm số ra sao, cái gì đang nghẽn.

## 1. Khi nào tạo / cập nhật

- **Tạo mới** khi bắt đầu một chu trình/vòng: copy từ `skills/status-tracker-template.html`, điền dữ liệu của phạm vi lần này, lưu vào thư mục báo cáo của dự án.
- **Cập nhật liên tục:** mỗi khi có điểm chấm mới, blocker mới/giải quyết xong, hoặc qua cổng. Không để trạng thái cũ quá 1 vòng (G-AR-02).
- File là HTML độc lập (mở bằng browser là xem được, không cần server).

## 2. Nội dung bắt buộc

### Bảng 1 — Đầu việc
| Cột | Nội dung |
|---|---|
| Đầu việc | Tên + mã (REQ-ID / TASK-ID) |
| 5W | What / Where / When / How / Who (tóm tắt) |
| 3Q | Missing / Bottleneck / OK (cập nhật mới nhất) |
| Owner | Role + tên người chịu trách nhiệm |
| Trạng thái | `☐ Not done` / `◐ Doing` / `☑ Done` (Done = có bằng chứng). Thêm tag khi cần: `[BLOCKED]` (ghi rõ blocker + ai gỡ), `[SUPERSEDED]` (ghi bản thay thế). Phân biệt `verified` (đã kiểm) và `released` (đã lên production) — không gộp (reconcile GOV-06, 2026-10-16) |
| Bằng chứng | Link tới file/log/ảnh |

### Bảng 2 — Điểm các role (theo [GATING-ARCHITECT](GATING-ARCHITECT.html))
| Cột | Nội dung |
|---|---|
| Role | BA / Data / BE / FE / QC / Security / Platform |
| Tiêu chí | Mã tiêu chí (G-BA-01…) |
| Tự chấm | Điểm role tự chấm |
| Architect chấm | Điểm Architect chấm độc lập |
| Chênh lệch | Tô đỏ nếu lệch >1 bậc |
| Bằng chứng | Link |

### Bảng 3 — Blocker
| Cột | Nội dung |
|---|---|
| Blocker | Mô tả ngắn |
| Chặn việc gì | TASK-ID bị ảnh hưởng |
| Người gỡ | Tên cụ thể |
| Từ khi nào | Ngày phát sinh — quá 2 vòng thì leo thang báo ba (G-AR-03) |

## 3. Gating

- ☐ Not done — **G-TR-01:** Tracker được tạo ngay khi chu trình bắt đầu, trước khi chia việc.
- ☐ Not done — **G-TR-02:** Mọi đầu việc trong tracker đều có đủ 5W+3Q; thiếu thì không được chuyển `◐ Doing`.
- ☐ Not done — **G-TR-03:** Mọi điểm số đều có link bằng chứng; điểm không bằng chứng bị gạch.
- ☐ Not done — **G-TR-04:** Blocker quá 2 vòng có ghi rõ phương án leo thang.

## 4. Template

`skills/status-tracker-template.html` là file HTML viết tay (không sinh từ .md — xem quy ước trong `00-QUY-TRINH-DONG-BO-MD-HTML.md`). Architect copy và điền khối `TRACKER_DATA` bằng JSON của dự án; trang tự render 3 bảng + tổng điểm.

## 5. Checkpoint Git/plan và phần đang triển khai

Theo [Git checkpoint và thực thi cuốn chiếu](../framework/CHU-TRINH-XAY-DUNG.html#7-git-checkpoint-va-thuc-thi-cuon-chieu), nguồn trạng thái/báo cáo hiện hành phải ghi:

| Nhóm | Trường cần đối chiếu thực tế |
|---|---|
| Git preflight | Repo, base/upstream/remote, working tree, fetch/ahead-behind và kết quả fast-forward hoặc lý do không cần pull |
| Plan baseline | Path/version, lượt recheck bổ sung/reviewer/findings, branch mới, plan commit và remote SHA đã xác minh |
| Cuốn chiếu | Thứ tự phần việc; phần hiện tại duy nhất và owner; phần đã đóng và phần tiếp theo |
| Checkpoint | Checks/evidence, commit từng phần, staged/uncommitted, push/remote status, blocker/owner/next action |

Tracker dẫn link đến checkpoint này từ dòng task/evidence; không tự tạo một nguồn trạng thái Git khác. Template HTML hiện chỉ render các trường JSON đã định nghĩa, không tự đọc Git hoặc tự có bảng checkpoint mới. Có thể lưu checkpoint trong [PROJECT-STATUS](../docs/PROJECT-STATUS.html) hoặc báo cáo Architect, render Markdown rồi liên kết vào tracker.

Không chuyển phần tiếp theo sang Doing nếu phần trước chưa kiểm/commit theo GIT-06; push còn là điều kiện khi contract yêu cầu. Thiếu quyền/mạng không được ghi remote đã đồng bộ. `☑ Done` của part và commit/push không tự là sản phẩm released.
