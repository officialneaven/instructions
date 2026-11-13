# Audit viewer v8.4 theo bộ chuẩn UI/UX mới (David Mraz mẻ 2, R-UIUX-50→68)

> **CHỈ AUDIT, KHÔNG SỬA CODE.** Không đụng file viewer, không đụng STATE.md, không rebuild. Mọi bằng chứng là dòng thật đọc từ file trên disk + 2 ảnh chụp có sẵn. Audit xong md5 file không đổi (kiểm lại cuối báo cáo).

## 1. Phạm vi

| Hạng mục | Giá trị |
|---|---|
| Đối tượng audit | `~/workspace/your_files/tactical-lab-matchviewer-real-v8-4-lessons.html` |
| md5 file đã audit | `e04a099cf3bd9a83f9fc5ed639b6398b` (12.269.076 byte, 63.124 dòng) |
| Bộ chuẩn | `~/workspace/instruction/docs/execute/FEAgent/skills/KY-NANG-UI-UX-20-VIDEO.md` — DRAFT, ☐ Not done, mtime 06/11/2026 15:03, 65 rules sống |
| Mẻ đối chiếu kỹ | David Mraz mẻ 2 — 19 bài + 19 rules R-UIUX-50→68, file trong `~/workspace/ui-ux-statshub/david-mraz/` (mỗi bài đủ 5 trường Issue – Disadvantage – User side – How to Fix – Conditions) |
| Ngày audit | 2026-11-06 (tối) |
| Phương pháp | Đọc skill draft (R-50→68) + Conditions của cả 19 bài học; grep code v8.4 (CSS dòng 1–708, HTML body, JS app dòng 61531–62466 + v84-lessons 62983–63123); xem ảnh `v84-1440-viewport.png` và `v84-390-viewport.png` có sẵn trong `v8-4-lessons-shots/` |

**Lưu ý về hiệu lực của bộ chuẩn:** skill draft ghi rõ ở đầu file: "☐ Not done — DRAFT, CHƯA PHẢI CHUẨN… không áp bắt buộc cho dự án nào cho tới khi hoàn thiện và được duyệt". Vì vậy các phát hiện dưới đây là **khuyến nghị theo draft**, không phải lỗi chặn cổng release. Trong báo cáo này **0 vi phạm mức "chặn"** — không có vi phạm nào làm hỏng chức năng trên Find N5/laptop; tất cả là khoảng trống pattern/cấu trúc. Mức nặng dùng trong báo cáo: **chặn** (hỏng chức năng / sai dữ liệu) — 0 mục; **nên sửa** (vi phạm tiêu chí fail của rule, mắt thấy được hoặc đo được) — 7 mục; **gợi ý** (vi phạm một phần / thiếu sót chưa tới mức fail) — 2 mục.

**Kết quả tổng:** 19 rules R-50→68: **9 vi phạm** (7 nên sửa + 2 gợi ý), **1 pass**, **9 không áp**.

### Cách đọc bằng chứng dòng
Số dòng là dòng thật trong file v8.4 gốc (đã đối chiếu lại bằng grep trên file gốc, không phải file tạm). File có 31 dòng base64 rất dài (font/vendor nhúng) — mọi grep audit đều loại trừ các dòng đó, chỉ xét CSS/HTML/JS của app. Token `:root` nằm ở dòng 1; CSS app dòng 38–708 (v84-lessons dòng 566–708); HTML body dòng ~609–708; JS app dòng 61531–62466; script v84-lessons dòng 62983–63123.

---

## 2. Bảng vi phạm (9 mục)

| # | Rule | Bằng chứng (file:line) | Mức nặng | How to Fix (theo bài học) |
|---|---|---|---|---|
| V1 | **R-UIUX-51 — List & Detail** | Bấm dòng cầu thủ mở **modal** thay vì detail pane tại chỗ: `selectPlayer()` gán `$('#player-modal-content').innerHTML` (dòng 62259); `rowClick` của bảng đội hình gọi `selectPlayer` (JS app, `window._squadTabs[tm].on('rowClick', …)`); click cầu thủ trên sân 3D cũng gọi `selectPlayer`. Không có pane detail nào bên cạnh list. | Nên sửa | Thêm pane detail cạnh list ở tab Squads (desktop: list trái + detail phải, bấm dòng nào detail đổi ngay tại chỗ, list giữ vị trí cuộn); mobile giữ modal như phương án 1-pane (đúng ngoại lệ của rule). Giữ modal chỉ cho trường hợp mở từ sân 3D nếu không làm được pane. |
| V2 | **R-UIUX-52 — Container Queries** | `grep "@container"` = **0**; `grep "container-type"` = **0** (toàn file). Cùng 1 kiểu card số liệu phải chạy bằng viewport: `.kpi-grid` dùng `repeat(auto-fit,minmax(180px,1fr))` (dòng 277); `.ft-summary dl` dùng `repeat(auto-fit,minmax(180px,1fr))` (dòng 338); `.player-stat-grid` dùng `repeat(auto-fit,minmax(120px,1fr))` (dòng 378). Hậu quả mắt thấy ở 1440: insight rail chỉ 205px (`.engine{grid-template-columns:minmax(0,1fr) 205px}`, dòng 134) làm nhãn metric bị cắt "Tốc độ tối đa cửa sổ · TB 1.34 m…" (ảnh `v84-1440-viewport.png`). | Nên sửa | Đặt `container-type: inline-size` lên card chứa (`.kpi-card`, `.metric`, `.player-stat`, insight rail); viết `@container` với 3 mốc MINI <240px / STANDARD 240–389px / EXPANDED >389px theo đúng tên trong rule; bỏ các biến thể riêng theo viewport cho cùng 1 component. Metric trong rail 205px phải tự gọn lại (chỉ số + nhãn ngắn) thay vì cắt chữ. |
| V3 | **R-UIUX-56 — Scroll Snap (indicator)** | Cơ chế snap **đúng**: `.map-scroll{scroll-snap-type:x mandatory}` (dòng 305), `.mapcard{scroll-snap-align:start}` (dòng 307), `prefers-reduced-motion` tắt smooth scroll (dòng 470). Nhưng **không có indicator theo snap event**: 7 map card (`mapDefs`, dòng 61984: Occupancy heatmap, Ball path, Free space, Passing network, Defensive block, Shot map, Progressive passes) mà không có dot/counter/`IntersectionObserver`/`scrollend` nào trong code (grep = 0); `.mapcard.selected` chỉ đổi viền khi **bấm** (`$$('[data-map]')… onclick`, dòng 62377), vuốt thì không cập nhật gì — người dùng vuốt xong không biết đang xem map số mấy. | Nên sửa | Gắn indicator theo snap event (`IntersectionObserver` trên `.mapcard`, threshold ~0.6, hoặc `scrollend`): hiển thị "x / 7" ngay trong vùng Maps (gần chữ "Swipe to explore →"), cập nhật khi vuốt; giữ `mandatory` + `align:start` hiện tại; reduced-motion vẫn tắt smooth như hiện tại. |
| V4 | **R-UIUX-54 — Expanding Bento** | Không có cơ chế mở rộng ô nào trong grid: 4 `.kpi-card` (dòng 651–654) là `div` tĩnh, không có click handler nào trong JS (grep `kpi-card` trong JS = 0); 3 `.phase-seg` chỉ filter/chọn, không mở rộng. Lesson Conditions ghi đích danh: "màn hình chính viewer: bấm card xG → mở rộng xem chi tiết sút". | Nên sửa | Bấm 1 KPI card → card mở rộng ngay trong `.kpi-grid` (chiếm thêm cột), các card khác trượt sang chỗ mới có motion (tôn trọng reduced-motion); card mở rộng hiện thêm 1 lớp thông tin (vd: xG card → chi tiết 2 cú sút + xG từng cú); bấm lại thu về. Mobile 1 cột: mở rộng = cuộn tới card đó (đúng ngoại lệ của rule). |
| V5 | **R-UIUX-50 — Layout Holy Grail** | `grep "grid-template-areas"` = **0** (toàn file). Layout chính là nhiều grid rời nhau, không phải 1 grid đặt tên vùng: `.workspace` (dòng ~96), `.engine-row{grid-template-columns:minmax(0,1fr) 240px}` (dòng 132), `.engine{grid-template-columns:minmax(0,1fr) 205px}` (dòng 134), `.veo-bar` (dòng 202). Điểm đã đúng: không có sidebar nên không bắt buộc đủ 6 vùng (đúng ngoại lệ của rule); thứ tự xếp dọc ở mobile đúng (sân → insight → transport → rail); main là vùng lớn nhất. | Nên sửa | Vẽ sơ đồ vùng màn hình chính trước (hero / phase / stage / insight / rail / summary), rồi gom thành 1 grid duy nhất với `grid-template-areas` có tên; mỗi breakpoint chỉ đổi chuỗi areas + số cột. Không cần đủ 6 vùng (không có sidebar) nhưng mọi vùng phải có tên. |
| V6 | **R-UIUX-55 — Responsive Grid** | Cùng bằng chứng V5 (0 `grid-template-areas`) + 3 điểm gãy thay vì 1: chỉ có `@media(max-width:1100px)` (10 chỗ), `(max-width:560px)`, `(max-width:480px)` — không có điểm gãy duy nhất, không có sơ đồ vùng trong `LESSONS-NOTE.md` (grep "sơ đồ vùng|named areas|grid-template-areas" = 0 kết quả, file 283 dòng). | Nên sửa | Làm chung với V5 (1 lần sửa): 1 grid + named areas + 1 điểm gãy chính ở 1100px (nơi rail rớt xuống 1 cột); các mốc 480/560 chỉ giữ lại nếu có lý do nội dung thật, ghi rõ lý do trong note. Sơ đồ vùng phải có trong note vòng trước khi viết code. |
| V7 | **R-UIUX-62 — Scroll Patterns** | Không có bảng pattern cuộn nào trong plan/note/code: grep "scroll pattern|bảng pattern" trong `LESSONS-NOTE.md` = 0. Trong khi app có **≥5 vùng cuộn với 2 hành vi khác nhau, không đặt tên**: `.tabbar-inner` cuộn ngang tự do, scrollbar ẩn (dòng 85–87); `#events` cuộn dọc tự do, max-height 560px (dòng 236); `.matrix-scroll` cuộn ngang tự do (dòng 261); `.map-scroll` snap mandatory ngang (dòng 305); `.modal-backdrop` (dòng 359). Triệu chứng mắt thấy ở 390: tab "Analysis" bị cắt nửa ở mép phải tabbar, không có fade/mũi tên báo còn tab (ảnh `v84-390-viewport.png`). | Nên sửa | Lập 1 bảng pattern cuộn của app (mỗi vùng: snap-type + hướng + align + item đều/không), ghi vào note vòng + comment đầu CSS; đặt tên đúng 4 thuộc tính ("x mandatory, align start", "x free scroll", "y free list"…). Sửa triệu chứng kèm theo: thêm fade ở mép phải `.tabbar-inner` ở 390 để báo còn tab. |
| V8 | **R-UIUX-53 — Bento Skyline** | Không có breakpoint Ultra: 0 `@media(min-width:…)` trong toàn file; breakpoints chỉ có max-width 1100/560/480; container bị khóa `--layout-container-max:1280px` (dòng 1, token) nên ở 1440 hai bên lề mỗi bên ~80px, không có areas riêng cho Ultra; không có khối dọc skyline nào làm trục (phase-bar là 3 ô ngang, dòng 115; ft-summary là hàng ngang, dòng 338). | Gợi ý | Chỉ làm khi ba xác nhận màn Ultra là sân khấu thật: thêm breakpoint >1280px (thêm cột/đổi areas, không kéo giãn khối cũ); thêm 1 khối dọc (vd: timeline 60 s dạng cột hoặc tháp số liệu phase) làm trục dọc cho grid. Nếu màn lớn nhất vẫn là laptop 1440 thì giữ cap 1280 như hiện tại và ghi rõ quyết định. |
| V9 | **R-UIUX-58 — Multi-screen canvas** | Không phân biệt snap mode với free mode bằng tên: chỉ có 1 vùng snap (`map-scroll`, mandatory) và các vùng còn lại free, nhưng không vùng nào được đặt tên pattern trong plan/code; không có bảng nào ghi chế độ từng vùng (cùng bằng chứng V7). Không có xung đột timing/easing thực tế (chỉ 1 vùng snap) nên chưa tới mức fail nặng. | Gợi ý | Gộp vào fix V7: trong bảng pattern cuộn, ghi rõ `map-scroll` = snap mode (carousel, mỗi vuốt 1 item) và các vùng còn lại = free mode; mọi snap trong app dùng chung 1 timing/easing (hiện chỉ có 1 chỗ nên đã đúng, chỉ cần ghi tên ra). |

---

## 3. Bảng pass (1 rule)

| Rule | Bằng chứng pass |
|---|---|
| **R-UIUX-63 — Profile Card** | Modal cầu thủ (`selectPlayer`, dòng 62259) tuân thủ đúng thứ tự đọc 1 chiều: tên → đội/vị trí (`MU / ST / PLAYER REPORT`) → mô tả (đoạn `modal-copy`, 1 đoạn) → số liệu kèm nhãn + đơn vị (`Quãng đường (trừ reset)` m, `Tốc độ TB` m/s, `Tốc độ tối đa` m/s, `Tốc độ tại frame` m/s — `.player-stat-grid`, dòng 378) → 3 `.profile-row` dạng nhãn + thanh + % (dòng 382) → CTA chính duy nhất "Locate in 3D" (class `active`, nút "Close report" chỉ là dismiss, không tranh CTA — `.modal-actions`, dòng ~389). Không có tags nên không có lỗi tràn tags. Token: toàn bộ màu/chữ trong modal dùng `var(--…)` từ `:root` (dòng 1, registry tokens-v7.json) — không ghi cứng màu trong card. |

**Ghi chú về R-UIUX-56:** cơ chế snap đã đúng một phần (mandatory + `align:start` + reduced-motion tắt smooth) nên chỉ thiếu indicator — rule này nằm ở bảng vi phạm (V3), không tính là pass.

**Các điểm đã đúng nhưng thuộc rule khác (không tính vào R-50→68):** tabbar active có đủ 3 dấu hiệu (màu chữ + nền + vạch dưới 3px accent, dòng 91–92); toast có `z-index:60` và được nâng lên trên bottombar ở ≤1100px (dòng 391–392) nên không bị che; skeleton loading `#stage-skeleton` mirror đúng vị trí 22 cầu thủ + bóng (v8.4 scope 6a).

---

## 4. Bảng không áp (9 rules) + lý do

| Rule | Lý do không áp (trích Conditions của chính bài học) |
|---|---|
| **R-UIUX-57 — Island Carousel** | Carousel duy nhất (Maps, 7 card) là **nội dung chính của tab Analysis**, không phải carousel phụ trên màn hình chính. Conditions: "Không áp khi carousel CHÍNH LÀ nội dung (trang xem ảnh, gallery) — lúc đó thu gọn island chỉ làm người dùng thêm 1 chạm vô ích." Màn hình chính không có carousel nào khác (highlights là list 3 nút, không phải carousel). |
| **R-UIUX-59 — macOS Dock** | Viewer không có dock/thanh icon nào. Conditions: "Không áp trên mobile cảm ứng — không có hover, không có con trỏ để tính khoảng cách". Thiết bị kiểm tra chính là Find N5 (cảm ứng) + laptop — tabbar/bottombar là tab, không phải dock cần magnification. |
| **R-UIUX-60 — Card Stack** | Không có luồng duyệt nhanh từng cái một. Highlights (3 mục) hiện dạng list quét được hết trong 1 màn hình — đúng ngoại lệ của rule: "danh sách cần quét nhanh toàn bộ thì dùng list/grid thay vì stack". Không có nhóm 3–10 ứng viên cần duyệt từng cái. |
| **R-UIUX-61 — FAB** | Màn hình đã có bottombar (≤1100px, dòng 345–355) và transport bar (desktop, dòng 190) chứa đúng 1 hành động chính là Play — đúng ngoại lệ của rule: "Không áp khi màn hình đã có bottom bar/bottom nav đầy đủ hành động — FAB lúc đó là thừa". Thêm FAB sẽ vi phạm chính rule này. |
| **R-UIUX-64 — Drag & Drop Kanban** | Viewer chỉ đọc, không có item nào đổi trạng thái. Conditions: "Không áp cho danh sách chỉ đọc". Không có bảng kanban, không có trạng thái 3 mức nào do người dùng đổi. |
| **R-UIUX-65 — Pagination** | Không có danh sách phân trang nào: event log dùng toggle MAIN 3 → FULL 50 (không phải phân trang); không có `pagination` nào trong JS app (grep = 0; Tabulator chỉ là vendor CSS, không có instance nào trong code app). Đúng ngoại lệ: danh sách 50 event hiện hết bằng expand, không cần nhảy trang. |
| **R-UIUX-66 — Mobile Login** | Viewer không có tài khoản, không có màn login. Conditions: "Không áp khi app không có tài khoản thật (đừng làm màn login giả cho đủ bộ)". |
| **R-UIUX-67 — AI Steppers** | Không có quy trình nhiều bước nào: phase bar (3 phase) là chỉ báo phase, không phải wizard; modal 50 analyst lenses là lưới chọn, không phải các bước có thứ tự. Conditions: chỉ áp khi quy trình có từ 3 bước trở lên, mỗi bước là 1 màn hình/quyết định riêng. |
| **R-UIUX-68 — Sidebar dashboard** | Lesson Conditions loại trừ thẳng viewer: "khi màn hình là 1 luồng đọc/xem duy nhất (viewer xem trận: sidebar điều hướng không có ý nghĩa — viewer đã có bottombar + chip filter)". Viewer dùng top tabbar 5 mục (≤7, đúng giới hạn của rule) + bottombar mobile, không cần sidebar. |

---

## 5. Danh sách fix theo ưu tiên

Thứ tự = mức nặng × tác động mắt thấy trên Find N5 (390) và laptop (1440). Mỗi mục ghi rõ sửa ở đâu trong file v8.4 và đo bằng gì sau khi sửa. Không có mục nào mức "chặn".

### Ưu tiên 1 — R-UIUX-51: pane detail cho cầu thủ (thay modal)
- **Sửa ở đâu:** tab Squads (`#tab-squads`, `#teams`, HTML ~dòng 653) + `selectPlayer()` (JS, dòng 62259) + CSS app (thêm `.squad-detail` pane cạnh `.teamgrid`).
- **Làm gì:** desktop ≥1100px: 2 pane cạnh nhau (list đội hình trái + detail phải); bấm dòng nào detail đổi ngay tại chỗ, list giữ vị trí cuộn; mobile <1100px: giữ modal như hiện tại (1 pane tại 1 thời điểm, đúng ngoại lệ). Modal vẫn dùng được khi bấm cầu thủ trên sân 3D.
- **Đo bằng gì:** test tay 3 dòng liên tiếp ở 1440 (detail đổi tại chỗ, list không nhảy cuộn) + screenshot 390/900/1440; đối chiếu tiêu chí fail của rule (không mở trang mới, mobile không chồng 2 pane, có nút quay lại).

### Ưu tiên 2 — R-UIUX-52: container queries cho card số liệu
- **Sửa ở đâu:** CSS app: `.kpi-card` (dòng 275–281), `.metric` (dòng ~141), `.player-stat-grid` (dòng 378), `.ft-summary dl` (dòng 338), insight rail trong `.engine` (dòng 134).
- **Làm gì:** đặt `container-type: inline-size` lên card chứa; `@container` 3 mốc MINI <240px / STANDARD 240–389px / EXPANDED >389px; bỏ biến thể theo viewport cho cùng 1 component. Rail 205px phải tự gọn (chỉ số + nhãn ngắn) thay vì cắt chữ.
- **Đo bằng gì:** đặt cùng 1 `.kpi-card` vào 2 container rộng khác nhau, screenshot cả 2 (layout đổi theo container, không tràn); kiểm tra nhãn metric ở rail 205px tại 1440 không còn cắt "…" (ảnh đối chiếu `v84-1440-viewport.png`); grep `@container` > 0 và không còn media query viewport cho nội dung trong component.

### Ưu tiên 3 — R-UIUX-56: indicator cho map carousel
- **Sửa ở đâu:** JS app quanh `mapDefs` (dòng 61984), `renderMaps()` (dòng 62036), `$$('[data-map]')` click handler (dòng 62377) + HTML vùng Maps (`#analysis-z`, `#maps`, ~dòng 664).
- **Làm gì:** `IntersectionObserver` trên `.mapcard` (threshold ~0.6) hoặc `scrollend`; hiển thị "x / 7" ngay trong vùng Maps (gần "Swipe to explore →"); cập nhật khi vuốt, không chỉ khi bấm. Giữ `scroll-snap-type:x mandatory` + `scroll-snap-align:start` hiện tại.
- **Đo bằng gì:** test tay: vuốt nhẹ + vuốt mạnh đều dừng đúng 1 card và counter đổi đúng số; bật reduced-motion, smooth scroll tắt (đã đúng ở dòng 470, kiểm tra lại không vỡ).

### Ưu tiên 4 — R-UIUX-54: expanding bento cho KPI card
- **Sửa ở đâu:** `.kpi-grid` (dòng 277) + 4 `.kpi-card` (dòng 651–654) + JS app (thêm handler bấm card).
- **Làm gì:** bấm card xG → card mở rộng ngay trong grid, hiện thêm 1 lớp (chi tiết 2 cú sút + xG từng cú); các card khác trượt sang chỗ mới có motion; bấm lại thu về; tôn trọng reduced-motion; mobile 1 cột thì mở rộng = cuộn tới card.
- **Đo bằng gì:** test tay bấm 1 card (mở rộng tại chỗ, các card khác trượt mượt, không nhảy); screenshot card thường vs card mở rộng (lớp thông tin thêm nhìn thấy được); bấm lại thu về được.

### Ưu tiên 5 — R-UIUX-62 (+ R-58): bảng pattern cuộn + fade tabbar ở 390
- **Sửa ở đâu:** note vòng (bảng pattern) + CSS app: `.tabbar-inner` (dòng 85–87), `#events` (dòng 236), `.matrix-scroll` (dòng 261), `.map-scroll` (dòng 305).
- **Làm gì:** lập 1 bảng pattern cuộn của app (mỗi vùng: snap-type + hướng + align + item đều/không) ghi vào note vòng; đặt tên pattern trước khi sửa code ("x mandatory, align start" cho map; "x free scroll" cho tabbar; "y free list" cho events; "x free scroll" cho matrix). Sửa triệu chứng kèm theo: thêm fade ở mép phải `.tabbar-inner` để báo còn tab "Analysis" ở 390.
- **Đo bằng gì:** bảng pattern đủ mọi vùng cuộn trong note + đối chiếu code (mỗi vùng khớp đúng pattern đã đặt tên); screenshot 390 thấy fade ở mép phải tabbar và tab "Analysis" tới được bằng vuốt.

### Ưu tiên 6 — R-UIUX-50 + R-UIUX-55: 1 grid + named areas (làm chung 1 lần)
- **Sửa ở đâu:** CSS app: `.workspace` (~dòng 96), `.engine-row` (dòng 132), `.engine` (dòng 134), `.veo-bar` (dòng 202) + note vòng (sơ đồ vùng).
- **Làm gì:** vẽ sơ đồ vùng màn hình chính trước (hero / phase / stage / insight / rail / summary); gom thành 1 grid duy nhất với `grid-template-areas` có tên; mỗi breakpoint chỉ đổi chuỗi areas + số cột; 1 điểm gãy chính ở 1100px, các mốc 480/560 chỉ giữ nếu có lý do nội dung thật (ghi rõ trong note).
- **Đo bằng gì:** grep `grid-template-areas` > 0; screenshot dưới/trên 1100px (1 cột dọc vs nhiều cột, đúng thứ tự đọc, main lớn nhất); sơ đồ vùng có trong note vòng trước khi code.

### Ưu tiên 7 — R-UIUX-53: breakpoint Ultra + khối skyline (gợi ý)
- **Sửa ở đâu:** CSS app (thêm `@media(min-width:1281px)`), token `--layout-container-max` (dòng 1), HTML màn hình chính (thêm khối dọc).
- **Làm gì:** chỉ làm khi ba xác nhận màn Ultra là sân khấu thật: Ultra thêm cột/đổi areas (không kéo giãn khối cũ); thêm 1 khối dọc làm trục (timeline 60 s dạng cột hoặc tháp số liệu phase). Nếu màn lớn nhất vẫn là laptop 1440 thì giữ cap 1280 và ghi rõ quyết định trong note.
- **Đo bằng gì:** screenshot ở 1440 và (nếu có) màn >1600: khối xếp lại đúng, hero giữ tỉ lệ, không khoảng trắng lớn hai bên; plan ghi areas từng breakpoint.

### Ưu tiên 8 — R-UIUX-58: đặt tên snap/free trong bảng pattern (gộp với ưu tiên 5)
- **Sửa ở đâu:** cùng bảng pattern ở ưu tiên 5.
- **Làm gì:** ghi rõ `map-scroll` = snap mode, các vùng còn lại = free mode; mọi snap trong app dùng chung 1 timing/easing (hiện chỉ có 1 chỗ snap nên đã đúng, chỉ cần ghi tên ra).
- **Đo bằng gì:** bảng pattern trong note ghi rõ chế độ từng vùng; test tay: canvas/map snap đúng 1 item, các vùng free cuộn tự do được.

---

## 6. Chưa xác minh

1. **Tab Analysis / Maps chưa có ảnh chụp:** trong `v8-4-lessons-shots/` không có screenshot nào của tab Analysis (chỉ có viewport/pitch/loading/empty/goal/transport). Kết luận về map carousel (V3) dựa hoàn toàn vào code (7 card, không indicator, selected chỉ đổi khi bấm) — chưa đối chiếu bằng mắt trên ảnh tab Analysis thật. Cần chụp tab Analysis ở 390/1440 sau khi sửa.
2. **QC độc lập v8.4 đang chạy song song:** lúc audit, thư mục `qc-indep/` chưa có file báo cáo `.md` (chỉ có script + ảnh + json). Audit này không dùng số của QC; nếu QC ra kết luận khác về cùng vùng code thì đối chiếu lại.
3. **Vuốt thật trên Find N5 chưa thử:** snap mandatory + indicator chỉ kiểm chứng bằng code; cảm giác vuốt (dừng đúng điểm, không kẹt) và magnification/tabbar ở 390 cần ba hoặc QC thử tay trên máy thật.
4. **Reduced-motion với map snap:** code tắt smooth scroll khi reduced-motion (dòng 470) nhưng chưa test tay bật reduced-motion rồi vuốt map carousel.
5. **Skill draft là DRAFT:** R-50→68 chưa qua LAP-10X, chưa qua QC độc lập, chưa sync HTML, chưa push repo. Nếu draft sửa rule sau này (đặc biệt R-53 mốc Ultra và R-51 ngoại lệ modal), audit này cần chạy lại phần tương ứng. Các rule R-UIUX-18/19/20 đã gỡ không nằm trong phạm vi audit.
6. **Chi tiết nhỏ ngoài phạm vi R-50→68 (ghi nhận, không tính vi phạm):** font-size 10px/11px ghi cứng trong CSS app (chart ticks) nằm ngoài thang chữ token 12/14/16/20 — thuộc R-UIUX-23, không phải mẻ này; ghi để vòng sau xử cùng lúc với R-52.
