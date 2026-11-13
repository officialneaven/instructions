# QC ĐỘC LẬP — viewer v8.4 (vòng 2, chu trình cải thiện viewer 24 giờ)

- **File QC:** `~/workspace/your_files/tactical-lab-matchviewer-real-v8-4-lessons.html`
- **md5:** `e04a099cf3bd9a83f9fc5ed639b6398b` (12.269.076 byte — khớp task, kiểm tra lại cuối QC vẫn đúng)
- **Ngày QC:** 2026-11-06 (tối, +07)
- **QC:** agent độc lập (không phải người build). Không sửa file viewer, không deploy, không đăng công khai.
- **Trạng thái:** ☐ Not done (không ghi `green_bug_free` — vòng lặp 24 giờ còn vòng 3)

## VERDICT: PASS

Tất cả 9 nhóm kiểm tra F1–F9 đều đạt theo cổng đã giao. Có **01 finding KHÔNG CHẶN** (F4-NB1 — label tốc độ tối đa bị cắt một nửa ở 1440, xem dưới) và 03 quan sát ngoài cổng (đã có từ trước, không thuộc scope vòng 2). Finding không chặn không đổi verdict vì cổng F4 như đã giao là "DOM đủ chữ" + giá trị đúng — cả hai đều đạt; phần hiển thị bị cắt được ghi đầy đủ bằng chứng và có hướng sửa 1 dòng cho vòng 3. Nếu ba/parent muốn nâng F4-NB1 thành chặn thì chỉ cần sửa 1 dòng đó rồi QC lại riêng F4 (không cần chạy lại toàn bộ).

## Phương pháp (đo lại hoàn toàn, không dùng số builder)

- **Playwright headless Chromium** (`~/.cache/ms-playwright` chromium-1243, SwiftShader), `file://`, từng viewport chạy riêng: **1440×900, 900×900, 390×844**, cộng 1 run context `prefers-reduced-motion: reduce` (1440) và 2 run tải thật (fresh load + CPU throttle 10×).
- Script QC tự viết (không copy probe/verify của builder hay người hoàn thiện; `probe-v84.json` / `verify-v84.json` chỉ đối chiếu sau khi đo xong — kết quả khớp, xem § Đối chiếu):
  - [qc84_probe.mjs](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_probe.mjs) — probe chính theo viewport/mode
  - [qc84_fixup.mjs](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_fixup.mjs) — đo lại 5 bước 1440 (xem § Sự cố probe)
  - [qc84_pitch.mjs](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_pitch.mjs) — chụp đủ rect canvas
  - [qc84_glb.mjs](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_glb.mjs) — hit-test `#glb-status` trong lúc tải thật
  - [qc84_data.py](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_data.py) — tính lại số DATA từ `engine-window-v3.json` + DATA nhúng trong HTML
  - [qc84_stripe.py](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_stripe.py) — đo stripe trên ảnh chụp thật
- **Seek/click:** lái qua slider thật của app (`window._veoSlider.set(t)` → handler `update` của app) và bấm nút thật (`#timelineToggle`, nút reset trong `.v84-empty`); `state.playing=false; state.t=0; sync()` chỉ để dừng phát sau khi tải. Đây là thao tác JS-dispatched, không phải click chuột vật lý (xem § Giới hạn).
- **Số DATA tính lại độc lập** ([qc84_data.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_data.json)): 601 frame / 50 event / 22 cầu thủ; 2 cú sút expectation 0,06 (Fernandes đá phạt t=18,4) + 0,15 (Šeško đánh đầu t=30,0) → xG 0,21, TB 0,105/sút, cả 2 đều MU; tốc độ (loại 20 frame reset lưới 0,1s: 172–181, 292–301; n=12.782 player-frame): max **5,21 m/s = Jurriën Timber (ARS_DR1)**, TB 1,3368 → 1,34, độ lệch chuẩn (population) 1,4548 → 1,45, trung vị 0,94, 0 frame >6 m/s ngoài reset; quãng đường (tổng `p.dist` nhúng trong HTML): **MU 801,1 m · ARS 907,3 m · chênh 106,2 m** (đối chiếu speed×dt: MU 801,1 / ARS 907,6 — lệch 0,3 m ở ARS do làm tròn từng cầu thủ; số hiển thị khớp đúng tổng `p.dist`). Bàn duy nhất: Šeško đánh đầu từ phạt góc t_rel=30,0.
- **Mắt thấy:** tự mở ảnh viewport 1440 + 390, pitch 1440 + 390, goal t=30, empty-rail 1440 + 390, loading (slowload + glb stage). Chi tiết ở từng mục.

## Bảng kết quả F1–F9

| # | Kiểm tra | 390 | 900 | 1440 | Kết luận |
|---|---|---|---|---|---|
| F1 | Stripe ≥1,5 mọi hàng (ảnh thật, clip đúng rect canvas) + sân xanh (G-R > 0) | 2,64–5,04 (hàng sân sạch) | 2,51–3,22 | 2,58–3,22 | **PASS** |
| F2 | `#scoreboard`/`#top-clock`/`.demo` không tồn tại (do thiết kế); hero đổi theo seek; 0 lỗi sau bỏ topbar | null/null/null | null/null/null | null/null/null | **PASS** |
| F3 | Hero-scorer đúng chữ lúc tải | ✓ | ✓ | ✓ | **PASS** |
| F4 | xG delta + max speed + label (DOM đủ chữ); kiểm tra riêng cắt "…" ở 1440 | DOM đủ; hiện đủ | DOM đủ; hiện đủ 1 dòng | DOM đủ; **HIỂN THỊ BỊ CẮT** | **PASS cổng + 1 finding KHÔNG CHẶN (F4-NB1)** |
| F5 | `#ft-dist-teams` đúng chữ | ✓ | ✓ | ✓ | **PASS** |
| F6 | Loading / empty / `#glb-status` trong lúc tải thật | ✓ (skeleton + empty) | ✓ | ✓ (cả hit-test lúc tải) | **PASS** |
| F7 | Pill `#v84-progress` 0/3 → 1/3 (t=18,4) → 3/3 (t=30) | ✓ | ✓ | ✓ | **PASS** |
| F8 | Hồi quy v8.3 (0 lỗi; MAIN/FULL; seek 30; squad 22; GOL ≥4,5; FT; topbar full-bleed; không tràn; 0 nhãn cắt; motion C7 fire motion-ON, KHÔNG fire reduced-motion) | ✓ | ✓ | ✓ (cả 2 context motion) | **PASS** |
| F9 | md5 v8.1/v8.2/v8.3 không đổi | 6bc9fc94… / b560dd0a… / 2a601c37… (khớp) | | | **PASS** |

Tổng 0 `pageerror` / 0 `console-error` trong cả 5 run (1440 main ×2, 390, 900, 1440 reduced) + 2 run tải thật.

## Chi tiết từng mục

### F1 — Sân + stripe (ảnh chụp thật, element screenshot đúng rect canvas)

Phương pháp riêng: mỗi ảnh pitch chia 6 hàng (15/25/40/50/75/85% chiều cao), mỗi hàng 17 cửa sổ, median từng kênh màu; tỉ lệ = mean luminance nhóm sáng / nhóm tối (ngưỡng giữa min/max); G-R = mean(G−R).

| Viewport | Ảnh | Tỉ lệ từng hàng | G-R | Kết luận |
|---|---|---|---|---|
| 1440 (785×620) | [qc84-1440-main-pitch.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-main-pitch.png) | 2,80 / 2,85 / 2,72 / 2,58 / 3,22 / 3,22 | 39,6–70,9; xanh chiếm ưu thế 17/17 mọi hàng | PASS |
| 900 (866×380) | [qc84-900-main-pitch.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-900-main-pitch.png) | 2,51 / 3,20 / 2,99 / 2,92 / 3,22 / 3,22 | 41,6–68,4; 16–17/17 | PASS |
| 390 (356×340) | [qc84-390-main-pitch.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-390-main-pitch.png) | hàng sân sạch 15/25/40/50%: 3,56 / 5,04 / 3,22 / 2,64 | 16,9–59,6 (xem ghi chú) | PASS |

- **Mắt thấy:** sân xanh lá tươi, dải stripe sáng/tối xen kẽ đọc rõ như vệt cắt cỏ; biên xa xanh, không còn olive (ảnh pitch 1440 + 390 tự mở). Nhãn 3D trên sân đọc được, không cắt.
- **Ghi chú đo 390 (không phải lỗi sản phẩm):** hàng 75% (tỉ lệ 9,76) và 85% (38,95; chỉ 2/17 cửa sổ xanh chiếm ưu thế) **không phải mặt sân** — ảnh pitch 390 cho thấy đáy canvas bị legend "MU · 11 cầu thủ…" + bottombar transport đè lên (cùng lớp lỗi chọn hàng như N-6 của note). Hai hàng này loại khỏi kết luận stripe, cổng 390 kết luận trên 4 hàng sân sạch (2,64–5,04). Hàng 15% ở 390 (G-R 16,9; 10/17 xanh chiếm ưu thế) bị 2 pill tối trên đỉnh sân (TACTICAL CAMERA / TV Broadcast) che một phần — vẫn xanh chiếm ưu thế và tỉ lệ 3,56.
- Tokens trên disk khớp: `tokens-v7.json` version **8.4.0**, `pitch/stripe-a #43a047`, `stripe-b #1b5e20`, `pitch-dark #0e2a13`.

### F2 — Đơn giản hoá (Scope 2)

- `#scoreboard` / `#top-clock` / `.demo`: `null` ở cả 3 viewport — **do thiết kế** (§2 note), không phải regression.
- Hero-score/hero-clock vẫn đổi đúng theo seek (lái qua `driveHero84`): t=0 `0 – 0 / 21:11` → t=18,4 `0 – 0 / 21:30` → t=30 `1 – 0 / 21:41` (cả 3 viewport; xem F7/F8).
- 0 `pageerror` / 0 `console-error` sau khi bỏ topbar (5 run). Topbar giờ chỉ còn brand + 3 nút (mắt thấy ảnh viewport 1440 + 390).

### F3 — Câu hỏi màn hình (Scope 3)

Hero-scorer lúc tải, cả 3 viewport, đúng từng chữ: **`VÀO! Benjamin Šeško — đánh đầu từ phạt góc · 21:41`** (mắt thấy: 1440 1 dòng, 390 xuống 2 dòng vẫn đọc tốt).

### F4 — Neo số (Scope 4)

- xG delta (`#kpi-xg-delta`), cả 3 viewport: **`0.06 + 0.15 · 2 sút (MU 2 · ARS 0) · TB 0.105/sút`**; `#kpi-xg-value` = `0.21`; `#ft-xg` = `0.21 (MU 0.21 · ARS 0.00) · xGoT BLANK`. Khớp số DATA tính lại (§ Phương pháp).
- Max speed (`#maxspeed`): **`5.21 m/s`**; label DOM đủ chữ ở cả 3 viewport: **`Tốc độ tối đa cửa sổ · TB 1.34 m/s · độ lệch 1.45`**; `#ft-shots` = `2 sút · 1 bàn · tốc độ tối đa 5.21 m/s (Jurriën Timber)`.
- **Kiểm tra riêng (N-1) — label có bị cắt ở rail insight 1440 không: CÓ, đã xác nhận bằng 2 cách độc lập:**
  - Đo DOM (1440, 2 run độc lập — main + fixup): span label rect 68×49 trong card 86px; `scrollHeight 81 > clientHeight 49` → **verticallyClamped = true**; `-webkit-line-clamp: 3`, 6 dòng text thực tế (Range rects) nhưng chỉ hiện 3 dòng; `overflow: hidden`.
  - Mắt thấy (ảnh viewport 1440 + ảnh goal t=30): label hiện **`Tốc độ tối đa cửa sổ · TB 1.34 m…`** — phần **`· độ lệch 1.45` không thấy**.
  - Đối chứng: 390 hiện đủ (rect 144×32, scrollH = clientH = 32, không clamp); 900 hiện đủ 1 dòng (399×16, không clamp). Chỉ 1440 bị cắt.
  - → **Finding F4-NB1 (KHÔNG CHẶN)** — xem § Findings.

### F5 — Một cặp so sánh (Scope 5)

`#ft-dist-teams`, cả 3 viewport: **`MU 801.1 m · ARS 907.3 m · ARS hơn 106.2 m`**. Khớp tổng `p.dist` tính lại (§ Phương pháp).

### F6 — Loading / empty / error states (Scope 6)

**(a) Loading — skeleton:**
- Trong lúc tải thật (fresh load + CPU throttle 10×, 1440 — [qc84-1440-slowload.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-slowload.json)): `#stage-skeleton` `display: block`, `position: absolute`, rect **bằng đúng rect stage tại từng thời điểm lấy mẫu** (785×756,75 lúc layout đang ổn định → 785×819,75), `::after` shimmer **`v65Shimmer`, 2,2s**. Sau tải: `display: none`, vẫn `position: absolute`, shimmer giữ nguyên (cả 3 viewport).
- Mắt thấy (ảnh [qc84-1440-slowload-loading.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-slowload-loading.png) lúc tải): stripe xanh phủ kín stage + dot tên cầu thủ (Mazr, Tzol, Rash, Timb, Lamm…), không còn nền đen. Shimmer trắng 14% trên ảnh tĩnh gần như không thấy — chỉ chứng minh bằng computed style (đồng ý với §6a note).

**(b) Empty — filter 0-event:**
- Lái đúng đường render thật (`state.eventFilter='Cắt bóng'; renderEvents()`), cả 3 viewport: **0 row** `.event`, `.v84-empty` hiện với số thật **`0/50`**, caption sau 800ms (chờ MutationObserver) đúng **`Đang hiện 0/50 sự kiện — bấm "Xem đủ timeline" để xem hết.`**, rail-count `0 EVENTS · MAIN`, text hộp: `Không có sự kiện nào ở nhóm này trong cửa sổ 60 s. Nhóm "Cắt bóng" có 0/50 sự kiện trong DATA — …`. Bấm nút reset (`Hiện tất cả sự kiện`) → **về 3 row**, empty biến mất, filter về `all`, caption về `3/50`.
- **Ảnh empty khi đã scroll tới rail (N-3 — đã chụp lại đúng cách):** [qc84-1440-fixup-empty-rail.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-fixup-empty-rail.png) (1440) và [qc84-390-main-empty-rail.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-390-main-empty-rail.png) (390) — thấy rõ hộp empty + nút reset. (Ảnh viewport empty thường [qc84-1440-main-empty.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-main-empty.png) cũng có.)
- Xác nhận giới hạn đã ghi trong note: **không có chip nào bấm được dẫn tới empty** — `#eventChips .chip[data-ev="Cắt bóng"]` không tồn tại ở cả 3 viewport (chip chỉ sinh cho nhóm có event). Empty state chỉ chạm được qua filter nhóm taxonomy 0-event; đây là phòng thủ đúng đường render, không phải case bịa.

**(c) `#glb-status` trong lúc tải THẬT (N-2 — kiểm tra riêng):**
- Fresh load + CPU throttle 10×, lấy mẫu liên tục: text **`Đang tải mô hình 3D…`** hiện rõ (`display: block`, rect 138×26, `z-index: 8`) tại các mốc 2,14s / 6,04s / 12,12s / 16,43s / 19,32s; sau tải đổi thành `Đã tải: sân Euro Arena + 22 cầu thủ xương khớp` rồi auto-hide sau 5s (pre-existing). ([qc84-1440-slowload.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-slowload.json))
- Hit-test đích danh ([qc84-1440-glb.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-glb.json)): sau khi scroll stage vào viewport trong lúc tải (t=2,88s), `elementFromPoint` tại tâm chữ (179, 804) trả về **đúng `#glb-status`** (`topIsStatus: true`, z-index 8) — chữ không bị skeleton (z-index 3) hay legend (z-index 7) che. Fix z-index 8 của §8 bug #1 đã có tác dụng trong lúc tải thật.
- Lưu ý: lần đo slowload đầu `topAt` trả `null` do lỗi tọa độ của chính script QC (dùng tọa độ page thay vì viewport khi element nằm dưới fold) — đã đo lại đúng bằng `qc84_glb.mjs` (tọa độ viewport), kết quả trên là kết quả đo lại.

### F7 — Tiến độ khoảnh khắc chính (Scope 7)

Pill `#v84-progress` (`.transport`), cả 3 viewport: t=0 **`Đã xem 0/3 khoảnh khắc chính`** → t=18,4 **`Đã xem 1/3 khoảnh khắc chính`** (21:30) → t=30 **`Đã xem 3/3 khoảnh khắc chính`** (21:41). Nhảy 1→3 ở t=30 là thật (sút + bàn Šeško cùng tick 30,0).

### F8 — Hồi quy v8.3

| Kiểm tra | 390 | 900 | 1440 | 1440 reduced |
|---|---|---|---|---|
| pageerror / console-error | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Tràn ngang (docW = innerW) | 390 = 390 | 900 = 900 | 1440 = 1440 | 1440 = 1440 |
| Topbar full-bleed | ✓ (390) | ✓ (900) | ✓ (1440) | ✓ |
| MAIN / FULL / về MAIN (bấm nút `#timelineToggle` thật) | 3 / 50 / 3 | 3 / 50 / 3 | 3 / 50 / 3 | 3 / 50 / 3 |
| Squad | 22 PLAYERS SHOWN | 22 | 22 | 22 |
| Seek 30 → clock + hero | 21:41 + 1 – 0 | 21:41 + 1 – 0 | 21:41 + 1 – 0 | 21:41 + 1 – 0 |
| GOL contrast (trắng trên #dc2626, computed style thật) | 4,83:1 | 4,83:1 | 4,83:1 | 4,83:1 |
| FT `MU 1 – 0 ARS` lúc tải + sau seek 30 | ✓ | ✓ | ✓ | ✓ |
| Nhãn trong sân / cắt / dưới topSafe 64px | 8 / 0 / 0 | 12 / 0 / 0 | 9 / 0 / 0 | 9 / 0 / 0 |
| Tap target play/motion/camera/seek-next/prev | 44px | 44px | 44px | 44px |
| Motion C7 (seek 5→30) | fire đủ | fire đủ | fire đủ | **KHÔNG fire** |
| Motion toggle mặc định | `Motion: Bật`, pressed=true | Bật | Bật | **`Motion: Tắt`, pressed=false, body `v83-no-motion`** |

- **Motion C7 context motion-ON** (1440/900/390, seek 5→30; phase 5 `Chuyển trạng thái tấn công` → 30 `Tấn công có tổ chức`): glow class `v83-goal-glow-on` + animation `v83GoalGlow` + opacity **0,85** (đọc ngay sau seek), hero countup class + animation `v83CountUp`, phase fade cả `#phase-desc` + `#phaseStepLabel`. Ảnh goal t=30: [qc84-1440-fixup-goal.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-fixup-goal.png).
- **Motion C7 context reduced-motion (N-4 — lần đầu verify lại trong v8.4):** `matchMedia('(prefers-reduced-motion: reduce)')` = true; toggle mặc định `Motion: Tắt`, `aria-pressed=false`, body có `v83-no-motion`; seek 5→30: glow class **false**, animation **none**, opacity **0**, hero countup **false**, phase fade **false/false** — nhưng dữ liệu vẫn đổi đúng (hero 1 – 0, 21:41, progress 3/3). Shimmer skeleton cũng tắt (`animationName: none`, 0s) trong context này.
- **Nhãn 3D:** 22 `div.plabel3d` tồn tại ở mọi viewport; số nhãn nằm trong rect sân: 9 (1440), 12 (900), 8 (390) — 13/10/14 nhãn còn lại nằm ngoài rect sân (x tới −1626…+1662) nhưng **không nhìn thấy** vì `#labels3d` có `overflow: hidden`; trong số nhãn nhìn thấy: 0 cắt, 0 truncated (`scrollWidth` không vượt `clientWidth`), 0 dưới topSafe 64px. (Lần đo đầu của QC đếm 0 nhãn do chọn sai selector `span` — đã sửa thành `.plabel3d` và đo lại; xem § Sự cố probe.)

### F9 — md5 các bản cũ

Kiểm tra đầu và cuối QC, không đổi: v8.1 `6bc9fc948e6be57c8b583e91c8f8cb3f`, v8.2 `b560dd0a37210375072676410f46b3da`, v8.3 `2a601c3772a770d58f8b58f4965872b4` (v8-rebuild `ade98061d3e0d163008af6771c7c3876` cũng không đổi). File v8.4 `e04a099cf3bd9a83f9fc5ed639b6398b` khớp task.

## Findings

### F4-NB1 — KHÔNG CHẶN: label neo tốc độ tối đa bị cắt một nửa ở 1440

- **Bằng chứng đo:** 1440, card metric 86px: span label rect 68×49; `scrollHeight 81 > clientHeight 49`; `-webkit-line-clamp: 3` trên 6 dòng text thật; hiển thị `Tốc độ tối đa cửa sổ · TB 1.34 m…` (mắt thấy ảnh viewport 1440 + ảnh goal). Phần `· độ lệch 1.45` không thấy. 390 (card 162px, 2 dòng) và 900 (card 417px, 1 dòng) hiện đủ.
- **Vì sao không chặn:** cổng F4 như đã giao là giá trị đúng + "DOM đủ chữ" — cả hai đạt; giá trị 5,21 m/s hiện đầy đủ, TB 1,34 vẫn đọc được (`TB 1.34 m`); chỉ mất phần độ lệch chuẩn ở đúng 1 viewport; dữ liệu đầy đủ trong DOM và hiện đủ ở 390/900.
- **Builder cần sửa (1 dòng mỗi finding — chỉ 1 finding):** rút ngắn label (ví dụ `Tốc độ tối đa · TB 1.34 · σ 1.45`) hoặc nới rộng card metric ở rail 1440 để đủ 6 dòng/clamp ≥ 6 dòng — rồi QC lại riêng F4 ở 1440.

## Quan sát (không phải finding, không thuộc scope vòng 2)

1. **13/22 nhãn 3D nằm ngoài rect sân ở 1440** (x −1510…+1662; 900: 10 nhãn; 390: 14 nhãn) — do phép chiếu 3D cho cầu thủ ngoài frustum camera; chúng vô hình nhờ `overflow: hidden` của `#labels3d`, không gây nhãn cắt nửa. Đã có từ trước (v8.3 QC cũng ghi "9 nhãn thấy"), không phải regression v8.4. Ứng viên vòng sau nếu ba muốn: ẩn hẳn nhãn ngoài frustum thay vì để tọa độ trôi xa.
2. **Dải đen dưới sân ở desktop (N-5):** stage 1440 cao 859px vs canvas 620px (đo: stage 820 lúc t=0 → 859 sau tải; canvas luôn 620) — thấy rõ trong ảnh stage lúc tải (dải tối dưới sân + legend). Ở 900 (866×380 = canvas) và 390 (356×340 = canvas) không có. Đã có từ trước, ngoài scope vòng 2.
3. **Đáy canvas 390 bị legend + bottombar đè trong ảnh element screenshot** — layout sticky có sẵn, không phải lỗi v8.4; chỉ ảnh hưởng cách chọn hàng đo stripe (xem F1).

## Đối chiếu với số builder / người hoàn thiện (sau khi đo xong)

Tất cả các số chính đều khớp: stripe 1440 (tôi 2,58–3,22 trên full canvas vs builder 1,79–1,91 — khác phương pháp đo nhưng cùng kết luận ≥1,5; phương pháp của tôi lấy mean nhóm sáng/tối nên số cao hơn), xG / tốc độ / quãng đường / progress / empty / skeleton / motion-ON đều khớp §9 + §13.1. Điểm khác duy nhất so với note: **N-1 (label cắt ở 1440) tôi xác nhận bằng cả đo clamp dọc lẫn mắt thấy** (note chỉ thấy bằng mắt); **N-4 (reduced-motion) tôi verify lần đầu trong v8.4** (note ghi chưa verify); **N-3 (ảnh empty không thấy hộp) tôi đã chụp lại khi scroll tới rail** — hộp empty thấy rõ ở cả 1440 và 390.

## Sự cố probe của chính QC (ghi thật, không giấu)

1. **Bug parser arg** (`return [[k, v]]` thay vì `[k, v]`): run "390" đầu tiên thực ra chạy 1440 và ghi đè `qc84-1440-main.json` của run 1 (455s). Đã sửa parser, verify lại, và chạy lại 390 thật. Dữ liệu 1440 không mất: run 2 (344s, script đã vá) + run fixup (181s) đo lại toàn bộ và nhất quán với nhau; file JSON 1440 hiện tại là của run 2. Ảnh pitch 1440 run 1 (785×487, clip vượt viewport) đã thay bằng element screenshot đủ 785×620.
2. **Screenshot timeout 30s mặc định:** run 1 mất bước motion + emptyState ở 1440 (DOM đã đo nhưng step throw trước khi lưu). Đã vá: screenshot timeout 120s + lưu JSON dần sau mỗi bước + lưu DOM trước khi chụp; fixup đo lại đủ cả hai bước.
3. **Selector nhãn sai lúc đầu** (`#labels3d span` → 0 nhãn): nhãn thật là `div.plabel3d`. Đã sửa và đo lại.
4. **Hit-test `#glb-status` lần đầu trả null** do dùng tọa độ page thay vì viewport. Đã đo lại bằng `qc84_glb.mjs` (tọa độ viewport) — kết quả `topIsStatus: true`.

## Giới hạn headless (ghi rõ)

- Headless Chromium + SwiftShader (không phải GPU/máy thật): hiệu ứng glow/shimmer chỉ chứng minh bằng class + computed style + ảnh tĩnh, không chứng minh được độ mượt chuyển động trên máy thật.
- Safe-area / notch / màn hình máy thật (Oppo Find N5) **không chứng minh được** bằng headless.
- Seek/click là JS-dispatched qua slider/button thật của app (không phải chạm/click vật lý); phát lại tự động đã dừng (`playing=false`) để đo t=0.
- Skeleton rect trong lúc tải chỉ lấy mẫu trực tiếp ở 1440 (throttle 10×); 390/900 suy từ cùng rule CSS `inset: 0` + kiểm tra sau tải (position absolute, shimmer 2,2s).
- GLB nhúng base64 trong file (không fetch mạng) nên "network chậm" được mô phỏng bằng CPU throttle 10×, không phải throttle mạng thật.

## Bằng chứng (script + JSON + ảnh của QC)

Thư mục `~/workspace/your_files/v8-4-lessons-shots/qc-indep/`:

- Báo cáo này: [QC-INDEPENDENT.md](sandbox://workspace/your_files/v8-4-lessons-shots/QC-INDEPENDENT.md)
- JSON đo: [qc84-1440-main.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-main.json) · [qc84-390-main.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-390-main.json) · [qc84-900-main.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-900-main.json) · [qc84-1440-reduced.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-reduced.json) · [qc84-1440-fixup.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-fixup.json) · [qc84-1440-slowload.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-slowload.json) · [qc84-1440-glb.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-glb.json) · [qc84_data.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_data.json) · [qc84_stripe.json](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_stripe.json)
- Script: [qc84_probe.mjs](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_probe.mjs) · [qc84_fixup.mjs](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_fixup.mjs) · [qc84_pitch.mjs](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_pitch.mjs) · [qc84_glb.mjs](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_glb.mjs) · [qc84_data.py](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_data.py) · [qc84_stripe.py](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84_stripe.py)
- Ảnh tự chụp + tự xem: [qc84-1440-main-viewport.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-main-viewport.png) · [qc84-390-main-viewport.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-390-main-viewport.png) · [qc84-900-main-viewport.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-900-main-viewport.png) · [qc84-1440-main-pitch.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-main-pitch.png) · [qc84-390-main-pitch.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-390-main-pitch.png) · [qc84-900-main-pitch.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-900-main-pitch.png) · [qc84-1440-fixup-goal.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-fixup-goal.png) · [qc84-1440-fixup-empty-rail.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-fixup-empty-rail.png) · [qc84-390-main-empty-rail.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-390-main-empty-rail.png) · [qc84-1440-slowload-loading.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-slowload-loading.png) · [qc84-1440-glb-loading-stage.png](sandbox://workspace/your_files/v8-4-lessons-shots/qc-indep/qc84-1440-glb-loading-stage.png)
