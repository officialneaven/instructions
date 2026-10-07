# HR29 — TÀI LIỆU CHUẨN

**Ngày tạo:** 2026-10-01

---

## 0. `FE-INFORMATION-HIERARCHY.md` — BÀI TOÁN TRÌNH BÀY THÔNG TIN (đọc trước tiên)

> **Câu hỏi trả lời:** Trong 100 thông tin, đâu là 12 thông tin đáng hiển thị?
> Layout phải phục vụ **câu hỏi của người dùng** — không phục vụ cấu trúc dữ liệu.

| Phần | Nội dung |
|---|---|
| **PHẦN 1** | 4 tầng thông tin (Hero · KPI · List · Detail) · 3 câu hỏi phân loại |
| **PHẦN 2** | Thang chấm điểm 0–10 · Ngưỡng xếp tầng · **Giới hạn cứng**: 1 Hero · 4 KPI · 8 cột · 4 tab · 8 field · 3 nút |
| **PHẦN 3** | **Mô hình 5s / 30s / 5p** · 4 câu hỏi bắt buộc trong 5 giây · Thang chi tiết theo độ dài · Quy trình sửa 5 bước |
| **PHẦN 4** | **Triệt tiêu thao tác**: 0 click xem tổng quan · 1 click xem chi tiết · 2 click sửa · 7 cách cắt click · Ctrl+K · Người dùng càng dùng càng hiểu |
| **PHẦN 5** | Cây phân rã · Bảng điều hướng chéo · Ma trận Grid/List/Detail · **Thứ tự ưu tiên 4 cột đầu** · Phân bổ % không gian · Xử lý danh sách dài |
| **PHẦN 6** | Ví dụ "Quản lý Nguồn lực công ty" — bảng phân tầng 5 nhóm + 3 ca chi tiết (Tài sản / Nhân lực / Lịch) |
| **PHẦN 7** | **Bộ 50 câu hỏi × 5 màn hình** (Dashboard · Nhân viên · Tài sản · Lịch · Cài đặt) → mỗi câu gắn "ra layout" |
| **PHẦN 8** | 5 checklist đo lường · Công thức tự chấm điểm · Áp dụng ngược vào code hiện có |

**10 quy tắc vàng** ở cuối file — in ra dán cạnh màn hình.

---

## 1. `FE-ONE-SHOT-FRAMEWORK.md` — FRAMEWORK (đọc sau)

Hệ thống quyết định: **5 tính năng → giao diện hoàn chỉnh trong 1 lần giao.**

| Part | Nội dung |
|---|---|
| **PART 1 — BA** | Nội dung gì? 6 câu nhân bản · 6 entity gốc · Ma trận quyền · Quy tắc SSOT compaction (1 chính + 2 phụ + "Xem thêm") · Non-goal |
| **PART 2 — UI** | Nên thiết kế gì? Bảng Entity→Component · Layout frame system (dàn giáo cố định, body không scroll) · Ma trận Truncate/Wrap/Scroll · **Tỉ lệ thông tin cho 5 feature MVP** |
| **PART 3 — UX** | Làm thế nào? Chuỗi 6 bước click→modal→edit→save/cancel · Contract Modal · 6 trạng thái bắt buộc · Feedback |
| **PART 4 — MOTION** | 18 keyframe · Bảng ánh xạ 20 sự kiện→animation · Stagger · Transition nền tảng · `prefers-reduced-motion` |
| **PART 5 — CODE** | Cấu trúc thư mục · Token SSOT · Base bắt buộc · Workflow 10 bước · Component contract |
| **PART 6 — AUDIT** | 5 audit lệnh shell · Checklist bàn giao · Quy trình debug layout |

---

## 2. `UI-AUDIT-2026-10-01-A.md` — 200 NỘI DUNG TỐT HƠN INSTRUCTION

Những hạng mục UI hiện tại **đã làm đúng và vượt chuẩn FFCLS**.

| Nhóm | Mục | Nội dung chính |
|---|---|---|
| A1 Frame & Shell | 1–20 | 3 tầng rõ ràng, semantic tags, collapse 2 chiều |
| A2 Spacing & Gap | 21–45 | `gap-3` là step trung tâm, không giá trị lạ |
| A3 Token | 46–70 | 6 category × ≤6 giá trị, dùng thật 702 lần |
| A4 Component Contract | 71–90 | `Card`/`Button`/`Chip` là primitive thật |
| A5 Table | 91–115 | Sticky header + z-index, minWidth có chủ đích |
| A6 Chips | 116–145 | 5 biến thể có chủ đích, có count, có icon |
| A7 Grid | 146–170 | Đúng ngữ cảnh, luôn có gap, 11/11 view nhất quán |
| A8 Responsive | 171–190 | Breakpoint có ý thức, desktop-first |
| A9 Interaction | 191–200 | Promise API, undo/redo stack, 4 loại scrollbar |

---

## 3. `UI-AUDIT-2026-10-01-B.md` — 200 NỘI DUNG KÉM HƠN INSTRUCTION

Những hạng mục UI hiện tại **vi phạm hoặc thiếu** so với chuẩn FFCLS.

| Nhóm | Mục | Mức |
|---|---|---|
| B1 Viewport & Frame | 1–20 | 🔴 CRITICAL |
| B2 Margin Violations | 21–45 | 🔴 CRITICAL |
| B3 Token Violations | 46–70 | 🔴 CRITICAL |
| B4 Typography | 71–90 | 🟠 HIGH |
| B5 Grid & Ratio | 91–115 | 🟠 HIGH |
| B6 Table | 116–135 | 🟠 HIGH |
| B7 Chip & Badge | 136–155 | 🟡 MEDIUM |
| B8 Div & Wrapper | 156–175 | 🟡 MEDIUM |
| B9 Skeleton, Motion, Responsive | 176–190 | 🟠 HIGH |
| B10 Quality & Semantics | 191–200 | 🟡 MEDIUM |

---

## 4. Chuẩn đối chiếu

| File | Vị trí |
|---|---|
| FFCLS Layout System | `E:\Work Hold\.instruction\FE_Full_Fill_Constraint_Layout_System.md` |
| Universal Build OS | `E:\Work Hold\.instruction\UNIVERSAL_BUILD_OS_V1.md` |

## 5. Đối tượng kiểm toán

| File | Kích thước |
|---|---|
| `src/App.jsx` | 6.541 dòng / 318.926 bytes |
| `src/index.css` | 657 dòng |
| `src/App.css` | 42 dòng (template Vite còn sót, KHÔNG import) |
| `tailwind.config.js` | Không có design token |

---

## 6. Thứ tự sử dụng

```text
1. Đọc FE-ONE-SHOT-FRAMEWORK.md    → hiểu hệ thống quyết định
2. Nhận 5 tính năng               → điền mẫu Phụ Lục trong framework
3. Dựng theo Workflow Code 10 bước
4. Chạy Audit 5 mục               → phải 0 FAIL
5. Đối chiếu Part B nếu tái sử dụng code HR29 hiện tại
```
