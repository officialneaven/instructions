# QC ĐỘC LẬP — Viewer v8.3 (vòng 1, chu trình cải thiện viewer 24 giờ)

- **Verdict: PASS** — không có finding chặn. Không sửa file nào.
- **Ngày QC:** 2026-11-06 (chạy 10:47–11:16 giờ VN).
- **File kiểm:** `tactical-lab-matchviewer-real-v8-3-lessons.html` — md5 `2a601c3772a770d58f8b58f4965872b4`
- **File gốc đối chiếu:** `tactical-lab-matchviewer-real-v8-2-denoise.html` — md5 `b560dd0a37210375072676410f46b3da`
- **Phương pháp:** script Playwright tự viết (`qc-indep/qc-v83.mjs`), Chromium headless + SwiftShader WebGL, 3 viewport 390×844 / 900×800 / 1440×900. Mọi số dưới đây là số đo lại của QC, không dùng số của bên build (chỉ dùng note bên build làm claim để đối chiếu). Seek/click là JS-dispatched (xem Giới hạn).
- **Dữ liệu render duy nhất:** `~/workspace/SoccerAnalystAI/soccertrack-data/engine-window-v3.json` — đối chiếu ở mục cuối.

## Kết quả tổng hợp

| Mục | Kết quả |
|---|---|
| F1. Nhãn 3D không cắt | **PASS** — 0 nhãn styleTop âm, 0 nhãn straddle mép, 0 nhãn dưới `.stage-top`, ở cả 3 viewport, lúc settled và sau seek 30. Lỗi v8.2 tái hiện độc lập (xem dưới). |
| F2. Tông sân + contrast nhãn | **PASS** — sân sâu hơn v8.2 rõ rệt theo pixel (luminance 0,38→0,13 ở 1440; 0,22→0,08 ở 390). Contrast nhãn 15,79–17,47:1 trên nền sân đo được (≥4,5:1). |
| F3. Motion bàn thắng | **PASS** — seek 30, motion BẬT: glow fire + count-up fire ở cả 390 và 1440 (và 900); clock 21:41, hero 1–0. |
| F4. Motion tắt được + reduced-motion | **PASS** — mặc định motion **BẬT** (`Motion: Bật`, aria-pressed=true). Tắt → không fire; bật lại → fire lại. Reduced-motion (390 + 1440): mặc định `Motion: Tắt`, không fire. |
| F5. Chuyển phase | **PASS** — seek 5→30: `Chuyển trạng thái tấn công` → `Tấn công có tổ chức`, fade fire trên cả `#phase-desc` và `#phaseStepLabel`, cả 3 viewport. |
| F6. Hồi quy v8.1/v8.2 | **PASS** — 0 pageerror; MAIN 3 / FULL 50 / về MAIN 3; seek 30 → 21:41 + 1:0; squad 22 hàng; GOL 4,83:1; FT `MU 1 – 0 ARS` lúc tải và sau seek; topbar full-bleed; không tràn ngang ở cả 3 viewport. |
| F7. Không ghi đè | **PASS** — md5 v8.2 / v8.1 / `tokens-v8.json` giống hệt trước và sau khi QC. |

## F1. Nhãn 3D không cắt — PASS

Đo bằng `getBoundingClientRect` + `style.top`/`style.left` của cả 22 nhãn `.plabel3d`, so với rect của `#stage` và `.stage-top` (cao 60px), tại lúc settled (~3s sau load) và sau seek 30. `topSafe` đo live = **64px ở cả 3 viewport**.

**v8.3 — settled và sau seek 30 (cả 3 viewport):**

| Chỉ số | 390 | 900 | 1440 |
|---|---|---|---|
| Nhãn có `styleTop < 0` | 0 | 0 | 0 |
| `min styleTop` | 64 | 64 | 64 |
| Nhãn straddle mép trên/trái/phải/dưới sân | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Nhãn nằm dưới `.stage-top` | 0 | 0 | 0 |
| Nhãn hoàn toàn ngoài khung trái/phải (framing camera, không phải cắt) | 9 / 4 | 6 / 2 | 9 / 4 |

4 nhãn được nêu tên — `styleTop` lúc settled (và sau seek 30 đều = 64):

| Nhãn | v8.3 390 | v8.3 900 | v8.3 1440 | v8.2 390 (đối chiếu) | v8.2 1440 (đối chiếu) |
|---|---|---|---|---|---|
| Tzolis | 64 | 64 | 64 | 4 (nằm dưới overlay 60px → nửa khuất sau tag) | 4 (như 390) |
| Rashford | 64 | 64 | 64 | 4 (như trên) | 4 (như trên) |
| Mazraoui | 64 | 64 | 64 | **−26,0** | **−51,4** |
| Timber | 64 | 64 | 64 | **−20,7** | **−43,3** |

**Lỗi v8.2 tái hiện độc lập bằng đúng phương pháp đo này** (không dùng số bên build): v8.2 settled có 2 nhãn `styleTop` âm ở cả 2 viewport (số đo Mazraoui −51,4 / Timber −43,3 ở 1440 trùng khớp với claim bên build tới 0,1px — phương pháp đo đã được cross-check); Timber straddle mép trên sân ở 390 (nửa trong nửa ngoài); 9 nhãn (390) / 3 nhãn (1440) nằm dưới `.stage-top`, trong đó có Tzolis/Rashford. Ảnh `timing-v82-390-05s.png` thấy rõ nhãn Tzolis cắt nửa sau tag `TACTICAL CAMERA`; ảnh `v82-1440-pitch-settled.png` thấy Tzolis/Rashford cắt nửa ở mép trên; cùng vị trí ở v8.3 (`timing-v83-390-05s.png`, `v83-1440-pitch-settled.png`) nhãn nguyên vẹn dưới thanh tag.

**Timing (probe riêng, mẫu mỗi 0,25s từ load tới 3s):** v8.3 có `minTop = 64`, 0 nhãn âm ngay từ frame đầu tiên nhãn được định vị (390: từ 0,25s; 1440: từ 0,75s). v8.2 có nhãn âm ngay từ frame đầu (390: `minTop = −28,9` từ 0,5s; 1440: `−53,1` từ 0,5s) và **kéo dài** — tới 3s vẫn còn 2 nhãn âm (`minTop −7,0` ở 390; `−16,6` ở 1440, trôi dần theo camera). Đây là lỗi thật, kéo dài nhiều giây, không phải transient.

**Ngoại lệ đã xử lý (không phải lỗi):** ở lần chạy chính, mẫu 390 lúc load+0,5s bắt gặp trạng thái trước frame 3D đầu tiên (22 nhãn chưa có `style.top`, dồn ở góc trái-trên, `visible = 0`). Trạng thái này xuất hiện y hệt ở v8.2 (cả 2 viewport đều `positioned = 0` ở 0,25s trong probe timing) — là độ trễ frame đầu dưới SwiftShader, không phải lỗi v8.3; probe timing chạy lại cho thấy 390 định vị xong từ 0,25s. Xem thêm N-3 và Giới hạn.

## F2. Tông sân + contrast nhãn — PASS

Đo pixel trên ảnh clip đúng vùng `#pitch3d` (cùng vị trí, cùng thời điểm settled, cả 2 bản). Mean toàn canvas (trừ 70px đầu = vùng overlay, trừ 40px cuối):

| Viewport | v8.2 whole-mean | v8.3 whole-mean | Luminance v8.2 → v8.3 |
|---|---|---|---|
| 390 | `#977e5e` | `#51502a` | 0,2225 → 0,0774 |
| 1440 | `#baa379` | `#616929` | 0,3792 → 0,1272 |
| 900 (chỉ v8.3) | — | `#546029` | 0,1047 |

Patch giữa sân (x 35–65%, y 55–75%): v8.2 `#bf9973` (390) / `#c6a178` (1440) → v8.3 `#504a24` (390) / `#6b6525` (1440). Sân v8.3 sâu tông hơn v8.2 thật, ở cả 2 viewport đo được. Mắt thấy trên ảnh: v8.2 be/tan nhạt; v8.3 xanh-olive đậm. (Tông render ra là olive, không phải xanh lá tươi của token — xem N-1.)

Token kiểm chứng trong computed `:root`: `--pitch-stripe-a: #3a8a3e`, `--pitch-stripe-b: #2e7d32` (khớp claim).

**Contrast nhãn (WCAG, tính từ màu thực tế):** chữ trắng `#ffffff` trên pill `rgba(0,0,0,0.65)`:
- Pill phủ trên token stripe-a `#3a8a3e` → **14,29:1**; trên stripe-b `#2e7d32` → **15,13:1** (claim bên build 14,34 / 15,10 — khớp trong sai số làm tròn).
- Pill phủ trên màu sân **đo được** (patch giữa): 390 → **17,47:1**; 900 → **15,81:1**; 1440 → **15,79:1**.
- Tham chiếu: chữ trắng trực tiếp trên sân (không có pill) cũng đạt 5,98–8,95:1 nhờ sân đã tối.
- Tất cả ≥ 4,5:1. **PASS.**

## F3. Motion bàn thắng — PASS

Seek 0→30 (motion BẬT), đọc nhanh ~120ms sau seek:

| Viewport | Glow class | Glow animation | Glow opacity (fast) | Hero count-up | Count-up animation | Clock | Hero | FT |
|---|---|---|---|---|---|---|---|---|
| 390 | `v83-goal-glow-on` | `v83GoalGlow` | 0,85 | true | `v83CountUp` | 21:41 | 1 – 0 | MU 1 – 0 ARS |
| 900 | `v83-goal-glow-on` | `v83GoalGlow` | 0,85 | true | `v83CountUp` | 21:41 | 1 – 0 | MU 1 – 0 ARS |
| 1440 | `v83-goal-glow-on` | `v83GoalGlow` | 0,85 | true | `v83CountUp` | 21:41 | 1 – 0 | MU 1 – 0 ARS |

Sau 1,2s+ (glow hết): class `v83-goal-glow-on` vẫn còn (class tồn tại sau animation), opacity về 0 — đúng thiết kế transient 1,2s. Ảnh `v83-390-goal.png` (mắt thấy): hero `MU 1 – 0 ARS`, clock 21:41, scorer Šeško, phase `Tấn công có tổ chức · 50% · 250 frame`, nhãn Tzolis/Rashford/Mainoo/Fernandes nguyên vẹn.

## F4. Motion tắt được + reduced-motion — PASS

**Trạng thái mặc định lúc tải mới (không reduced-motion):** toggle ghi **`Motion: Bật`**, `aria-pressed="true"`, body không có `v83-no-motion`, cao 44px. Motion mặc định là **BẬT**. Nhãn toggle mô tả đúng trạng thái hiện tại, không gây nhầm. Ảnh bên build cho thấy `Motion: Tắt` lúc tải là ảnh chạy ở chế độ reduced-motion (xem dưới) — không phải mặc định.

**Toggle tắt → seek → bật lại (cả 3 viewport, kết quả giống hệt nhau):**

| Bước | Glow class | Glow anim | Count-up | Phase fade |
|---|---|---|---|---|
| Motion BẬT, seek 30 | `v83-goal-glow-on` | `v83GoalGlow` | true | true |
| Bấm toggle → `Motion: Tắt` (`aria-pressed=false`, body `v83-no-motion`) | `` (đã gỡ) | `none` | false | false |
| Tắt, seek 0 → 30 | `` | `none` | false | false |
| Tắt, seek 5 → 30 (đổi phase) | — | — | — | false / false |
| Bấm toggle → `Motion: Bật`, seek 0 → 30 | `v83-goal-glow-on` | `v83GoalGlow`, opacity 0,85 | true | true |

**`prefers-reduced-motion` (emulate `reducedMotion: reduce`, context mới, 390 + 1440):** lúc tải toggle đã là `Motion: Tắt`, body có `v83-no-motion`, `matchMedia('(prefers-reduced-motion: reduce)') = true`; seek 30 → không glow, không count-up; đổi phase 5→30 → không fade. 0 pageerror. **PASS.**

## F5. Chuyển phase — PASS

Seek 5 → 30 (motion BẬT), cả 3 viewport:

| | t = 5 | t = 30 |
|---|---|---|
| `#phase-title` | `Chuyển trạng thái tấn công` | `Tấn công có tổ chức` |
| `#phaseStepLabel` | `ĐANG XEM · Chuyển trạng thái tấn công · …` | `ĐANG XEM · Tấn công có tổ chức · 50% cửa sổ · 250 frame` |
| `#phase-desc` / `#phaseStepLabel` có class `v83-phase-fade` | true / true (đã fire ở lần đổi phase trước đó trong lúc autoplay) | true / true |

Phase hiển thị khớp phase tính từ `DATA.frames`: t=5 → `attacking_transition`, t=30 → `organised_attack` (đối chiếu mục Dữ liệu). Fade fire đúng lúc đổi phase, trên cả 2 nhãn.

## F6. Hồi quy từ v8.1/v8.2 — PASS

| Hạng mục | 390 | 900 | 1440 |
|---|---|---|---|
| pageerror / console-error | 0 | 0 | 0 |
| MAIN rows (mặc định) | 3 | 3 | 3 |
| FULL rows (sau bấm `Xem đủ timeline (50)`) | 50 | 50 | 50 |
| Về MAIN (sau bấm `Thu gọn: MAIN (3)`) | 3 | 3 | 3 |
| Seek 30 → clock / hero | 21:41 / 1 – 0 | 21:41 / 1 – 0 | 21:41 / 1 – 0 |
| Squad | `22 PLAYERS SHOWN` | `22 PLAYERS SHOWN` | `22 PLAYERS SHOWN` |
| GOL contrast (trắng trên `rgb(220,38,38)`) | 4,83:1 | 4,83:1 | 4,83:1 |
| FT lúc tải | `MU 1 – 0 ARS` | `MU 1 – 0 ARS` | `MU 1 – 0 ARS` |
| FT sau seek 30 | `MU 1 – 0 ARS` | `MU 1 – 0 ARS` | `MU 1 – 0 ARS` |
| Topbar width / clientWidth / scrollWidth | 390 / 390 / 390 | 900 / 900 / 900 | 1440 / 1440 / 1440 |
| Tràn ngang | không | không | không |

Lưu ý: viewer tự autoplay lúc tải (`#v8-play` hiện `Ⅱ`, clock tự chạy 21:11 → 21:13 sau ~2s) — là hành vi có sẵn, QC pause lại trước khi seek.

## F7. Không ghi đè — PASS

md5 trước và sau toàn bộ quá trình QC (giống hệt nhau):

| File | md5 |
|---|---|
| v8.3 (file kiểm) | `2a601c3772a770d58f8b58f4965872b4` |
| v8.2 | `b560dd0a37210375072676410f46b3da` |
| v8.1 (`tactical-lab-matchviewer-real-v8-1-qc-fix.html`) | `6bc9fc948e6be57c8b583e91c8f8cb3f` |
| `tokens-v8.json` (`SoccerAnalystAI/viewer-tokens/tokens-v8.json`) | `507e3e898bca588f611dad2aaedfacf4` |

## Đối chiếu dữ liệu với `engine-window-v3.json` — KHỚP

| Hạng mục | Engine JSON | DATA trong trang v8.3 |
|---|---|---|
| Cửa sổ | 1271,8667 – 1331,8667s | `start_match_s: 1271,8667`, `goal_rel: 30,0` |
| Bàn thắng | t=1301,8667 (rel 30,0), `MU_STC1`, `goal`, note `header from corner` | goal player `Benjamin Šeško` (= MU_STC1), `goal_rel: 30,0` |
| Tỉ số | MU 1 – 0 ARS (`scoreHome 1`, `scoreAway 0`) | FT `MU 1 – 0 ARS`, hero sau seek `1 – 0` |
| Clock tại bàn | 1301,8667s = 21:41,9 | 21:41 |
| Số events trong cửa sổ / MAIN | 50 / `event_counts_full.goal: 1` | 50 events, 3 `_main` |
| Số cầu thủ / frames | 22 / 601 | 22 / 601 |
| Phase counts | — (tính từ frames) | attacking_transition 301, progression 50, organised_attack 250 (tổng 601) |

Không phát hiện số liệu bịa/không khớp dữ liệu render.

## Ghi chú không chặn (N)

- **N-1 — Dải stripe gần như không đọc được trong render.** Tỉ lệ luminance 2 dải đo trên ảnh render: 390 → 1,16; 900 → 1,01; 1440 → 1,02 (token tính toán là 1,25). Mắt thấy trên `v83-1440-pitch-settled.png`: sân là mảng olive lớn, chỉ có vệt sáng/tối rất nhẹ; tông tổng thể đọc là olive/nâu-xanh chứ không phải xanh lá tươi của token `#3a8a3e`. Claim "thấy rõ 2 dải stripe xen kẽ" của bên build **không được xác nhận**. Không chặn vì F2 chỉ yêu cầu sân sâu tông hơn (đã đạt) và contrast nhãn (đã đạt); nguyên nhân khả dĩ là fog + đèn + hull phủ làm wash-out stripe — thuộc vòng sau nếu ba muốn sân xanh rõ hơn.
- **N-2 — Opacity glow giữa animation đo không ổn định dưới SwiftShader.** Cùng mốc danh nghĩa ~+0,45s sau seek: 900 đọc 0,85; 390 và 1440 đọc 0,00. Việc glow fire đã được chứng minh bằng class + tên animation + opacity 0,85 ở lần đọc nhanh (~120ms) ở cả 3 viewport; không nên dùng số opacity giữa animation làm bằng chứng.
- **N-3 — Độ trễ frame 3D đầu tiên dưới SwiftShader.** Nhãn chỉ được định vị khi frame 3D đầu tiên render xong: 0,25s (390) / 0,75s (1440) sau `load` trong probe timing; một mẫu duy nhất ở lần chạy chính (390, load+0,5s) bắt gặp trạng thái chưa định vị. Trên máy thật có GPU, transient này chỉ ~1 frame. Không phải lỗi sản phẩm.
- **N-4 — Nhãn cầu thủ ngoài khung hình TV nằm hẳn ngoài sân** (390 settled: 9 trái + 4 phải; 1440: 9 trái + 4 phải), đúng thiết kế "không dồn nhãn off-frame vào mép" của bên build; khi camera lia tới, nhãn trượt vào nguyên vẹn (kiểm chứng: số lượng off-frame đổi từ 9→11 visible khi seek 30).
- **N-5 — Trade-off đã ghi trong note bên build, QC xác nhận bằng mắt:** nhãn cầu thủ biên xa ngồi thấp hơn đầu cầu thủ ~64px (topSafe), và phía biên xa sân tối/olive hơn phía gần (fog + đèn cũ). Không chặn.

## Giới hạn headless (đọc trước khi dùng kết quả này để quyết định)

1. **Safe-area / notch / khoảng đen máy thật không chứng minh được** — headless Chromium không có notch, không có safe-area inset, không có thanh hệ thống của Find N5. Kết luận "không tràn ngang / topbar full-bleed" chỉ đúng trong viewport headless.
2. **Seek và click là JS-dispatched** (`#v8-seek` nhận `input` event qua `dispatchEvent`; nút bấm qua `el.click()` trong `evaluate`). Lý do: click thật của Playwright trên trang này treo ở bước "waiting for scheduled navigations" dù click đã thực hiện (gặp ở lần chạy đầu, đã đổi sang JS click). Hành vi handler là giống nhau, nhưng đây không phải thao tác chạm/click thật của người dùng.
3. **Số đo nhãn là snapshot theo camera đang chạy.** Camera TV tự lia theo bóng (autoplay bật lúc tải); vị trí nhãn thay đổi theo thời gian. Các số đã báo là tại thời điểm đo ghi rõ (settled ~3s, sau seek 30, mẫu timing mỗi 0,25s). Nhãn âm của v8.2 trôi theo camera (−53,1 → −16,6 trong 3s ở 1440) — nhưng luôn âm trong toàn bộ cửa sổ đo.
4. **Render 3D chạy bằng SwiftShader (CPU), không phải GPU máy thật.** Màu pixel, tốc độ frame đầu, và thời gian animation có thể lệch so với máy thật; so sánh v8.2–v8.3 dùng cùng máy, cùng phương pháp, cùng thời điểm nên delta giữa 2 bản là đáng tin, giá trị tuyệt đối thì tham khảo.
5. **Tín hiệu `elementFromPoint` đã bị loại khỏi kết luận:** `#labels3d` có `pointer-events: none` nên `elementFromPoint` không bao giờ trả về chính nhãn; QC chỉ dùng hình học (rect so với sân/overlay) — là đủ cho F1.
6. **Glow là transient 1,2s** — bằng chứng fire là class + animation-name + opacity lúc bắt đầu; ảnh tĩnh thường chụp sau khi glow đã tắt (đã ghi trong note bên build, QC xác nhận bằng số đo thời gian thực thay vì ảnh).

## File QC

Thư mục `~/workspace/your_files/v8-3-lessons-shots/qc-indep/` (script + số đo + ảnh). Bản báo cáo này: `~/workspace/your_files/v8-3-lessons-shots/QC-INDEPENDENT.md`.

- `qc-v83.mjs` — script đo chính (3 viewport + reduced-motion + đối chiếu v8.2).
- `qc-v83-results.json` — toàn bộ số đo thô (labels từng nhãn, snapshot từng bước motion, contrast, DATA).
- `qc-v83-timing.json` — mẫu timing nhãn mỗi 0,25s (v8.3/v8.2 × 390/1440).
- `pitch-pixels.py` + `qc-v83-pitch-pixels.json` — phân tích pixel patch sân.
- Ảnh: `v83-{390,900,1440}-viewport-settled.png`, `v83-{390,900,1440}-viewport-f6.png`, `v83-{390,900,1440}-goal.png`, `v83-{390,900,1440}-goal-reon.png`, `v83-{390,900,1440}-pitch-settled.png`, `v82-{390,1440}-viewport-settled.png`, `v82-{390,1440}-pitch-settled.png`, `timing-v8{2,3}-{390,1440}-05s.png`.
