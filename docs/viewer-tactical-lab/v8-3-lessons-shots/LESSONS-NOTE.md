# Vòng 1 — Viewer v8.3: áp bài học UI/UX đã có (uxpeak + Memorisedly)

- **Phiên bản:** v8.3 (`tactical-lab-matchviewer-real-v8-3-lessons.html`), build từ v8.2
- **Ngày build:** 2026-11-06, xong ~17:43 giờ VN. Builder: `~/workspace/build_v83.py` (chạy lại cho cùng kết quả).
- **md5:** v8.3 `2a601c3772a770d58f8b58f4965872b4`; v8.2 `b560dd0a37210375072676410f46b3da` (không đổi); v8.1 `6bc9fc948e6be57c8b583e91c8f8cb3f` (không đổi).
- **Tokens:** `tokens-v7.json` 8.2.0 → 8.3.0 (chỉ đổi 3 giá trị pitch stripe). `tokens-v8.json` không đụng (snapshot đóng băng).
- **Nguồn bài học đã đọc thật:** `uxpeak/HOC-UXPEAK.md` (22 nguyên tắc, sửa 05/11/2026), `memorisedly/HOC-MEMORISELY-HERO-METRIC.md` (sửa 06/11/2026 10:13), `HOC-INDEX.md` (12 categories, sửa 06/11/2026 10:43), mẫu `MAU-BAI-HOC-VIDEO.md` (format Issue – Disadvantage – User side – How to Fix – Conditions).
- **Không đổi dữ liệu, không đụng engine, không bịa tọa độ/tên/tỉ số/xG.** Không deploy, không đăng công khai, không push repo.

## 1. Nhãn 3D Tzolis/Rashford bị cắt nửa ở mép trên sân — ĐÃ SỬA

**Nguyên tắc:** uxpeak #6 (Spacing 8-point + proximity — cụm thị giác không được dính/chồng lên chrome khác), #4 (Contrast — nhãn phải đọc được trọn vẹn), #14 (Recognition > recall — nhận ra cầu thủ bằng tên dưới chân, nhãn mất nửa là mất recognition). Category: C4 (chính), C3/C6 (phụ).

| Mục | Nội dung |
|---|---|
| Issue | Nhãn 3D Tzolis/Rashford cắt nửa ở mép trên sân lúc mở đầu (mobile + desktop). Ghi nhận từ trước ở DENOISE-NOTE §6, ba nhắc lại khi verdict v8.2 "Có cải thiện đôi chút". |
| Disadvantage | Nhãn là cách duy nhất để nhận ra cầu thủ trên sân 3D (không có tên thì phải dò danh sách — vi phạm #14). Nhãn cắt nửa trông như lỗi render, làm cả sân mất tin cậy. |
| User side | Ba mở viewer, mắt đập ngay vào 2 nhãn cắt nửa ở đầu sân — ấn tượng đầu tiên là "chưa xong". |
| How to Fix | Tìm nguyên nhân thật bằng đo (xem dưới), rồi kẹp nhãn vào vùng nhìn thấy được, tránh thanh overlay trên đầu sân. |
| Conditions | Không đổi camera mặc định (khung hình TV đã QC PASS), không giấu nhãn, không dồn nhãn off-frame vào mép sân. |

**Nguyên nhân thật — đo trên v8.2 (file `diag-v82.json`, t≈0,5–0,8s, camera tv mặc định):**

1. Nhãn có điểm neo chiếu (projected anchor, cao đầu cầu thủ y=1,95) nằm TRÊN mép canvas (Tzolis 390: `styleTop=-21,6px`; Mazraoui 1440: `-51,4px`; Timber 1440: `-43,3px`) VÀ nằm ngoài sân theo chiều ngang → bị bộ lọc de-collision loại (cửa sổ ±24px) → giữ nguyên `style.top` âm → `#labels3d{overflow:hidden}` cắt. Đây là lỗi chính.
2. Nhãn được kẹp về `top:4px` lại rơi VÀO dải `.stage-top` (tag + select camera, cao **60px ở cả 390 và 1440**) và bị select che trên mobile (Rashford/Timber 390: `elementFromPoint` → `SELECT#camera`; ảnh chụp thấy Rashford nửa khuất sau dropdown). Code cũ chỉ tránh `.stage-bottom`, không bao giờ tránh `.stage-top`.
3. **Không phải camera:** camera TV mặc định đặt đường biên xa đúng gần mép trên khung hình (đúng framing broadcast); đổi camera sẽ thu nhỏ sân và phá khung hình đã QC PASS. Sửa phía nhãn.

**Fix (trong `update3D`, file v8.3):** `topSafe` = mép dưới `.stage-top` + 4px gap, đo live mỗi frame (= **64px** ở cả 3 viewport, ghi trong `window.__labelOverlap.topSafe`). Điểm neo được kẹp dọc vào `[topSafe, H−h−4]` ngay trong vòng lặp base — TRƯỚC bộ lọc de-collision — nên nhãn bị lọc cũng không bao giờ giữ top âm; cùng bound được dùng ở boxes map, loại ứng viên, và `fy` cuối. Chiều ngang giữ nguyên: nhãn off-frame vẫn off-frame (không dồn vào mép gây rối).

**Đo sau sửa (`probe-v83.json`, 390/900/1440):** 0 nhãn có `relTop < 0` (trước: Tzolis −21,6 / Mazraoui −51,4); 0 nhãn dưới `.stage-top` (trước: Rashford/Timber dưới `SELECT#camera`); Tzolis/Rashford/Mazraoui/Timber đều `styleTop=64px`, `relTop=64`. Tzolis ở 390 vẫn ngoài khung trái (`left=-63`) — đó là framing camera (cầu thủ ngoài khung hình TV), không phải nhãn cắt; khi camera lia tới, nhãn trượt vào nguyên vẹn.
**Trade-off ghi thẳng:** nhãn cầu thủ biên xa giờ nằm tối đa 64px dưới điểm neo đầu thay vì đúng trên đầu — 64px trên cùng của sân thuộc về chrome UI, giống như dải legend dưới đáy đã làm từ trước. Nhãn vẫn gần cầu thủ của nó; de-collision có thể đẩy xuống thêm khi chồng nhau.

## 2. Sân 3D chính còn xanh nhạt — ĐÃ SỬA (C3)

**Nguyên tắc:** uxpeak #4 (Contrast 4.5:1, đừng tin mắt mình), #5 (quy tắc màu 60–30–10 — sân là 60% nền, phải đủ sâu để HUD nổi). Category: C3 (chính).

| Mục | Nội dung |
|---|---|
| Issue | Sân 3D render ra xanh rất nhạt — đo pixel patch sân v8.2: `#c69e76` (tông be/tan nhạt, không còn xanh). |
| Disadvantage | Sân nhạt làm nhãn trắng và đường kẻ trắng chìm; toàn cảnh trông "trẻ con" vì nền không đủ sâu để phân lớp (uxpeak #20). |
| User side | Ba nhìn sân thấy nhợt nhạt, không giống sân bóng truyền hình. |
| How to Fix | Làm sâu 2 tông stripe trong registry + mọi chỗ dùng nó (THREE, fallback 2D, skeleton gradient, `:root`). |
| Conditions | Nhãn cầu thủ giữ contrast ≥4.5:1 sau khi đổi; vẫn thấy rõ 2 dải stripe xen kẽ. |

**Giá trị mới:** stripe-a `#3a8a3e` (dải sáng), stripe-b `#2e7d32` (dải tối — trùng màu ground của hemisphere light vốn đã có trong scene). Cũ: `#cfe3c2/#d3e6c8/#c2dfb2`. Tỉ lệ luminance 2 dải: 1,25 (cũ 1,03 — gần như không thấy dải).
**Contrast nhãn (WCAG, đo bằng tính toán):** chữ trắng trên nền pill scrim `rgba(0,0,0,0.65)` phủ trên dải sáng: **14,34:1**; trên dải tối: **15,10:1** (vượt 4,5:1). Chữ trắng trên stripe trần (không scrim): 4,30 / 5,13 (cũ: 1,36 / 1,32).
**Đo pixel sau sửa (cùng patch, cùng t≈0,5):** 390: `#c69e76` → `#3b6223` (xanh đậm thật); 1440: `#c69e76` → `#6b6424` (đậm hơn rõ, hơi olive vì patch này dính hull phủ đỏ/vàng trong suốt — cùng hull ở cả 2 bản nên delta vẫn do stripe).
**Mắt thấy:** sân xanh đậm, thấy rõ dải stripe xen kẽ ở cả 3 viewport. **Trade-off:** phía biên xa (trên cùng) vẫn tối/olive hơn phía gần do fog + đèn có sẵn — chưa đụng tới lighting/fog trong vòng này.

## 3. Motion kể chuyện (C7) — ĐÃ ÁP, chỉ 2 khoảnh khắc

**Nguyên tắc:** uxpeak #18 ("Motion phải có mục đích, rồi mới đẹp"). Category: C7 (chính), C11 (phụ, reduced-motion). Format theo mẫu: mỗi motion ghi trigger, duration, easing.

### 3a. Khoảnh khắc bàn thắng — glow lan + count-up tỉ số

| Motion | Trigger | Duration | Easing |
|---|---|---|---|
| Glow lan `#v83-goal-glow` (radial mint wash trên sân, dưới nhãn) — keyframes scale 0,72→1,18 + opacity 0,85→0 | Vào cửa sổ bàn thắng `\|t − goalRel\| < 3`, 1 lần mỗi lần vượt qua (cùng cửa sổ với celebration v65) | 1,2s (`--motion-duration-glow`) | ease-out (`--motion-ease-out`) |
| Count-up hero `.hero-num` — digit scale-in 0,55→1,14→1 | Cùng trigger bàn thắng | 0,6s (`--motion-duration-slow`) | ease-out |

**Ghi chú trung thực về count-up:** tỉ số là số nguyên từ DATA, không có giá trị trung gian thật — bịa số thập phân chạy qua sẽ vi phạm uxpeak #22/C12 (không bịa progress). Nên count-up ở đây là digit mới "đáp xuống" bằng scale có easing, không phải số thập phân giả. Glow core 75% accent / 35% mid / transparent 70% (bản đầu 55% core đo được class + animation nhưng mắt thường khó thấy trong ảnh tĩnh nên đã tăng — xem bug tự bắt #3).
**Verify:** seek 30 (motion ON, 1440 + 390): `glowCls='v83-goal-glow-on'`, `glowAnim='v83GoalGlow'`, `opacity=0,85`, `heroCountup=true`, pill GOAL, clock 21:41, tỉ số 1–0. Phase fade khi đổi phase: `phaseFadeDesc=true`, `phaseFadeStep=true` (t=5→30: progression → organised_attack).
**Caveat đo bằng ảnh tĩnh (ghi thẳng):** glow là transient 1,2s; screenshot dưới SwiftShader chụp muộn vài giây nên ảnh thường bắt được lúc glow đã tắt (so pixel ảnh goal thường vs ảnh goal không glow chỉ chênh trung bình 5,34/kênh, 8,5% pixel chênh >10 — phần lớn do camera settle khác nhau giữa 2 lần chạy). **Bằng chứng nhìn thấy được:** ảnh `v83-1440-goal-frozen.png` — freeze glow ở trạng thái max (animation none + opacity 0,85): toàn sân sáng lên wash mint rõ ràng, nhãn vẫn đọc được trên wash (z-index nhãn 6 > glow 5). Đó là bằng chứng element glow vẽ đúng; trong thời gian thực 1,2s nó sẽ hiện rồi mờ dần.

### 3b. Chuyển phase — fade + đổi nhãn

| Motion | Trigger | Duration | Easing |
|---|---|---|---|
| Fade `#phase-desc` + `#phaseStepLabel` — opacity 0→1 + translateY 6px→0 | Phase code từ `frameAt(t)` đổi (map 0/1/2 như app/v82) | 0,35s (`--motion-duration-base`) | ease-in-out (luật nhà fade) |

`#phase-title` đã fade từ v65 (`.v65-phase`, 0,35s ease-out) — v8.3 không làm trùng, chỉ mở rộng cùng motion sang 2 nhãn đổi cùng lúc với nó.

### 3c. Reduced-motion + toggle tắt motion

- Toggle **"Motion: Bật/Tắt"** trong `.topactions` (cạnh nút Replay motion của v65), `min-height:44px`, `aria-pressed`, class `v83-no-motion` trên body.
- Tôn trọng `prefers-reduced-motion`: khởi tạo đã tắt sẵn khi hệ thống yêu cầu; media query tắt motion v83.
- Tắt thì tắt cả 2 motion liên tục có sẵn (v65 goal glow, v82 status pulse).
- **Verify:** reduced-motion (probe Pass A): seek 30 → không glow, không count-up. Toggle: Bật→Tắt (`bodyNoMotion=true`, text "Motion: Tắt") → seek 30 lúc tắt: không class nào xuất hiện → Bật lại → seek 30: fire lại bình thường.

## 4. Hero metric (Memorisedly §5b) + C2/C4/C10 — ĐO RỒI, KHÔNG ĐỔI LAYOUT

**Kết luận đo:** hero đã đúng hướng từ v8.2, không sửa.

| Mục | Nội dung |
|---|---|
| Issue (theo §5b, viết cho v8.1) | Tỉ số + phút + người ghi bàn phải là hero duy nhất, to nhất đậm nhất; xG/số sút/phase về secondary cùng 1 mức; phase/cờ chi tiết về tertiary. |
| Đo trên v8.2/v8.3 | `.hero-num` **40px/800** vs `.hero-team` 20px/800, `.hero-clock` 16px/400, `.hero-scorer` 14px/400; số secondary (metric-pair `b`) 20px/700 đồng đều; `.ft-score` cũng 40px/800. Hero đã to gấp đôi tầng tiếp theo. |
| How to Fix | Không làm gì thêm — bảng §5b viết cho v8.1; card hero v8 (P1: "score/minute/scorer largest") đã áp. Sửa thêm sẽ phá bố cục đã QC PASS. |
| Conditions | Kiểm chứng bằng squint test (dưới). |

**Squint test (mắt thường trên ảnh 390/900/1440):** nheo mắt — thứ còn đọc được đầu tiên là tỉ số hero `MU 0–0 ARS` (lúc tải) / `MU 1–0 ARS` (lúc bàn thắng) rồi mới tới sân; không có dàn số nào nặng ngang hero. **PASS.**
**C2 Chữ:** không thêm cỡ chữ mới (hero 40px là có từ v8, ngoài thang 12/14/16/20 — ghi nhận là nợ cũ của v8, không phải của vòng này).
**C4 Khoảng cách:** không thêm giá trị spacing mới (toggle dùng spacing token sẵn có).
**C10 Mobile:** đo tap target: Play 44px, Motion toggle 44px, camera select 44px, seek 44px — đều ≥44px. Không cần sửa.

## 5. Bài học cố tình CHƯA áp (và vì sao)

| Bài học | Vì sao chưa áp |
|---|---|
| uxpeak #7 (đơn giản: bỏ element thừa), #1 (màn hình là một câu hỏi), #12 (neo số trong ngữ cảnh), #13 (một giá trị so sánh được) | Cần quyết định sản phẩm (bỏ cái gì, neo theo mốc nào) — thuộc vòng thiết kế riêng, không phải vòng sửa 3 mục đã chốt. Ghi vào STATE.md cho vòng sau. |
| uxpeak #19 (empty/loading/error states), #9 (endowed progress), #8/#10/#11 (smart defaults / giá trị trước / IKEA) | Ngoài phạm vi vòng 1; không có trạng thái trống/lỗi nào phát sinh trong 3 mục đã làm. |
| uxpeak #20 (bóng đổ mềm nhuộm nền) | Luật design của ba (fade/shade/shadow/glow) đã có từ v6–v8; vòng này không thêm shadow mới. |
| uxpeak #17 (bottom nav 3–5 tab) | Viewer không có bottom nav; control bar hiện tại đủ 44px, không nhồi thêm. |
| Chuyển động cầu thủ / camera push khi bàn thắng | Việc engine bên kia (ba đã nói rõ) — viewer chỉ làm motion UI. |

## 6. Bug tự bắt (3 bug — 2 trong code, 1 trong probe)

1. **Vị trí chèn script v83 sai (nghiêm trọng, đã sửa, rebuild):** builder lần đầu tìm `id="v82-state"` trần — khớp `<style id="v82-state">` trước, nên script v83 chèn ngay sau Chart.js, TRƯỚC main script. Hệ quả: `typeof window.sync` là false lúc script chạy → wrapper sync bị bỏ qua trong im lặng (toggle + glow element vẫn có, nhưng không motion nào fire; probe run-1: glowCls `''`, heroCountup `false`, phaseFade `false`, 0 pageerror nên không lộ). Sửa: anchor thành `<script id="v82-state">` + assert điểm chèn nằm sau định nghĩa `function sync()` trong builder. Rebuild → md5 `89565d23…` → probe run-2: motion fire đầy đủ.
2. **Class motion cũ còn sót khi tắt toggle (nhẹ, đã sửa):** `fireGoal` chỉ thêm class, không gỡ — tắt motion sau khi đã fire rồi seek lại 30 thì class cũ vẫn nằm đó, probe đọc nhầm thành "fire mới". Sửa: handler toggle khi tắt sẽ gỡ `v83-goal-glow-on` / `v83-countup` / `v83-phase-fade`. Rebuild → md5 cuối `2a601c37…` → focused re-probe: toggle off → class `''`, heroCountup `false`; seek lúc tắt → vẫn `''`; bật lại → fire lại bình thường.
3. **Glow 55% core khó thấy trong ảnh tĩnh (đã tăng):** bản đầu core 55% accent đo được class + animation nhưng mắt thường khó phân biệt trong ảnh tĩnh. Tăng core 75% / mid 35% / transparent 70%; chứng minh bằng ảnh freeze (`v83-1440-goal-frozen.png`).
4. **Probe bug (không phải bug sản phẩm):** hàm `contrast()` trong probe Node chỉ parse chuỗi `rgb()`, trả `null` cho input hex → `labelContrast` null ở run-1. Đã tính lại bằng Python (WCAG) và vá vào `probe-v83.json` kèm ghi chú phương pháp.

## 7. Verify — số đo chính (probe-v83.json + probe-v83-focus.json)

| Mục | 390 | 900 | 1440 |
|---|---|---|---|
| pageerror | 0 | 0 | 0 |
| MAIN / FULL rows | 3 / 50 | 3 / 50 | 3 / 50 |
| seek 30 → clock / tỉ số | 21:41 / 1–0 (1:0) | như 390 | như 390 |
| Squad | 22 PLAYERS SHOWN | 22 | 22 |
| GOL contrast | 4,83:1 | 4,83:1 | 4,83:1 |
| FT lúc tải / sau seek | MU 1–0 ARS / MU 1–0 ARS | như 390 | như 390 |
| Topbar full-bleed / tràn ngang | 390 / không | 900 / không | 1440 / không |
| Nhãn cắt trên sân / dưới topBar | 0 / 0 | 0 / 0 | 0 / 0 |
| topSafe đo live | 64px | 64px | 64px |
| Pitch token (computed) | #3a8a3e / #2e7d32 | như 390 | như 390 |
| Contrast nhãn (scrim) | 14,34:1 / 15,10:1 | như 390 | như 390 |
| Hero squint test | PASS | PASS | PASS |
| Tap target Play / toggle / camera / seek | 44px | 44px | 44px |
| Goal motion (motion ON) | glow on + count-up | — | glow on + count-up |
| Reduced-motion seek 30 | không glow/count-up | không glow/count-up | không glow/count-up |

**Mắt thấy (tự mở ảnh):**
- `v83-{390,900,1440}-viewport.png`: hero tỉ số to nhất đọc trước; sân xanh đậm có dải stripe; nhãn Rice/Mainoo/Fernandes/Rashford/Timber/Šeško… nguyên vẹn, không nhãn nào cắt nửa; toggle "Motion: Tắt" hiện ở topbar (bản chạy reduced-motion); phase bar đoạn đang xem viền accent + dot.
- `v83-{390,1440}-stage-top.png`: mép trên sân sạch — nhãn Tzolis/Rashford nằm gọn dưới thanh tag/select, không còn nửa khuất sau dropdown như v8.2.
- `v83-1440-goal-on2.png` (t=30, 21:41, 1–0): hero 1–0, phase "Tấn công có tổ chức" active, step label 50% · 250 frame. Glow 1,2s đã tắt trước khi screenshot chụp xong (xem caveat §3a); bằng chứng glow vẽ đúng xem `v83-1440-goal-frozen.png`.
- `v83-1440-goal-frozen.png`: toàn sân sáng wash mint rõ rệt, nhãn vẫn đọc được trên wash.
- Điểm chưa đẹp ghi thẳng: phía biên xa sân vẫn tối/olive hơn phía gần (fog + đèn cũ); nhãn cầu thủ biên xa ngồi thấp hơn đầu ~64px (trade-off đã nêu §1); ảnh goal thường không bắt được glow do screenshot chậm hơn animation (caveat §3a).

## 8. File

- `~/workspace/your_files/tactical-lab-matchviewer-real-v8-3-lessons.html` (md5 `2a601c3772a770d58f8b58f4965872b4`)
- `~/workspace/build_v83.py` (builder, chạy lại cho cùng kết quả)
- `~/workspace/your_files/v8-3-lessons-shots/probe-v83.json` (gates + labels + motion, run-2)
- `~/workspace/your_files/v8-3-lessons-shots/probe-v83-focus.json` (focused re-probe sau fix toggle + tăng glow)
- `~/workspace/your_files/v8-3-lessons-shots/v83-{390,900,1440}-viewport.png`, `v83-{390,900,1440}-stage-top.png`, `v83-{390,1440}-goal.png`, `v83-1440-goal-on2.png`, `v83-1440-goal-frozen.png`, `v83-1440-goal-off.png` (ảnh off này chụp nhầm vùng do clip dùng tọa độ viewport trong khi trang đã cuộn — không dùng làm bằng chứng, xem §3a)
- `~/workspace/your_files/v8-3-lessons-shots/diag-v82.json` + `diag-v82-*-stage-top.png` (chẩn đoán nguyên nhân trên v8.2)
- `~/workspace/your_files/v8-loop/STATE.md` (trạng thái vòng lặp)
