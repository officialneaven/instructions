# NOTE — v8.6 press-roll (vòng 4, vòng lặp viewer 24h)

File: `tactical-lab-matchviewer-real-v8-6-press-roll.html`
md5: `4a0629e3ed3677da390f2f29fe368a15` (12M)
Trạng thái: ☐ Not done — verify xong 390 + 900 + 1440 + reduced. **QC độc lập FAIL (1 chặn F-R1) →
ĐÃ SỬA (md5 mới `70c36f8018eb1c7b073632ebc126e902`) → verify fix xong (roll đúng 900 + 1440,
3 vòng mỗi viewport) → đang chờ RE-QC độc lập.** Chưa QC PASS, chưa đóng băng v8.6.
Ngày: 2026-11-07. Verify cuối do người hoàn thiện chạy bằng script riêng
(`finish-v86-verify.mjs` + các script focused), không dùng số builder. Các bản cũ md5 không đổi
(kiểm lại sau mọi thao tác).

## 0. Bài học đã áp (đối chiếu code thật, không tin claim builder)

### F4-NB1 — nhãn "Tốc độ tối đa" cắt nửa ở 1440 (finding không chặn từ QC v8.4)
- Nguồn: QC độc lập v8.4, finding F4-NB1 (card metric 86px, span 68×49, scrollHeight 81 >
  clientHeight 49, `-webkit-line-clamp: 3` trên 6 dòng thật).
- Cách sửa trong code (đã đọc thật): nhãn rút ngắn — short = "Tốc độ tối đa · TB 1.34 · σ 1.45"
  (dòng 63359), full = "Tốc độ tối đa · TB 1.34 m/s · σ 1.45" (dòng 63355). Short dùng khi hẹp,
  full dùng khi đủ chỗ. Probe của builder trên v8.5 cho thấy short ứng viên ở 1440 vừa đúng
  3,02 dòng / clientH 49 = scrollH 49, không cắt.
- Đo lại (script riêng): 390 — short hiện, 1,98 dòng, clientH 32 = scrollH 32, không cắt,
  không truncated, full ẩn. 900 — full hiện "Tốc độ tối đa · TB 1.34 m/s · σ 1.45",
  0,99 dòng, clientH 16 = scrollH 16, không cắt, không truncated, short ẩn.
  1440 — **FIX XÁC NHẬN**: short hiện, 3,02 dòng, clientH 49 = scrollH 49, clipped false,
  truncated false, full ẩn, card 86×97. Mắt thấy ở ảnh 1440-load/seek30 của con: nhãn đủ 3 dòng,
  dòng "· σ 1.45" hiện rõ, không cắt.

### Press 0.97 + overshoot — Lucian Buttons (R-UIUX-70)
- Nguồn: `~/workspace/ui-ux-statshub/lucian/` — Buttons: press 0.97, overshoot 150–250ms.
- Code thật: `--motion-duration-fast: 0.18s`; `button:active{transform:scale(0.97)}` (dòng 52);
  `.kpi-card:active` / `.mapcard:active` scale 0.97; `.chip:active,.veo-cat:active` scale 0.97;
  keyframe `v86Overshoot` .97 → 1.03 → 1 (180ms); delegate click ở document thêm class
  `.v86-press`, gỡ ở animationend hoặc fallback 250ms.
- Đo lại: 390 — chip heldScale 0.97, +30ms hasPress + v86Overshoot + 0.97; KPI xG heldScale 0.971,
  +30ms 0.97 + overshoot, +120ms 1.028 (giữa overshoot); mapcard (sau scrollIntoView) heldScale 0.97,
  +30ms hasPress + overshoot. 900 — chip heldScale 0.97, rel30 0.97 + overshoot; KPI rel30 0.97 +
  overshoot, rel120 1.006 (giữa overshoot); mapcard heldScale 0.97, rel30 0.97 + overshoot.
  1440 — chip heldScale 0.97, rel30 0.97 + overshoot; KPI rel30 0.97 + overshoot, rel120 0.97;
  mapcard heldScale 0.97, rel30 0.97 + overshoot, rel120 0.97.
  (heldScale KPI 900 = 0.989 là mid-transition lúc mousedown, không phải lỗi — rel30 đã 0.97.)

### R-UIUX-73 — Charles Liu, reel "Day 3 of Removing AI Slop" (05/11/2026)
- Nguồn: `~/workspace/ui-ux-statshub/charles-liu/HOC-CHARLES-LIU-UNSLP-LIKE-BUTTON.md`,
  rule R-UIUX-73 trong skill draft `KY-NANG-UI-UX-20-VIDEO.md` (DRAFT).
- Issue: trạng thái chỉ đổi màu thì người dùng không đọc được; spinner làm cảm giác chậm;
  số nhảy đột ngột làm mất dấu.
- Áp: bước 1 — trạng thái đọc được bằng màu + HÌNH DẠNG (`.overlaylist button.active`
  font-weight 700; `.mapcard.selected.cardhead::before` content '✓' màu accent — chỉ 2 chỗ FAIL
  trong probe step1, chip/phase-seg/tab đã PASS). Bước 2 — optimistic, không spinner
  (grep "spinner" trong file = 0 ngoài comment, không đổi code). Bước 4 — roll count qua
  `window.__rollCount86` (text đặt NGAY, chỉ cuộn khi |d|=1, |d|>1 hiện số mới luôn; áp cho
  counter map `#map-counter` + tiến độ `#v84-progress` "Đã xem x/3"; count-up hero v8.3 giữ nguyên).
  Bước 3 — overshoot qua Lucian (v86Overshoot).
- KHÔNG áp: bước 5 double-tap + bước 6 particle — không có feed/like target, double-tap xung đột
  seek/zoom, particle nhiễu màn hình chính (ghi trong comment CSS dòng 789).
- Đo lại bước 1 (mini-probe 390, script riêng): overlay 4 nút — active fw 700, inactive fw 400;
  bấm nút shape → shape thành inactive fw 400, các nút khác không đổi. Mapcard: card 1 selected
  có `::before` content "✓" màu rgb(0,230,138); bấm card 3 → card 3 selected + "✓", card 1 mất
  chọn, counter "3 / 7" đúng. Mắt thấy (ảnh 390 analysis của con + 1440 analysis của con):
  card selected viền xanh + "✓" trước tiêu đề, chip "All maps 7" active nền trắng.
- Đo lại bước 4: 390 — JS-click 1→7 settled đúng 1/7→7/7; bấm chuột thật card 4 → "4 / 7",
  selected 3, scrollLeft 804, max 1544; progress 0→1 roll-up ở +60ms (v86RollUp), 1→3 KHÔNG roll
  (|d|=2, đúng Conditions) → settled "3/3". 900/1440 — xem §2 (F-R1: drift, KHÔNG phải do roll
  helper mà do cơ chế sync/lock phía dưới).
- Reduced-motion: `prefers-reduced-motion` + toggle Motion (`body.v83-no-motion`) tắt
  scale/overshoot/roll, chỉ giữ đổi trạng thái. Đo ở 1440 (script riêng): toggle tự "Tắt",
  body có v83-no-motion; seek 30 → hero 1–0 đúng, glowClass false, glowAnim none, heroAnim none,
  heroCountup false; bấm mapcard 3 → counter "3 / 7" đúng, rollUp/rollDown false, anim none.

## 1. Verify hồi quy (script riêng, md5 4a0629e3…)

| Mục | 390 | 900 | 1440 |
|---|---|---|---|
| pageerror / console-error | 0 | 0 | 0 |
| Hero lúc tải | 0–0 / 21:11 | 0–0 / 21:11 | 0–0 / 21:11 |
| FT lúc tải + sau seek | MU 1 – 0 ARS | MU 1 – 0 ARS | MU 1 – 0 ARS |
| Topbar full-bleed | x=0 w=390 | x=0 w=900 | x=0 w=1440 |
| Không tràn ngang | docW=innerW=390 | docW=innerW=900 | docW=innerW=1440 |
| MAIN / FULL / về MAIN | 3 / 50 / 3 | 3 / 50 / 3 | 3 / 50 / 3 |
| Seek 30 | 1–0 / 21:41 | 1–0 / 21:41 | 1–0 / 21:41 |
| Squad (sau mở tab) | 22 | 22 | 22 |
| GOL contrast | 4,83:1 | 4,83:1 | 4,83:1 |
| F4 label tốc độ tối đa | short đủ, 1,98 dòng, 32=32 | full đủ, 0,99 dòng, 16=16 | **short đủ, 3,02 dòng, 49=49** |
| Motion C7 glow | glow true (mini-probe), heroCountup true | glow true, glowEarly true, heroCountup true | glow true, glowEarly true, heroCountup true |
| Stripe (ảnh thật) | min 2,45, mọi hàng ≥1,5 | min 2,51, mọi hàng ≥1,5 (clip của builder) | min 3,26, mọi hàng ≥1,5 (vùng stage trong ảnh load của con) |
| KPI mở rộng (F-B1) | 1 cột 358px, xG 148→231h, không bóp | 4 cột 205px, xG span-2 426×251 → thu 205×164 | 4 cột 300px, xG span-2 490×251, các card 237×251, không vỡ |
| Reduced-motion | (đo ở 1440) | (đo ở 1440) | toggle tự Tắt, glow không fire, roll không chạy, số vẫn đổi đúng |
| Roll count | đúng 1→7 | **DRIFT (F-R1)** | **DRIFT (F-R1)** |

## 2. FINDING CHẶN F-R1 — counter + selected Maps drift +1 khi bấm card ở desktop

- Triệu chứng (người dùng thấy): bấm card Maps 1 → counter hiện "2 / 7" và card 2 được highlight
  (thay vì card 1). Bấm card 2 → "3 / 7" + card 3. Counter và selected cùng sai so với card đã bấm.
- Tái hiện (script riêng, đo settled +1500ms sau click):
  - 900, full run: bấm chuột thật card 4 → "4/7" đúng; JS-click 1: +60ms "1/7" đúng, settled "2/7"
    sel 1 scrollLeft 0; JS-click 2: +60ms "3/7" sel 2, settled "3/7"; click 3–7 đúng; downTo2/1 đúng.
  - 1440, full run: như 900 nhưng drift cả click 1, 2, 3 (settled "2/7", "3/7", "4/7"); click 4–7 đúng
    (maxScroll kẹp nên snap không nhúc nhích); downTo2/1 đúng.
  - 900, re-probe 3 vòng (`finish-v86-roll-reprobe.mjs`): vòng 1 drift cả 2 click (1→"2/7",
    2→"3/7"); vòng 2–3 đúng. → Tái hiện được nhưng phụ thuộc thời điểm (timing-dependent).
  - 900, re-probe LẠI trên máy idle (`finish-v86-roll-reprobe.json` ghi đè, chỉ kịp vòng 1 trước
    timeout 110s): vòng 1 drift cả 2 click (1→"2/7" sel 1; 2→"3/7" sel 2, at0 đã "3/7").
  - 390: KHÔNG drift bao giờ (JS-click 1→7 settled đúng hết; re-probe mini cũng đúng).
- Đối chiếu v8.5 (cùng script re-probe, máy idle, 3 vòng, `finish-v85-roll-reprobe.json`):
  **v8.5 KHÔNG drift** — click 1 settled "1/7" sel 0 scrollLeft 0 lock (0,0); click 2 settled "2/7"
  sel 1 scrollLeft 268 lock (1,268); cả 3 vòng đúng. → Đây là hồi quy của v8.6 (hoặc lỗi tiềm ẩn
  mà v8.6 làm lộ ra — QC cần xác nhận lại trong điều kiện giống nhau; re-QC v8.5 trước đây chỉ bấm
  xuôi 1→7 từ scrollLeft 0 nên không bắt được).
- Cơ chế (đã đọc code + đối chiếu số đo):
  - Code `activate()` và `__syncMapCounter85()` GIỐNG HỆT nhau ở v8.5 và v8.6 (dòng 62650, 63429).
    Khác biệt nằm ở đường tính text (roll helper, dòng 63406) và CSS/layout v8.6.
  - `activate()` tính target `_t85 = scrollLeft + (card.left - container.left)`, `scrollTo({behavior:
    'instant'})`, rồi ghi khóa `__mapClickIdx85=state.map`, `__mapClickLeft85=scrollLeft`,
    rồi gọi `__syncMapCounter85()`. Khóa chỉ giữ khi `|scrollLeft - lockLeft| < 2`.
  - Ở v8.6, target lệch 4px khỏi snap point: click card 1 → at0 scrollLeft 4 (snap point 0),
    lock ghi 0 (scrollTo chưa apply kịp lúc ghi khóa); click card 2 → at0 scrollLeft 272
    (snap point 268), lock ghi 268. Ở v8.5, target khớp đúng snap point (0 / 268).
  - Scroll-snap (`scroll-snap-type:x mandatory`) kéo scrollLeft về snap point (4→0, 272→268).
    Trong lúc snap, IO/sync chạy ở scrollLeft trung gian (vd. 2): `|2-0|=2` KHÔNG < 2 → khóa vỡ
    → geometry chọn card kề (hiện đủ 1.0) thay vì card đã bấm (0.99 do lệch 2px) → counter +
    selected nhảy +1. Scroll dừng ở snap point nhưng IO không fire nữa → sai số ở lại.
  - Nghi ngờ nguyên nhân 4px (CHƯA chứng minh chắc chắn, để QC/fix xác minh): `getBoundingClientRect()`
    của card bị transform làm lệch — press scale 0.97 (±4px trên card 265px) hoặc v65Rise scale 0.985
    đóng băng dưới headless; hoặc `::before` '✓' trên card selected. CSS `#maps`/`.mapcard` thì
    GIỐNG HỆT v8.5 (đã diff). Hướng sửa gợi ý (không bắt buộc): tính target từ layout không transform
    (`offsetLeft` thay vì rect), hoặc làm tròn target về snap point gần nhất, hoặc nới dung sai khóa
    (vd. <6px), hoặc geometry tie-break ưu tiên card đã bấm khi tỉ lệ chênh < epsilon.
  - Roll helper KHÔNG phải thủ phạm: drift đổi cả selected (roll chỉ đổi text), và drift xảy ra ngay
    trong `sync()` đồng bộ của `activate()` (click card 2 ở 1440: at0 đã "3/7").
- Mức độ: CHẶN — tính năng chính của vòng này (roll count) hiển thị SAI số + SAI card đã chọn
  trên desktop (900/1440, sân khấu chính), tái hiện được nhiều lần. 390 không bị.
- Lưu ý cho QC: chạy lại đúng chuỗi (bấm chuột thật card 4 rồi JS-click card 1/2/3, đọc settled)
  trên CẢ v8.6 và v8.5 trong cùng điều kiện; kiểm tra lock/scrollLeft ở at0/+100ms/settled.

## 3. Ảnh — mắt mình thấy

- 390 (ảnh của con, `finish86-390-*.png`): load — hero 0–0/21:11, scorer 2 dòng, phase
  "Chuyển trạng thái tấn công 301 frame · 50%", nhãn Mainoo/Calafiori/Rashford/Zubimendi/
  Fernandes/Amad/Šeško/Timber đọc được, tabbar cuộn, tab Analysis cắt mép phải (đúng hành vi
  cuộn + fade). seek30 — hero 1–0/21:41, phase "Tấn công có tổ chức 250 frame · 42%",
  nhãn Tzolis/Mainoo/Havertz/Fernandes/Rashford/Eze/Šeško/Rice/Amad/Saka đọc được,
  Saka/Havertz không chồng nhau ở ảnh này. analysis — counter "7 / 7", card 07 selected
  + "✓", chip "All maps 7" active nền trắng, "Full-time summary MU 1 – 0 ARS".
  kpi-expanded — card xG mở full-width: 2 sút + tổng 0.21 + "— Thu lại", card SÚT/CHUYỀN
  THÀNH CÔNG nguyên vẹn, không bóp/méo. stage — stripe dọc đọc rõ, tỉ lệ luminance ≥1,5.
- 900 (ảnh của builder, `v86-900-*.png` — con đã tự mở xem): viewport load — 3 phase card
  một hàng, sân xanh tươi, stripe đọc rõ, nhãn Tzolis/Rice/Mainoo/Rashford/Calafiori/
  Zubimendi/Fernandes/Amad/Šeško/Timber/Saliba/Gabriel đọc được, không nhãn nào cắt.
  stage-clip — stripe rất rõ, nhãn đọc được. analysis — counter "7 / 7", card 07 selected
  + "✓", summary MU 1–0. kpi-expanded — xG mở span-2, không vỡ layout.
  Nit (có từ trước, không phải v8.6): dòng phase trong summary ngắt "Tổ/chức" qua 2 dòng.
- 900 page B của con LỖI: `shotsError: TimeoutError: page.waitForFunction 180000ms` —
  page B không ready trong 180s, trùng lúc chat Engine chạy verify-phase-shots (cạnh tranh
  CPU/RAM). Ảnh 900 của con thiếu; dùng ảnh builder để xem mắt, ghi rõ nguồn.
- 1440 (ảnh của con, `finish86-1440-*.png`): load — topbar full-bleed, hero 0–0/21:11,
  3 phase card, sân + detail pane phải (PHASE OF PLAY 01/03, metric 47.4m/46.7m/5.21m/s/0 bàn),
  nhãn Rice/Mainoo/Rashford/Zubimendi/Calafiori/Fernandes/Amad/Šeško/Timber đọc được.
  **Nhãn F4 trong detail pane: "Tốc độ tối đa · TB 1.34 · σ 1.45" đủ 3 dòng, "· σ 1.45" hiện rõ.**
  seek30 — hero 1–0/21:41, phase card 2 active viền xanh, nhãn Tzolis/Rashford/Mainoo/Havertz/
  Eze/Šeško/Rice/Fernandes/Amad/Saka đọc được, không cắt mép trên; thẻ RESET hiện (artifact
  disclosure). analysis — counter "1 / 7", card 01 "Occupancy heatmap" selected + "✓",
  5 map card một hàng, summary "MU 1 – 0 ARS". kpi2 — xG mở span-2 (2 sút + tổng 0.21 +
  "— Thu lại"), 3 card còn lại nguyên vẹn, không vỡ. (Ảnh 1440-analysis này là ảnh con chụp —
  builder thiếu từ đầu do SHOT FAIL timeout 30s trong log verify-run-4a06.log.)

## 4. Bài học cố tình chưa áp (vòng này)

- R-UIUX-73 bước 5 (double-tap) + bước 6 (particle): không có feed/like target;
  double-tap xung đột seek/zoom; particle nhiễu màn hình chính.
- Mẻ 15 video sáng 07/11 (R-UIUX-74→85): đã quét, XẾP HÀNG cho v8.7, chưa đối chiếu code,
  chưa áp (theo STATE.md).
- Blazo dashboard mockup (ba gửi 11:57, ba gật 12:03 áp vào v8.7): KPI + sparkline + delta,
  timeline Gantt (phase span cha, event span con), summary label/value, breakdown bar,
  stacked bar, 1 accent + màu theo loại; KHÔNG áp sidebar/search/số liệu Blazo.
  Note: `~/workspace/your_files/v8-loop/REF-BLAZO-DASHBOARD.md`. Xếp hàng v8.7.

## 5. Còn mở (không phải lỗi v8.6, ghi để không quên)

- (a) Nhả khóa counter khi cuộn tay (headless rAF đóng băng 1 tick/10s, guard đúng nhưng
  delivery chưa chứng minh được) — cần ba trên Find N5 thật.
- (b) Notch/safe-area/khoảng đen — headless báo safe-area = 0, chỉ ba trên máy thật mới xác nhận.
- (c) Nit "100NĂNG LƯỢNG V3 · FULL" thiếu khoảng trắng (từ v8.4).
- (d) Nhãn "Saka" chồng chip "Havertz" ở khu giữa sân đông người — ở ảnh 390 seek30 của con
  không thấy chồng; vẫn mở, cần ba xem trên máy thật.
- (e) F-R1 (§2) — finding chặn, chờ QC xác nhận rồi sửa + re-QC.

## 7. FIX F-R1 (sau QC FAIL 2026-11-07) — ĐÃ SỬA, ĐÃ VERIFY, CHỜ RE-QC

- **QC verdict:** ❌ FAIL — 1 chặn F-R1 (báo cáo `qc-independent/QC-INDEPENDENT.md`). QC tái hiện độc lập
  100% (2/2 vòng × 900/1440 drift; v8.5 đúng 18/18 mốc) và chốt thêm 2 chi tiết cơ chế mà verify của
  con chưa tách rõ: (a) press scale làm lệch target tính từ rect (bấm chuột thật card 4: target 806
  thay vì snap point 804); (b) IO early-return chỉ gán `cur85` mà KHÔNG gọi `setMap85()` nên drift
  không tự lành (trong khi đường sync đã gọi `setMap85`). QC cũng đo ratios hình học
  (`[1, 1, 1, 0.131…]` → chọn idx1 thay vì idx0) và trường hợp card cuối idx6 settled 4/7 thay vì 7/7.
  Các mục khác của QC đều PASS (F4, press, R-73, hồi quy, reduced). Findings không chặn F-NB2–NB5
  (nhãn ngoài stage, overshoot chip 390, roll vắng lần đổi đầu, Havertz/Eze chồng) — có từ trước hoặc
  nhỏ, KHÔNG sửa trong vòng này (F-NB2 cần ba quyết follow-cam).
- **Backup file đã QC:** `v8-6-press-roll-shots/backup-v86-qc-4a0629e3.html` (md5 `4a0629e3…`, khớp đúng
  file QC đã đo — giữ nguyên để tái hiện QC). File v8.6 sửa TẠI CHỖ theo tiền lệ vòng fix v8.5 (cùng
  filename, md5 đổi, ghi rõ trong NOTE + STATE — KHÔNG đụng các bản cũ đã đóng băng v8.2–v8.5).
- **3 thay đổi (đúng 3 chỗ, đã diff backup vs file sửa — không còn khác biệt nào khác, delta +244 byte):**
  1. `activate()`: target tính từ `offsetLeft` thay vì `getBoundingClientRect()` —
     `(b.offsetParent===_m85)?b.offsetLeft:(b.offsetLeft-_m85.offsetLeft)`. offsetLeft là layout,
     không bị transform press 0.97/overshoot/v65Rise làm lệch. Đã chẩn đoán trước bằng
     `finish-v86-offset-diag.mjs`: offsetTarget = 0/268/536/804/1072/1340/1608, scrollTo tới từng
     target đều land đúng (0→0, 268→268, 536→536, 804→804; 4–6 clamp maxScroll 1034); cả card và
     #maps cùng offsetParent `SECTION.maps-section panel` (maps.offsetLeft 16).
  2. IO callback: nhánh khóa-giữ giờ gọi `setMap85(window.__mapClickIdx85)` thay vì return trơ —
     đồng bộ DOM khi khóa giữ (như đường sync đã làm), drift (nếu còn thoáng qua) tự lành khi scroll
     về đúng target.
  3. Dung sai khóa `<2` → `<6` ở CẢ sync và IO — đủ qua dịch snap ~4px do overshoot (260×0,03/2 ≈ 3,9px),
     vẫn nhỏ hơn nhiều so với pitch card 268px nên không nhầm card kề.
  - KHÔNG bỏ press transform khỏi `.mapcard` (giữ feature Lucian đã QC PASS) — target offsetLeft +
    self-heal đã đủ; press chỉ còn gây dịch snap thoáng qua, counter không chạy theo nữa.
- **Verify fix (script re-probe cũ, chạy lại trên file sửa, md5 `70c36f80…`):**
  - 900, 3 vòng (`finish-v86-roll-reprobe.json` ghi đè): card 1 settled "1/7" sel 0 cả 3 vòng
    (trước fix: "2/7"); card 2 settled "2/7" sel 1 cả 3 vòng (trước: "3/7"); chuột thật card 4 →
    "4/7" sel 3 (vòng 2–3; vòng 1 trượt do bẫy probe cũ — card ngoài viewport, không phải lỗi sản phẩm).
    scrollLeft vẫn dịch thoáng qua (4/272/264/267/270) do overshoot — nhưng counter/selected giữ đúng
    ở mọi mốc đo (at0/+100ms/settled).
  - 1440, 3 vòng (`finish-v86-roll-reprobe-1440.json`): card 1 settled "1/7", card 2 settled "2/7",
    chuột thật card 4 settled "4/7" sel 3 — đúng hết cả 3 vòng (trước fix: drift 1,2,3).
  - File sửa vẫn chạy bình thường (re-probe load + click + counter đều hoạt động — không lỗi cú pháp
    do sửa; F4/press/R-73 không đụng code nên không đổi, re-QC sẽ đo lại đầy đủ).
- **md5 mới: `70c36f8018eb1c7b073632ebc126e902`** (trước fix `4a0629e3ed3677da390f2f29fe368a15` — bản này
  giữ trong backup). Re-QC độc lập sẽ đo trên md5 mới.

## 6. Ghi chú quá trình (để QC và vòng sau khỏi vấp lại)

- `pkill -f` CẤM (AGENTS.md): con đã lỡ dùng 1 lần để dọn chrome orphan — nó giết luôn
  shell của chính con (SIGTERM). Dọn process chỉ bằng PID cụ thể (`kill <pid>`), không bao giờ
  `pkill -f`.
- Chạy tách từng viewport, 1 Chromium/lần, RAM ~8GB; run đầy đủ 1 viewport ~14–22 phút
  (load file 12MB + tab switch chậm dưới SwiftShader). Script ghi JSON dần sau mỗi section
  nên run treo giữa chừng vẫn giữ được dữ kiện đã đo. Chat Engine chạy verify song song
  (verify-phase-shots/camlock) làm máy chậm hẳn — page B 900 timeout 180s vì cạnh tranh.
- Lỗi probe của con (đã sửa, ghi để QC khỏi lặp lại):
  - Đo glow trên `body` thay vì `#v83-goal-glow` (class gắn trên element `#v83-goal-glow`, dòng 63003).
  - Đếm squad phải sau khi mở tab Squads (Tabulator render lười).
  - Press probe phải scrollIntoView trước (chip y=1806 dưới fold, mapcard x=429 ngoài viewport 390).
  - `page.evaluate` với chuỗi arrow-function trả undefined — dùng helper `ev()` bọc IIFE.
  - **Selector KPI sai ở 2 script remainder/kpi-stage: dùng `data-kind` + class `expanded` — ĐÚNG là
    `data-kpi` + class `v85-expanded` (dòng 890–893, 709). Script `finish-v86-verify.mjs` dùng đúng
    nên số 390/900 đúng; số kpiExpand 1440 ở remainder là ĐO NHẦM, đã đo lại đúng ở
    `finish-v86-1440-final.mjs` (xG 490×251, expanded true, aria true).**
  - Re-probe roll: bấm chuột thật card 4 khi card nằm ngoài viewport 900 (x≈938) thì click trượt
    (không đổi gì) — phải scrollIntoView trước hoặc bấm JS. Vòng 1 của cả 2 bản đều bị lỗi này
    (mouse-click-card4 → "1/7" không đổi), nhưng không ảnh hưởng kết luận drift (JS-click sau đó
    vẫn drift ở v8.6, không drift ở v8.5).
  - Run 1440 đầy đủ kẹt ở section kpiExpand (main thread bận, JSON không ghi 8+ phút) — đã kill,
    lấy phần còn lại bằng script remainder/final tách nhỏ. Run remainder kẹt tiếp ở bước switch tab
    về Match (stage rect) — đã kill, lấy stage bằng script final (đo ngay lúc tải, không switch ngược).
  - Clip stage 1440 bằng `page.screenshot({clip})` timeout 45s ở "waiting for fonts to load" —
    đã đo stripe 1440 trên vùng stage VISIBLE trong ảnh load (120,370,855,530), min 3,26.
- Script verify riêng: `finish-v86-verify.mjs` (390/900/1440 + reduced1440), stripe:
  `finish86-stripe.py`, mini-probe glow/step1: `finish-v86-step1-glow.mjs`,
  re-probe roll v8.6: `finish-v86-roll-reprobe.mjs`, re-probe roll v8.5: `finish-v85-roll-reprobe.mjs`,
  1440 remainder: `finish-v86-1440-remainder.mjs`, 1440 KPI+stage: `finish-v86-1440-kpi-stage.mjs`
  (chứa lỗi selector, chỉ dùng để tham khảo), 1440 final: `finish-v86-1440-final.mjs`,
  reduced: `finish-v86-reduced.mjs`.

## 8. FIX IMPECCABLE (sau re-QC PASS chức năng, 2026-11-07) — ĐÃ SỬA, EXIT 0, CHỜ QC ĐỘC LẬP SAU FIX

- **Cổng:** Impeccable detect (ba chốt 2026-11-07 "Gắn cả hai vào quy trình luôn"). Chạy từ `~/workspace/design-skills`, exit 0 mới được tuyên bố xong. SSOT: `~/workspace/design-skills/QC-GATE-HALLMARK-IMPECCABLE.md`.
- **Trước fix:** exit 2, 30 findings = 27 warning + 3 advisory, 0 error (evidence `qc-independent-reqc/impeccable-v86-detect.json`).
- **Sau fix:** **exit 0, 0 finding non-advisory, chỉ còn 2 advisory** (evidence `qc-independent-reqc/impeccable-v86-fix-detect.json`).
- **md5:** `70c36f8018eb1c7b073632ebc126e902` (12.305.106 byte) → **`037b205fdb0f8d89615691d9bc48cd78`** (12.305.003 byte). Backup trước fix giữ nguyên: `v8-6-press-roll-shots/backup-v86-reqc-70c36f80.html` (md5 `70c36f80…`). Các bản cũ không đổi (v8.2 `b560dd0a…`, v8.3 `2a601c37…`, v8.4 `e04a099c…`, v8.5 `5aded884…`).
- **Báo cáo đầy đủ:** `qc-independent-reqc/IMPECCABLE-FIX-REPORT.md`.
- **8 thay đổi sửa finding + 1 advisory đã sửa (chi tiết trong fixReport §1–§2):**
  1. R1 — 22× `.sk-dot` (chip tên cầu thủ skeleton) 10px → `var(--font-size-sm)` = 12px.
  2. R2 — `.noUi-connect::after`: bỏ `animation:v65Shimmer infinite`, giữ gradient tĩnh.
  3. R3 — `#stage-skeleton::after`: bỏ `animation:v65Shimmer infinite`, giữ nền sọc sân tĩnh + chữ "Đang tải…" (loading thật còn nguyên).
  4. R4 — `.phase-seg.active::after`: bỏ `animation:v82StatusPulse infinite`, giữ dot tĩnh 8px (active còn viền + glow + fill + tên màu). Keyframes `v82StatusPulse` GIỮ (còn dùng cho `#v65-state.playing::before`).
  5. R5 — `.ft-summary`: bỏ `border-top:3px`, thay bằng `box-shadow:var(--shadow-card-tinted),inset 0 3px 0 var(--component-summary-accent)` (giữ accent mint + shadow, giữ radius 18px).
  6. R6 — all-caps-body 119 ký tự: thêm class `eyebrow--sentence` (`text-transform:none`).
  7. R7 — follow-up `wide-tracking`: `.eyebrow--sentence` thêm `letter-spacing:normal`.
  8. R8 — xóa `@keyframes v65Shimmer` (hết usage).
  9. Advisory low-contrast: `--color-dim:#7d828a` → `#8a9099` ở cả 2 block `:root` (4,18:1 → 5,02:1 trên #1f2123). 2 advisory còn lại GIỮ có lý do: repeating-stripes-gradient (sọc sân là texture có chủ đích), em-dash-overuse (31 em-dash là dấu câu hợp lệ, viết lại copy ngoài scope).
- **Không tắt thêm rule nào; waiver candidate: KHÔNG CÓ.**
- **Verify không hồi quy (script riêng, kết quả `qc-independent-reqc/imp-fix-verify.json`):** F-R1 spot PASS (card 1→"1/7", 2→"2/7", 4 chuột thật→"4/7" ở 900 + 1440); load MAIN 3 / FULL 50 / FT "MU 1 – 0 ARS" / squad 22 (Tabulator 11+11) / GOL 4,83:1 / overflowX 0 / 0 pageerror; seek 30 → 1–0/21:41; nhãn F4 không cắt (390 short 32=32, 900 full 16=16, 1440 short 49=49); reduced-motion PASS. Mắt thấy ảnh desktop + mobile: strip squad 12px không vỡ, FT summary inset shadow đọc tốt, eyebrow sentence case dễ đọc hơn.
- **Gap detector đã biết (deferred):** `.event-marker`, `#v65-state`, `.noUi-value-sub` cũng 10px nhưng detector static không flag (JS-render/vendor) — vòng sau QC riêng bằng computed style.
- **Chưa đóng vòng v8.6:** cần QC độc lập sau fix xác nhận rồi mới đóng (người build không tự approve). Sau đó mới cập nhật STATE.md + khởi v8.7.
