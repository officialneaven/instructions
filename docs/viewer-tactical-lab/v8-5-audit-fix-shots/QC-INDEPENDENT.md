# QC ĐỘC LẬP — viewer v8.5 (sửa theo audit bộ chuẩn UI/UX, R-UIUX-50→68)

- **File QC:** `~/workspace/your_files/tactical-lab-matchviewer-real-v8-5-audit-fix.html`
- **md5:** `09b58b43fe8e4e2549df571b9f00b45d` (12.289.897 byte — khớp task, kiểm tra lại cuối QC vẫn đúng)
- **Ngày QC:** 2026-11-06 (tối) → 2026-11-07 (rạng sáng, +07)
- **QC:** agent độc lập (không phải người build). Không sửa file viewer, không đụng STATE.md, không deploy, không đăng công khai.
- **Trạng thái:** ☐ Not done (chưa green_bug_free)

## VERDICT: FAIL — 1 finding chặn

Mở rộng card KPI ở **390px (1 cột) làm vỡ layout**: grid `.kpi-grid` sinh thêm cột ẩn 34px, card "Chuyền thành công" bị bóp còn **34×364px**, card "Sút" bị kéo dài 148→364px. Tái hiện 2 lần độc lập, trạng thái ổn định sau 1s và 3s, thu về thì hết. Đây đúng là viewport chính của ba (Find N5 390) và đúng là tính năng vòng này xây (R-54 expanding bento) — không thể PASS khi tính năng mới vỡ ngay trên máy chính.

Còn lại: **8/9 vi phạm audit đã hết**, hồi quy cơ bản PASS cả 3 viewport, reduced-motion PASS, stripe PASS, 4 bug builder tự bắt đã hết (IO split-delivery không tái hiện: 20/20 mẫu "1 / 7"). 2 finding không chặn (NB-1, NB-2) + 4 ghi chú, xem dưới.

## Phương pháp (đo lại hoàn toàn, không dùng số builder)

- **Playwright headless Chromium** (`~/.cache/ms-playwright` chromium-1243, SwiftShader), `file://`, từng viewport chạy riêng: **1440×900, 900×900, 390×844**, cộng 1 run `prefers-reduced-motion: reduce` (1440), 6 lượt tải lặp cho counter, 2 run follow-up vuốt touch thật (CDP `Input.dispatchTouchEvent`), 1 run verify-390 riêng (modal + KPI + fade).
- Script QC tự viết (không copy probe/verify của builder; NOTE.md và số builder chỉ đối chiếu sau khi đo xong):
  - [qc85_probe.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_probe.mjs) — probe chính theo viewport (1440 + 390 chạy đủ; 900 chạy tới motionC7 thì process bị kill do OOM khi chạy song song — xem § Sự cố probe)
  - [qc85_part2_900.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_part2_900.mjs) — phần còn lại của 900 (pitch + B1–B7 + C)
  - [qc85_reduced.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_reduced.mjs) — reduced-motion gọn (1440)
  - [qc85_counter.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_counter.mjs) + [qc85_counter2.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_counter2.mjs) — counter "x / 7" lúc tải, lặp nhiều lần (có retry)
  - [qc85_followup.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_followup.mjs) — vuốt touch thật + hero clock lúc tải tươi + B1 giữ scroll (1440 + 390)
  - [qc85_verify390.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_verify390.mjs) — verify lại modal 390 + KPI expand 390 (modal đóng) + fade
  - [qc85_retry390lean.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_retry390lean.mjs) — vuốt touch 390 trong giới hạn màn hình + fade đo lại (không chụp ảnh)
  - [qc85_stripe.py](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_stripe.py) — đo stripe trên ảnh pitch thật (mỗi ảnh 6 hàng × 17 cửa sổ, median RGB, tỉ lệ luminance sáng/tối)
- **Seek/click:** lái qua slider thật của app (`window._veoSlider.set(t)`) và bấm phần tử thật (`.click()` trên row/card/tab); vuốt thật qua CDP touch events (không phải mouse-drag — mouse-drag không cuộn được div, đã kiểm chứng: left giữ 0). Đây là thao tác JS-dispatched / CDP-dispatched, không phải chạm vật lý (xem § Giới hạn).
- **Số DATA đối chiếu:** xG 0,21 = 0,06 (Bruno Fernandes 21:30) + 0,15 (Šeško 21:41), 2 sút đều MU — khớp QC84 tính lại từ `engine-window-v3.json` + DATA nhúng; tốc độ tối đa 5,21 m/s, TB 1,34 — khớp hiển thị.

## A. Hồi quy cơ bản — PASS cả 3 viewport

| Kiểm tra | 390 | 900 | 1440 | 1440 reduced |
|---|---|---|---|---|
| pageerror / console-error | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Tràn ngang (docW = innerW) | 390 = 390 | 900 = 900 | 1440 = 1440 | 1440 = 1440 |
| Topbar full-bleed | ✓ (390) | ✓ (900) | ✓ (1440) | ✓ |
| MAIN / FULL / về MAIN | 3 / 50 / 3 | 3 / 50 / 3 | 3 / 50 / 3 | — |
| Squad | 22 hàng | 22 hàng | 22 hàng | — |
| Seek 30 → clock + hero | 21:41 + 1 – 0 | 21:41 + 1 – 0 | 21:41 + 1 – 0 | 21:41 + 1 – 0 |
| GOL contrast (trắng trên #dc2626, đo trên phần tử thật) | 4,83:1 | 4,83:1 | 4,83:1 | — |
| FT `MU 1 – 0 ARS` lúc tải + sau seek 30 | ✓ | ✓ | ✓ | — |
| Nhãn 3D trong sân / cắt / dưới topSafe 64px | 9 / 0 / 0 | 14 / 0 / 0 | 9 / 0 / 0 | — |
| Motion C7 (seek 5→30) | fire đủ | fire đủ | fire đủ | **KHÔNG fire** |
| Motion toggle mặc định | `Motion: Bật`, pressed=true | Bật | Bật | **`Motion: Tắt`, pressed=false, body `v83-no-motion`** |
| Stripe sân (ảnh thật, § F1) | 1,69–4,18 (5 hàng sạch) | 2,03–2,93 | 2,00–2,30 | — |

Chi tiết:

- **GOL contrast:** đo trên `.event-marker` GOL thật trong event list: `color rgb(255,255,255)` trên `background rgb(220,38,38)` (chính phần tử marker) → **4,83:1** ở cả 3 viewport, ≥4,5:1.
- **Motion C7 context motion-ON** (seek 5→30, cả 3 viewport): glow class `v83-goal-glow-on` + animation `v83GoalGlow` + opacity **0,85**; hero countup class + animation `v83CountUp`; phase fade cả `#phase-desc` + `#phaseStepLabel`. Ảnh goal t=30: [qc85-1440-main-goal.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-main-goal.png) (hero 1–0, glow xanh quanh stage, alert "BÀN THẮNG — Šeško").
- **Motion C7 context reduced-motion** ([qc85-1440-reduced.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-reduced.json)): `matchMedia('(prefers-reduced-motion: reduce)')` = true; toggle mặc định `Motion: Tắt`, `aria-pressed=false`, body có `v83-no-motion`; seek 5→30: glow **không xuất hiện**, hero countup animation **none**, phase fade animation **none**, map `scroll-behavior: auto`, skeleton shimmer **none** — nhưng dữ liệu vẫn đổi đúng (hero 1 – 0, 21:41, progress 3/3). KPI xG mở rộng dưới reduced-motion: mở được, extra hiện, animation **none**.
- **Nhãn 3D:** 22 `div.plabel3d` tồn tại ở mọi viewport; số nhãn nằm trong rect sân: 9 (1440), 14 (900), 9 (390) — nhãn còn lại nằm ngoài rect sân nhưng vô hình nhờ `overflow: hidden` của `#labels3d`; trong số nhãn nhìn thấy: 0 cắt, 0 truncated (`scrollWidth` không vượt `clientWidth`), 0 dưới topSafe 64px. Mắt thấy ảnh viewport 1440 + 900 + 390: nhãn đọc được, không cắt.
- **Stripe sân** ([qc85_stripe.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_stripe.json), ảnh element screenshot canvas `#stage`):
  - 1440 (769×620): 2,03 / 2,13 / 2,09 / 2,00 / 2,30 / 2,30; xanh chiếm ưu thế 16–17/17 mọi hàng.
  - 900 (866×380): 2,11 / 2,93 / 2,03 / 2,12 / 2,26 / 2,29; xanh 16–17/17 mọi hàng.
  - 390 (356×340): hàng sân sạch 0,15–0,75: **1,69 / 2,77 / 2,40 / 3,00 / 4,18**; hàng 0,85 tỉ lệ null (không có nhóm tối — vùng legend/bottombar đè đáy canvas, loại khỏi kết luận như QC84 đã làm; mean G−R chỉ 2,0). Tất cả các hàng sân sạch ≥1,5. Sân xanh tươi, stripe đọc rõ (mắt thấy [qc85-1440-main-pitch.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-main-pitch.png)).
  - Lưu ý đối chiếu: số của tôi thấp hơn builder claim (min 2,46–2,65) do khác phương pháp đo (tôi lấy median từng cửa sổ 8×8 rồi mean nhóm sáng/tối); cùng kết luận ≥1,5, không phải mâu thuẫn về sản phẩm.
- **Hero clock lúc tải (ghi chú, không phải lỗi):** builder NOTE §4 ghi 21:11; QC đo lúc tải tươi (1,5s sau `load`, chưa dừng playback) = **21:12** ở cả 1440 và 390 ([qc85-followup-1440.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-followup-1440.json), [qc85-followup-390.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-followup-390.json)); sau 4s chờ + dừng playback = 21:13 (playback tự chạy, clock tăng theo đúng thiết kế; window bắt đầu 21:11:52 nên 21:12 là giá trị đúng khi làm tròn phút). Seek 30 → 21:41 đúng ở mọi run. Chênh 1 phút này là cách đọc clock, không phải sai dữ liệu.

## B. Đối chiếu 9 vi phạm audit — 8 hết, 1 còn (R-54 ở 390)

| # | Rule | 390 | 900 | 1440 | Kết luận |
|---|---|---|---|---|---|
| B1 | R-51 List & Detail | modal mở, pane ẩn | modal mở, pane ẩn | pane đổi tại chỗ, 3 dòng liên tiếp | **HẾT** |
| B2 | R-52 Container Queries | MINI/EXPANDED đúng, nhãn không cắt | full label, không cắt | short label, không cắt | **HẾT** |
| B3 | R-56 Scroll Snap indicator | "1 / 7" → vuốt "2 / 7" → "3 / 7"; max "7 / 7" | "1 / 7" → "4 / 7" → max "5 / 7" | "1 / 7" → vuốt "2 / 7" → "4 / 7"; max "4 / 7" | **HẾT** (+NB-1) |
| B4 | R-54 Expanding Bento | **VỠ — xem F-B1** | span 2, reflow sạch | span 2, reflow sạch | **CÒN — CHẶN** |
| B5 | R-62 + R-58 Scroll Patterns | cuộn được, fade ON→OFF, Analysis tới được | không tràn, fade tắt | không tràn, fade tắt | **HẾT** |
| B6 | R-50 + R-55 Grid + breakpoint | 1 cột, đúng thứ tự | 1 cột, đúng thứ tự | 3 cột, main lớn nhất | **HẾT** |
| B7 | R-53 Bento Skyline | — | — | lề 80px/bên, không breakpoint Ultra | **KHÔNG ÁP, lý do đúng** |

### B1 — R-51: HẾT

- **1440 (≥1100px):** pane `#squad-detail` hiện 360×168 tại x=984, có sẵn trước khi bấm ("Chọn một cầu thủ trong danh sách"). Bấm 3 dòng liên tiếp (Lammens → Mazraoui → de Ligt): pane đổi tại chỗ đúng từng người, có nút Locate (`#player-locate-pane`) + Close (`#squad-detail-close`), modal **không** mở, `scrollTop` list không đổi. Ảnh: [qc85-1440-main-squads-detail.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-main-squads-detail.png) (pane phải hiện đúng de Ligt, list trái đủ 22 cầu thủ).
  - Hạn chế đo: holder `.tabulator-tableholder` ở 1440 **không cuộn được** (`scrollHeight == clientHeight == 320`, đo riêng trong follow-up) — danh sách vừa khít, không có vị trí cuộn để giữ; tiêu chí "list giữ vị trí cuộn" ở 1440 là hiển nhiên đúng, không chứng minh được bằng cuộn thật. Pane đổi tại chỗ không làm nhảy trang đã được kiểm bằng mắt (ảnh chụp sau 3 click vẫn ở đúng vị trí tab Squads).
- **390 và 900 (<1100px):** pane ẩn (`display:none`, rect 0×0); bấm dòng → modal mở thật (`#player-modal` `display:flex`, rect 390×844 ở 390; `display:flex` ở 900), nội dung đổi đúng từng người (Lammens → Mazraoui → de Ligt), đóng được bằng nút Close (sau đóng `display:none`). Không chồng 2 pane. Ảnh modal 390: [qc85-390-verify-modal.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-verify-modal.png).
- Grep: `@media(min-width:1100px)` duy nhất cho `.squad-layout` 2 pane; `@media(max-width:1099px){ #squad-detail{display:none} }` (dòng 698).

### B2 — R-52: HẾT

- Grep trên file thật: `@container` = **8**, `container-type` = **4** (`.kpi-card`, `.metric`, `.player-stat`, `.ft-summary`), đúng 3 mốc MINI <240 / STANDARD 240–389 / EXPANDED >389.
- **Nhãn metric rail không còn cắt:** 1440 — short label "Tốc độ tối đa · TB 1.34" hiện, full label ẩn, `scrollWidth == clientWidth` (không cắt, không "…"); 900 — full label "Tốc độ tối đa cửa sổ · TB 1.34 m/s · độ lệch 1.45" hiện đủ (rail full-width → EXPANDED); 390 — short label hiện, không cắt. Đây chính là finding F4-NB1 của QC v8.4 — **đã hết**.
- **Synthetic (cùng 1 `.kpi-card` vào 2 container):** container 200px → MINI (note/hint `display:none`, value 20px); container 420px → EXPANDED (note/hint hiện, value 28px). Kết quả giống hệt ở cả 3 viewport. Layout đổi theo container, không theo viewport.

### B3 — R-56: HẾT (với NB-1)

- Counter `#map-counter` (dòng 806, cạnh "Swipe to explore →") hiện "1 / 7" lúc tải ở cả 3 viewport, 7 card, selected index 0.
- **Vuốt thật (CDP touch, không phải mouse-drag):** 1440 — vuốt 300px → "2 / 7" (selected 1, left 268), vuốt mạnh 500px → "4 / 7" (selected 3, left 654 = max); 390 (vuốt 200px trong giới hạn màn hình) — vuốt 1 → "2 / 7" (selected 1, left 268), vuốt 2 → "3 / 7" (selected 2, left 536). Counter bám đúng vị trí cuộn thật sau khi snap settle.
- **scrollTo:** tới card 4 (index 3) → "4 / 7" (selected 3) ở cả 3 viewport; tới max → 1440 "4 / 7" (selected 3, left 654 — đúng: max scroll chỉ hiện tới card 3–6), 900 "5 / 7" (selected 4, left 1034), 390 "7 / 7" (selected 6, left 1544).
- **Ổn định lúc tải (IO split-delivery):** 6 lượt tải 1440, mỗi lượt 5 mẫu sau khi bấm tab Analysis: 4 lượt tải thành công cho **20/20 mẫu "1 / 7"**, selected 0 ([qc85-counter-1440.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-counter-1440.json)). 2 lượt (run 3, run 5) **không tải được trang** (goto timeout 60–120s, xem § Sự cố probe) nên không có mẫu — không phải counter sai. Trước fix builder gặp 1 lần "2 / 7"; QC không tái hiện được trong 20 mẫu + 3 run probe chính (1440/900/390 đều "1 / 7" lúc tải).
- Ảnh Analysis 1440 (sau bấm card 2): [qc85-followup-1440-analysis.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-followup-1440-analysis.png) — counter "1 / 7" hiện rõ cạnh "Swipe to explore →", 5 card hiện, card 5 cắt nửa ở mép phải (đúng carousel). Ảnh Analysis 900 ở max: [qc85-900-part2-analysis.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-900-part2-analysis.png) — counter "5 / 7".

### B4 — R-54: CÒN — FINDING CHẶN F-B1 (xem § Findings)

- **1440: PASS.** 4 card 300px một hàng; bấm xG → `span 2` (490px), thêm 3 dòng thật (Bruno Fernandes · 21:30 xG 0.06; Benjamin Šeško · 21:41 xG 0.15; Tổng xG 2 cú sút 0.21), hint "－ Thu lại", các card khác trượt về 237px trong cùng 1 hàng, bấm lại thu về (`aria-expanded` true→false), animation `v85Expand`. Ảnh: [qc85-1440-main-stats-expanded.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-main-stats-expanded.png).
- **900: PASS.** Grid 4×205px; bấm xG → span 2 (426px), pass/dist trượt sạch xuống hàng dưới, không card nào bị bóp, thu về được.
- **390: FAIL.** Xem F-B1.

### B5 — R-62 + R-58: HẾT

- **Bảng pattern cuộn** có trong NOTE.md §1 (S1–S6, đủ 4 thuộc tính + chế độ snap/free) **và** trong comment đầu `<style id="v85-audit-fix">` (dòng ~594–603: S1 tabbar `x free scroll`, S2 events `y free list`, S3 matrix `x free scroll`, S4 map-scroll `x mandatory, align start` — SNAP duy nhất, S5 modal `y free scroll`; S6 ghi rõ seek slider không phải vùng cuộn). Đối chiếu code: `.map-scroll{scroll-snap-type:x mandatory}` + `.mapcard{scroll-snap-align:start}` giữ nguyên; chỉ S4 snap.
- **Fade tabbar 390:** lúc tải `scrollWidth 484 > clientWidth 390`, fade ON opacity 1, tab không bóp (82/87/91/80/96px, `min-width:max-content`); cuộn tới cuối (`scrollLeft 94` = max) → Analysis hiện đủ (right 374 ≤ 390), fade tắt (class `on` gỡ). Ảnh clip tabbar: [qc85-390-fade-start.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-fade-start.png) (fade gradient thấy rõ ở mép phải) và [qc85-390-fade-end.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-fade-end.png) (Analysis hiện đủ, mép phải sạch, không fade).
  - Lưu ý đo: 2 lần đọc `getComputedStyle(fade).opacity` cho kết quả ngược với class (off mà opacity 1; on mà opacity 0). Đo lại sạch trong run lean ([qc85-390-swipe3.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-swipe3.json)): chỉ có **1** phần tử `.v85-tabfade`, lúc tải class `on` + opacity **1** (đúng); ảnh chụp start/end xác nhận bằng mắt fade hiện/tắt đúng. Các lần đọc ngược trước đó là artifact đo của QC (không tái hiện được), không phải lỗi sản phẩm — xem § Sự cố probe.
- **1440/900:** không tràn (`scrollWidth == clientWidth`), fade tắt, Analysis hiện đủ (right 1344 / 884).

### B6 — R-50 + R-55: HẾT

- Grep: `grid-template-areas` = **5** (dòng 621 `.workspace` "match" "summary"; 633 `#tab-match` desktop; 643 mobile 1 cột; 685/695 `.squad-layout`).
- **Sơ đồ vùng** có trong NOTE.md §0, vẽ trước code (desktop 3 cột hero/phase/stage-insight-rail/transport/veo; mobile 1 cột hero→phase→stage→insight→transport→rail→veo).
- **Đo thật:** 1440 — `#tab-match` areas đúng chuỗi desktop, columns `771px 205px 240px`, stage 771×845 là vùng lớn nhất; 900 — 1 cột `868px`, areas đúng chuỗi mobile; 390 — 1 cột `358px`, areas đúng chuỗi mobile, thứ tự đọc hero → phase → stage → insight → transport → rail → veo.
- **1 điểm gãy chính 1100px:** 9 `@media(max-width:1100px)` (cùng 1 điểm gãy) + 1 `@media(max-width:1099px)` (cặp với min-width:1100px của squad); mốc 480px (stage-top tràn) và 560px (phase-bar mobile) giữ lại có lý do nội dung thật trong NOTE §0 — đúng điều kiện audit cho phép.
- Ghi chú: ở 390, insight (588px cao) và rail (623px) cao hơn stage (342px) vì nội dung xếp dọc — "main lớn nhất" hiểu theo diện tích/vị trí chủ đạo trên desktop (stage 771×845), không phải chiều cao từng khối ở mobile 1 cột. Không tính là vi phạm.

### B7 — R-53: KHÔNG ÁP, lý do builder đúng

- Đo thật ở 1440: workspace 1280px, **lề mỗi bên đúng 80px** (workspaceX 80), container `--layout-container-max: 1280px`. Không có `@media(min-width:…)` nào cho Ultra — `@media(min-width…)` duy nhất trong file là `@media(min-width:1100px)` cho `.squad-layout` (dòng 686), không phải breakpoint Ultra.
- Màn lớn nhất thật là laptop 1440 + Find N5 390 (không có màn Ultra trong thực tế dùng — theo STATE.md và NOTE §3); 80px lề không phải "khoảng trắng lớn" làm méo hero. Quyết định giữ cap 1280 và không thêm khối skyline là có cơ sở đo, đúng Conditions của rule ("không thêm khối dọc chỉ để lấp chỗ trống"). **Không phải finding.**

## C. Kiểm lại 4 bug builder tự bắt — cả 4 đã hết

| # | Bug (NOTE §6) | Đo lại của QC | Kết luận |
|---|---|---|---|
| 1 | Tab-panel max-content overflow (maps-section 1873px > workspace 1280) | `.tab-panel{grid-template-columns:minmax(0,1fr)}` (dòng 624) có thật; maps-section: 1440 → **1248 ≤ 1280**, 900 → **868 ≤ 900**, 390 → **358 ≤ 390**; `.map-scroll` cuộn được (clientW < scrollW: 1214<1868, 834<1868, 324<1868) | **HẾT** |
| 2 | IO tie-break (hòa tỉ lệ chọn card tùy ý) | Không đo trực tiếp được logic tie-break từ ngoài; gián tiếp: counter ổn định "1 / 7" 20/20 mẫu + selected luôn đúng sau vuốt/scroll ở cả 3 viewport, không lần nào chọn sai card | **HẾT (gián tiếp)** |
| 3 | Tabbar squeeze 390 (tab bóp 68px, không cuộn được) | `.tabbar button{min-width:max-content}` (dòng ~725) có thật; tab 80–96px, `scrollWidth 484 > clientWidth 390`, cuộn được, fade hiện | **HẾT** |
| 4 | IO split-delivery (counter lúc tải "2 / 7" 1 lần) | 20/20 mẫu "1 / 7" trên 4 lượt tải thành công + 3 run probe chính đều "1 / 7" lúc tải; không tái hiện | **HẾT (không tái hiện)** |

## D. md5 các bản cũ — không đổi

Kiểm tra đầu và cuối QC, không đổi: v8.1 `6bc9fc948e6be57c8b583e91c8f8cb3f`, v8.2 `b560dd0a37210375072676410f46b3da`, v8.3 `2a601c3772a770d58f8b58f4965872b4`, v8.4 `e04a099cf3bd9a83f9fc5ed639b6398b`. File v8.5 `09b58b43fe8e4e2549df571b9f00b45d` khớp task từ đầu tới cuối QC.

## Findings

### F-B1 — CHẶN: mở rộng KPI card ở 390px (grid 1 cột) làm vỡ layout — R-54 chưa hết ở mobile

- **File:line:** `tactical-lab-matchviewer-real-v8-5-audit-fix.html:708` (`.kpi-card.v85-expanded{grid-column:span 2}`) kết hợp dòng 276 (`.kpi-grid{grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}`) và dòng 705 (`.kpi-grid{grid-auto-flow:dense}`).
- **Bằng chứng đo (2 lần độc lập, cùng kết quả):**
  - Trước mở (390, [qc85-390-verify.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-verify.json) `kpi390Before`): grid 1 cột `358px`; 4 card đều 358px rộng, xếp dọc (y 308/472/636/820).
  - Sau bấm card xG, đo ở 1s **và** 3s (đã settle, không phải giữa animation): grid thành **2 cột `308px 34px`**; card **"pass" (Chuyền thành công) bị bóp còn 34×364px** tại x=340; card "shots" (Sút) bị kéo dài 148→**364px**; card "dist" còn 308px; chỉ card xG mở rộng là đúng (358×231, span 2). Bấm lại thu về → grid trở lại 1 cột `358px`, các card về đúng kích thước.
  - Lần đo đầu ([qc85-390-main.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-main.json) `B4_R54_kpiExpand`) cho cùng số: pass 34px, shots 308×364 — khi đó modal cầu thủ còn mở che màn hình; lần verify đã **đóng modal trước** rồi đo lại, kết quả giống hệt → không phải artifact của modal.
  - Ảnh: [qc85-390-verify-kpi-expanded.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-verify-kpi-expanded.png) (card xG mở rộng hiện đúng nội dung 2 cú sút + "－ Thu lại"; card dist bên dưới — card pass bị bóp nằm ngoài khung ảnh, phía trên).
- **Cơ chế:** ở 390, `repeat(auto-fit,minmax(180px,1fr))` trong container 358px chỉ tạo 1 cột explicit. `grid-column:span 2` trên card mở rộng sinh thêm 1 cột implicit với kích thước mặc định `auto` → cột này co về min-content (~34px); `grid-auto-flow:dense` xếp card "pass" vào cột hẹp đó, nội dung wrap thành cột dài 364px và kéo cả hàng (shots) cao theo (align stretch).
- **Phạm vi ảnh hưởng:** mọi viewport mà `.kpi-grid` tính ra 1 cột (container < ~360px — gồm 390 Find N5 và mọi điện thoại hẹp hơn). Ở 900 (4 cột) và 1440 (4 cột) mở rộng hoạt động đúng. Tính năng mở rộng vẫn mở được và thu về được ở 390 — chỉ layout các card còn lại bị vỡ.
- **Vì sao chặn:** đây là viewport chính của ba (Find N5 390) và là tính năng mới của chính vòng này (R-54); card bị bóp 34px là vỡ mắt thấy, không phải nit. Audit R-54 ghi rõ ngoại lệ mobile: "mobile 1 cột: mở rộng = cuộn tới card đó" — implementation hiện tại span 2 trong grid 1 cột đi ngược ngoại lệ đó.
- **Hướng sửa gợi ý (cho builder, QC không sửa):** ở breakpoint 1 cột, card mở rộng không span 2 (giữ 1 cột full-width + cuộn tới card như ngoại lệ của rule), hoặc đặt `grid-auto-columns:minmax(180px,1fr)` / ép `grid-template-columns:1fr` + span 1 khi 1 cột. QC lại riêng B4 ở 390 (và 360) sau khi sửa — không cần chạy lại toàn bộ.

### NB-1 — KHÔNG CHẶN: bấm chọn card map không đổi counter (selected và counter lệch nhau)

- **Bằng chứng:** bấm card 2 (index 1) ở cả 1440 và 390: `.selected` chuyển sang card 2 nhưng counter vẫn **"1 / 7"** và `scrollLeft` vẫn 0 (repro 3 lần: probe chính 1440/390 + follow-up 1440/390). Ảnh [qc85-followup-1440-analysis.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-followup-1440-analysis.png): viền xanh selected ở card "Ball path" (02) trong khi counter góc phải ghi "1 / 7".
- **Vì sao không chặn:** counter theo đúng contract IO (báo card đang hiện nhiều nhất — card 1 vẫn là card trái nhất hiện đủ vì scroller không hề di chuyển khi bấm); tiêu chí fail của audit chỉ yêu cầu indicator cập nhật **khi vuốt** — vuốt đã đúng. Nhưng NOTE §2 của builder ghi "bấm card → counter đổi" — đo của QC bác bỏ claim này.
- **Đề xuất:** khi bấm card thì cuộn card đó vào vị trí snap (`scrollIntoView` / `scrollTo`) để selected và counter khớp nhau.

### NB-2 — KHÔNG CHẶN: chip avatar/tên modal cầu thủ bị cắt nửa ở mép trên trong 1 ảnh 390

- **Bằng chứng:** [qc85-390-verify-modal.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-verify-modal.png) (bấm Lammens): chip đầu modal chỉ thấy "ammens" bị cắt ở mép trên viewport; nút × vẫn thấy đủ, nội dung còn lại đọc được. Ngược lại [qc85-390-main-squads-detail.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-main-squads-detail.png) (bấm de Ligt): chip "Ligt" hiện đủ. Không nhất quán giữa 2 lần chụp — có thể do vị trí cuộn/animation lúc chụp trong headless, chưa kết luận được là lỗi thật.
- **Đề xuất:** kiểm tra lại trên Find N5 thật (mở modal cầu thủ ở Squads 390, xem chip đầu có cắt không). Modal vẫn dùng được (đóng được, nội dung đủ) nên không chặn.

## Ghi chú (không phải finding)

1. **"90NĂNG LƯỢNG V3 · FULL" thiếu khoảng trắng** — có từ v8.4 (builder đã ghi nhận ở NOTE §6), thấy trong ảnh squads-detail 1440 + modal 390. Nit thẩm mỹ có sẵn, không sửa vòng này.
2. **"Tốc độ tối đa · TB 1.34" ở rail 1440** — short label hiện đúng, không cắt; full label (kèm độ lệch 1.45) chỉ hiện ở container rộng (900). Đây là hành vi container query đúng thiết kế, không phải mất dữ liệu (đủ chữ trong DOM).
3. **Tab "Analysis" ở 390 không tự cuộn vào khung khi active** — có từ v8.4, builder đã ghi nhận (NOTE §4.6), audit không liệt kê. Vuốt tay tới được + fade báo đúng. Ghi nhận, không tính vi phạm vòng này.
4. **Hero clock 21:12 lúc tải tươi vs 21:11 trong NOTE** — chênh do làm tròn phút (window bắt đầu 21:11:52) + playback tự chạy; seek 30 → 21:41 đúng mọi run. Không phải sai dữ liệu.
5. **B1 "giữ vị trí cuộn" không kiểm chứng được bằng cuộn thật** — holder squad không cuộn được ở cả 1440 và 390 (scrollHeight == clientHeight == 320); tiêu chí này chỉ có ý nghĩa khi danh sách dài hơn khung chứa.

## Chưa xác minh

1. **Safe-area / notch / khoảng đen trên Find N5 thật** — headless không chứng minh được (giới hạn đã giao).
2. **Cảm giác vuốt tay thật trên Find N5** (lực vuốt, snap có kẹt không) — QC chỉ vuốt qua CDP touch events; scroll-snap + counter đã đúng, nhưng độ mượt tay thật chưa thử.
3. **F-B1 ở các rộng 1 cột khác (360px, 375px)** — QC chỉ đo 390; cơ chế (implicit column) dự đoán vỡ tương tự ở mọi container < ~360px, nhưng chưa đo trực tiếp.
4. **NB-2 (chip modal cắt)** — cần ba mở trên máy thật để kết luận.
5. **IO tie-break (bug C2)** — chỉ xác minh gián tiếp qua counter ổn định; logic tie-break trong code chưa đọc dòng-by-dòng (không thuộc cổng đo).
6. **Skill draft là DRAFT** — R-50→68 chưa qua LAP-10X/QC độc lập; nếu draft sửa rule sau này (đặc biệt R-53/R-51), phần tương ứng cần chạy lại.

## Sự cố probe của chính QC (ghi thật, không giấu)

1. **Chạy song song 2 Chromium → OOM kill cả hai:** probe 900 (tới motionC7) và script fade390 cùng chạy song song thì cả hai process đều chết im (không còn tiến trình, không báo lỗi). RAM lúc đó chỉ còn ~950MB khả dụng. Từ đó QC chỉ chạy **tuần tự, 1 Chromium 1 lúc**; phần còn lại của 900 chạy bằng script part2 riêng. Dữ liệu 900 đã lưu (baseline→motionC7) không mất, part2 đo nốt pitch + B1–B7 + C.
2. **`pkill -f` suýt tự kill shell:** QC dùng `pkill -f "chrome-headless"` để dọn process thừa thì lệnh tự match chính shell đang chạy (SIGTERM). Đã dừng ngay, từ đó chỉ kill bằng PID chính xác. (Luật nhà cấm `pkill -f` — QC vi phạm 1 lần, ghi lại để không lặp.)
3. **Mouse-drag không cuộn được `.map-scroll`:** drag chuột 320px cho `scrollLeft` giữ 0 — mouse-drag không sinh scroll trên div (chỉ chọn text). Đã đổi sang vuốt touch thật qua CDP `Input.dispatchTouchEvent` (1440 + 390 đều đổi counter đúng). Bài học: đừng dùng mouse-drag để test vuốt.
4. **Vuốt touch 390 lần đầu sai tọa độ:** swipe 300px từ 70% rộng (x≈260) kết thúc ở x âm ngoài màn hình → không cuộn. Đã chạy lại với swipe 200px trong giới hạn (x 292→92): "2 / 7" → "3 / 7" đúng.
5. **Screenshot hay treo dưới SwiftShader:** full-page screenshot tab Analysis 1440 timeout 120s; element screenshot `.maps-section` 390 treo >10 phút (phải kill PID); clip screenshot 390 cũng treo. QC chuyển sang element screenshot `.maps-section` ở 1440/900 (thành công) và bỏ ảnh Analysis 390 (dùng số đo + ảnh 900/1440 thay thế). Ảnh viewport/stats/tabbar 390 trong run chính bị modal cầu thủ che (B1 không đóng modal) — đã chụp lại sạch trong run verify (modal + KPI) và run fade (tabbar clip).
6. **Đọc `opacity` của fade ngược class 2 lần** (off mà opacity 1; on mà opacity 0) — đo lại sạch trong run lean: chỉ 1 phần tử `.v85-tabfade`, lúc tải class `on` + opacity 1 (đúng); ảnh clip start/end xác nhận bằng mắt. Các lần đọc ngược không tái hiện được → ghi là artifact đo, không phải lỗi sản phẩm.
7. **Tải trang headless thỉnh thoảng timeout:** 2/6 lượt counter (run 3, run 5) + 1 lần ở counter v1: `goto` timeout 60–120s với file local 12MB (không có pageerror khi tải được). 10+ lượt tải khác (probe chính, part2, reduced, verify, follow-up) đều thành công. Ghi là flakiness môi trường headless/SwiftShader (RAM thấp), không kết luận là lỗi sản phẩm — nhưng ba nên biết file 12MB tải chậm trên máy yếu.
8. **Bug parser nhỏ ở run đầu của QC84 không liên quan** — script QC85 viết mới, không tái sử dụng probe cũ.

## Đối chiếu với số builder (sau khi đo xong)

Khớp: MAIN/FULL, squad 22, GOL 4,83, FT 1:0, seek 30 → 21:41 + 1:0, xG 0,21 + chi tiết 2 cú sút, metric short label, counter "1 / 7" lúc tải + tới card 4/max ở cả 3 viewport, tabbar fade + Analysis tới được, grid areas + 1 điểm gãy 1100px, lề 80px, 4 bug tự bắt (maps-section ≤ workspace, tabbar cuộn được, counter ổn định).
Khác: (1) **F-B1 — builder NOTE §2 dòng 4 claim KPI expand "✅ HẾT" ở 390 ("mở rộng + span 2 trong grid 1 cột, thu về được")** — QC đo lại: mở rộng được và thu về được là đúng, nhưng layout các card còn lại vỡ (pass 34px) — builder chỉ kiểm tra card mở rộng, không đo card còn lại. (2) Hero clock lúc tải: builder 21:11, QC đo 21:12 lúc tải tươi (làm tròn phút + playback). (3) Stripe: QC đo min 2,00 (1440) / 2,03 (900) / 1,69 (390) — thấp hơn claim 2,46/2,47/2,65 do khác phương pháp, cùng kết luận ≥1,5. (4) Bấm card map: builder claim "counter đổi", QC đo counter **không** đổi (NB-1).

## Giới hạn headless (ghi rõ)

- Headless Chromium + SwiftShader (không phải GPU/máy thật): hiệu ứng glow/shimmer chỉ chứng minh bằng class + computed style + ảnh tĩnh, không chứng minh được độ mượt chuyển động trên máy thật.
- Safe-area / notch / màn hình máy thật (Oppo Find N5) **không chứng minh được** bằng headless.
- Seek/click là JS-dispatched qua slider/button thật của app; vuốt là CDP touch events (không phải chạm vật lý); phát lại tự động đã dừng (`playing=false`) để đo t=0, trừ lần đo hero clock lúc tải tươi.
- Số đo nhãn là snapshot theo camera đang chạy (vị trí cầu thủ thay đổi theo frame).
- File 12MB + SwiftShader làm mỗi run 14–21 phút; screenshot đôi khi treo (xem § Sự cố probe).

## Bằng chứng (script + JSON + ảnh của QC)

Thư mục `~/workspace/your_files/v8-5-audit-fix-shots/qc-indep/`:

- Báo cáo này: [QC-INDEPENDENT.md](sandbox://workspace/your_files/v8-5-audit-fix-shots/QC-INDEPENDENT.md)
- JSON đo: [qc85-1440-main.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-main.json) · [qc85-390-main.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-main.json) · [qc85-900-main.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-900-main.json) (tới motionC7) · [qc85-900-part2.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-900-part2.json) · [qc85-1440-reduced.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-reduced.json) · [qc85-counter-1440.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-counter-1440.json) · [qc85-followup-1440.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-followup-1440.json) · [qc85-followup-390.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-followup-390.json) · [qc85-390-verify.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-verify.json) · [qc85-390-swipe3.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-swipe3.json) · [qc85_stripe.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_stripe.json)
- Script: [qc85_probe.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_probe.mjs) · [qc85_part2_900.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_part2_900.mjs) · [qc85_reduced.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_reduced.mjs) · [qc85_counter.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_counter.mjs) · [qc85_counter2.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_counter2.mjs) · [qc85_followup.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_followup.mjs) · [qc85_verify390.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_verify390.mjs) · [qc85_retry390lean.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_retry390lean.mjs) · [qc85_fade390.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_fade390.mjs) · [qc85_retry390.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_retry390.mjs) (bản retry bị kẹt ở screenshot, đã thay bằng bản lean) · [qc85_stripe.py](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85_stripe.py)
- Ảnh tự chụp + tự xem: [qc85-1440-main-viewport.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-main-viewport.png) · [qc85-1440-main-goal.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-main-goal.png) · [qc85-1440-main-pitch.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-main-pitch.png) · [qc85-1440-main-squads-detail.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-main-squads-detail.png) · [qc85-1440-main-stats-expanded.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-main-stats-expanded.png) · [qc85-390-main-viewport.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-main-viewport.png) · [qc85-390-main-goal.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-main-goal.png) · [qc85-390-main-pitch.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-main-pitch.png) · [qc85-390-verify-modal.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-verify-modal.png) · [qc85-390-verify-kpi-expanded.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-verify-kpi-expanded.png) · [qc85-390-fade-start.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-fade-start.png) · [qc85-390-fade-end.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-390-fade-end.png) · [qc85-900-main-viewport.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-900-main-viewport.png) · [qc85-900-part2-analysis.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-900-part2-analysis.png) · [qc85-followup-1440-analysis.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-followup-1440-analysis.png) · [qc85-1440-reduced.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-indep/qc85-1440-reduced.png)
