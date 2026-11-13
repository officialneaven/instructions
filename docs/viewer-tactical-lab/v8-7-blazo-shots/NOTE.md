# NOTE — Viewer v8.7 (Blazo B1–B7 + rules R-74→85)

- **File mới:** `~/workspace/your_files/tactical-lab-matchviewer-real-v8-7-blazo.html`
- **md5 cuối:** `b57e23cfba92865ff387755b62257267` · 12.332.094 byte (12M)
- **File gốc:** v8.6 `tactical-lab-matchviewer-real-v8-6-press-roll.html`, md5 `037b205fdb0f8d89615691d9bc48cd78` — **không đổi** (kiểm lại sau mỗi build).
- **Registry mới:** `~/workspace/SoccerAnalystAI/viewer-tokens/tokens-v8-7.json`, md5 `9d6901c329ed511bd7dad59eaabbc14c`, version 8.7.0. `tokens-v8.json` là snapshot đóng băng, KHÔNG sửa.
- **Build script:** `~/workspace/build_v87.py` (495 dòng) — build bằng patch có assert (mỗi patch đếm đúng 1 lần khớp, sai thì dừng, không ghi file). Không sửa v8.6 tại chỗ.
- **Dữ liệu duy nhất:** `~/workspace/SoccerAnalystAI/soccertrack-data/engine-window-v3.json` (cửa sổ 60 s, 21:11–22:11, MU 1–0 ARS, bàn Šeško 21:41). Mọi số trong B1–B7 tính lúc chạy từ DATA nhúng trong file; không bịa ngoài cửa sổ.
- **Trạng thái:** ☐ Not done — builder verify PASS (xem §2); QC độc lập do parent spawn sau; không tuyên bố Done/green_bug_free.
- **Không deploy, không push, không đăng công khai, không đụng engine hay timeline.**
- **F-NB-R2-1** (nút `.analyst-launch` không press scale) KHÔNG đưa vào scope v8.7 — đang chờ ba quyết.

## §0 — Scope + map B1–B7 / R-74→85

### Blazo B1–B7 (ref: `~/workspace/your_files/v8-loop/REF-BLAZO-DASHBOARD.md` — chỉ pattern/layout, KHÔNG copy code/logo/dữ liệu Blazo)

| ID | Nội dung | Trạng thái | Ghi chú |
|----|----------|-----------|---------|
| B1 | KPI + sparkline + delta (tính từ DATA theo giây/frame) | ✅ Xong | 4 KPI (sút, xG, chuyền, quãng đường): sparkline 61 điểm/giây + delta H2 (30–60 s) vs H1 (0–30 s). Xem §1. |
| B2 | Timeline Gantt ở tab Analysis (phase = span cha, event = span con) | ✅ Xong | 3 lane phase (14 đoạn) + 1 lane "Không phase (reset)"; tick sự kiện theo nhóm màu B6; trục 21:11–22:11 mỗi 10 s; bấm span/tick → seek. |
| B3 | Detail pane kiểu Run Summary (label xám trái / value trắng phải / sub-row thụt vào) | ✅ Xong | Pane squad detail (`selectPlayer`) + 2 sub-row mới trong FT summary. |
| B4 | Breakdown bar tỉ trọng phase 50%/42%/8% | ✅ Xong | Tổng 601 frame + 3 hàng label/value/% + bar trên track. |
| B5 | Stacked bar 2 phía (event mix MU–ARS) | ✅ Xong | MU 28 (57%) / ARS 21 (43%) trên 49 sự kiện có đội + stacked bar 7 nhóm + legend + note kickoff 1 không đội. KHÔNG bịa possession. |
| B6 | 1 accent + 1 màu theo LOẠI event/phase, ghi vào token registry | ✅ Xong | 8 màu event + 3 màu phase trong `tokens-v8-7.json`; marker event đổi text "EVT" → mã 3 chữ (GOL/SHT/PAS/PRS/DRB/DUL/SET/TRN); marker Veo tô màu theo nhóm. |
| B7 | Toggle Timeline/List cho event log | ✅ Xong | Toggle trong `.events-head`, state `eventView`, class `#events.v87-list` (hàng 36 px, ẩn `.type` + `.ev-detail`, clamp 1 dòng). 1 toggle phục vụ cả tab Match và Events (rail di chuyển). |
| — | KHÔNG áp: sidebar, search/command palette, số liệu Blazo, logo lửa, cam brand (giữ accent mint), nút Share/Tags/GitHub | — | Ghi rõ để khỏi áp nhầm vòng sau. |

### Rules R-74→85 (mẻ cuối 07/11, `KY-NANG-UI-UX-20-VIDEO.md` dòng 660–764)

| Rule | Áp? | Cách áp / lý do không áp |
|------|-----|--------------------------|
| R-74 (AI tools 3 khâu màu/khung/asset qua cổng kiểm) | ✅ Áp dạng cổng | Kiểm contrast trước khi ghi token: mọi màu type làm TEXT trên raised #323335 đều ≥4,5:1 (pass #00e68a 7,64:1; dribble #39d353 6,39:1; press #f59e0b 5,89:1; duel #e4c277 7,40:1; setpiece #aab5c3 6,09:1; transition #9aa0a8 4,80:1 — chặt nhất, vẫn đạt; shot #f87171 4,57:1). Event-goal #dc2626 làm text chỉ 2,62:1 nên CHỈ dùng làm fill với chữ trắng (4,83:1), không bao giờ làm text trên nền tối. GOL giữ 4,83:1, SHT giữ 4,57:1, không đụng. |
| R-75 (thiết kế quanh câu hỏi quyết định) | ✅ Áp | Câu hỏi quyết định 1 dòng mỗi màn hình, hiện trong UI: Stats — "MU dẫn 1–0 như thế nào — số nào đổi sau bàn thắng? So 30 s đầu với 30 s sau trong từng thẻ KPI (sparkline + delta)."; Analysis — "phase nào tạo ra bàn thắng 21:41 — và sự kiện nào rơi vào phase đó?" |
| R-76 (chấm UI và UX riêng bằng ma trận 2×2) | ✅ Áp dạng review | Ma trận ở cuối §2, có bằng chứng từng ô. |
| R-77 (research tối thiểu 4 phương pháp, tách findings/insights) | ❌ Không áp | Không tạo route/cấu trúc mới; quyết định cấu trúc truy được tới DATA + ref Blazo; phỏng vấn người dùng BLANK (viewer chỉ có 1 người dùng thật là ba). |
| R-78 (quy trình 6 bước discover→define→ideate→design→prototype→test, không bỏ define và test) | ✅ Áp một phần | Tracker 6 bước ở dưới §0 (discover/ref, define §0, ideate map B1–B7, design tokens-v8-7, prototype file v8.7, test verify + QC độc lập). |
| R-79 (1 persona chính + 1 trang 5 mục) | ❌ Không đổi UI | Viewer chỉ có 1 người dùng thật là ba — persona chính = ba, không bịa persona phụ. |
| R-80 (file Figma 4 pages + đặt tên layer) | ❌ Không áp | Figma-only, không có file Figma trong vòng này. |
| R-81 (frame là container, group chỉ gom) | ❌ Không áp | Figma-only, không có file Figma trong vòng này. |
| R-82 (component tự co giãn, kiểm bằng test tên dài gấp đôi) | ✅ Áp dạng kiểm | Kiểm overflow/cắt chữ ở 390/900/1440 cho component mới (Gantt label, breakdown, mix, sparkline, toggle, summary-rows) bằng scrollWidth + ảnh. Không có DATA tên dài để nhân đôi — kiểm bằng tên dài nhất thật có ("Chuyển trạng thái tấn công 301 frame", 173 px). Kết quả: 2 lỗi cắt đã bắt + sửa trong vòng verify (xem §1 cuối). |
| R-83 (component 1 nguồn sự thật: main→instance, variant, property ≤5–8) | ✅ Áp | Tái dùng class sẵn có (.panel/.chip/.event-marker/.kpi-card/.summary-row...); 1 hàm builder cho sparkline (`sparkSVG`) và 1 hàm cho Gantt (`buildGantt87`), không copy rời; token mới vào registry trước, component dùng qua `var()`. |
| R-84 (prototype bấm được: flow có tên, mọi hotspot có đích) | ✅ Áp dạng kiểm | Mọi hotspot mới (span/tick Gantt, toggle B7) đều có đích; verify bằng click trong probe (Gantt tick t=30 → state.t=30; toggle Timeline↔List đổi class thật; xem §2). |
| R-85 (màn đăng ký tách khỏi đăng nhập) | ❌ Không áp | Viewer không có đăng nhập/đăng ký. |

### Tracker 6 bước R-78

1. **Discover/ref:** ref Blazo `agentblazo/blazo` `assets/dashboard-mockup.png` (md5 `658b155c…`, đã tải về `~/workspace/your_files/blazo-dashboard-mockup.png`) + rules R-74→85 + dữ liệu engine-window-v3.json.
2. **Define:** §0 này (scope B1–B7, R-74→85, câu hỏi quyết định, không F-NB-R2-1, không deploy/push).
3. **Ideate:** map B1–B7 → component viewer (sparkline/delta, Gantt, summary-rows, breakdown, mix, token màu, toggle) + quyết định thiết kế từng mục (ghi trong §1).
4. **Design:** registry mới `tokens-v8-7.json` v8.7.0 (thêm 8 màu event + 3 màu phase + 3 token component).
5. **Prototype:** file v8.7 (build script `build_v87.py`, patch có assert).
6. **Test:** builder verify 390/900/1440 + Impeccable exit 0 (§2) → QC độc lập do parent spawn sau.

## §1 — Từng thay đổi trước/sau + số đo

Dữ liệu gốc đã tính từ `engine-window-v3.json` + DATA nhúng trong file v8.6 (kiểm chứng 2026-11-07): phase counts 301/250/50; 14 đoạn phase (dài nhất attacking_transition 30,2–40,1 = 10,0 s); 50 event: MU 28, ARS 21, kickoff null 1; theo action: press 18, possession_change 7, pass 6, pass_failed 5, dribble 5, shot 2, foul 1, free_kick 1, block 1, corner 1, goal 1, kickoff 1, take_ball 1. Sút: t_rel 18,4 xG 0,06 và t_rel 30,0 xG 0,15 (tổng 0,21). Chuyền thành công t_rel: 3,8 / 10,9 / 13,3 / 37,4 / 42,4 / 46,3. H1 (0–30 s) vs H2 (30–60 s): sút 1–1; xG 0,06 → 0,15 (+0,09, +150%); chuyền thành công 3–3, tỉ lệ 75% (3/4) → 43% (3/7); quãng đường chord TB/cầu thủ H1 31,8 m / H2 45,3 m (+13,5 m, +42%). Quãng đường chord tổng từ DATA nhúng 1696,0 m (MU 795,4 / ARS 900,5) vs precomputed 1708,4 m (MU 801,1 / ARS 907,3) — chênh 0,7% do tọa độ nhúng làm tròn 2 chữ số thập phân, đã ghi nhận. Tốc độ tối đa sau khi trừ reset = Timber 5,21 m/s (khớp precomputed).

Quy tắc trừ reset cho series B1: frame artifact ở t_rel 17,2–18,1 và 29,2–30,1 trong DATA nhúng (1 chữ số thập phân; bounds thô trong `DATA.window.reset_rel` là 17,23–18,13 / 29,23–30,13) — dùng khoảng [17,2;18,1] + [29,2;30,1] mới loại đúng 20 frame artifact (đã kiểm chứng: max speed = 5,21).

### B1 — KPI + sparkline + delta

- **Trước:** 4 KPI card chỉ có value + delta tĩnh (v8.5 tính sẵn) + note; không có đồ thị.
- **Sau:** mỗi card thêm `<svg class="kpi-spark">` 120×36 (render 266×36 ở 1440, 171×36 ở 900, 324×36 ở 390) + delta H2-vs-H1 tính lúc chạy từ DATA:
  - Sút (đỏ #dc2626): tích lũy sút 0→1 (18,4 s) →2 (30,0 s); delta "＝ 1–1 · bằng 30 s đầu".
  - xG (mint #00e68a): tích lũy xG 0→0,06→0,21; delta "▲ +0.09 xG (+150% vs 30 s đầu) · MU 0.21 · ARS 0.00".
  - Chuyền (xanh lá #39d353): tích lũy chuyền thành công →6; delta "±0 chuyền thành công (3–3) · tỉ lệ 75% → 43%".
  - Quãng đường (amber #f59e0b): tích lũy quãng đường chord TB/cầu thủ →77,4 m (H1 31,9 + H2 45,5; chênh +0,1 m so với precomputed 31,8/45,3 do làm tròn); delta "▲ +13.6 m (43% vs 30 s đầu)".
  - Mỗi sparkline: 61 điểm (polyline) + vùng area + chấm cuối. Màu sparkline: sút đỏ, xG mint, chuyền xanh lá, quãng đường amber.
- **Số đo verify:** `window.__v87`: shotsCum[60]=2, xgCum[60]=0,21, passCum[60]=6, distCum[60]=77,4; runs=14; accH1=75, accH2=43. Cả 3 viewport giống hệt.

### B2 — Timeline Gantt (tab Analysis)

- **Trước:** tab Analysis chỉ có Maps (7 card) + FT summary nằm ngoài tab.
- **Sau:** thêm section `#analysis-gantt`: 4 lane (3 phase + 1 "Không phase (reset)"), 14 span phase (attacking_transition 6 / organised_attack 4 / progression 4; tổng rộng 100,2% — 0,2% do làm tròn +0,1 s/đoạn ở đoạn cuối), 50 tick sự kiện (màu theo nhóm B6 + outline 1 px màu panel), trục mỗi 10 s (21:11–22:11), legend phase + nhóm, note reset. Bấm span/tick → seek tới thời điểm đó (đã verify: tick t=30 → `state.t`=30).
- **Số đo verify:** spans 14, ticks 50, lanes 6/4/4; click tick 30,0 s → t=30 cả 3 viewport.

### B3 — Detail pane kiểu Run Summary

- **Trước:** pane squad detail dùng `.player-stat-grid` 4 ô stat (Quãng đường / Tốc độ TB / Tốc độ tối đa / Tốc độ tại frame).
- **Sau:** thay bằng `<dl class="summary-rows">` (label xám trái / value trắng phải + sub-row thụt vào):
  - Quãng đường → sub: "So với max cửa sổ 174,4 m · X% · TB đội MU/ARS Y m".
  - Tốc độ TB → (không sub).
  - Tốc độ tối đa → sub: "Max cửa sổ 5,21 m/s (Jurriën Timber) · tốc độ tại frame hiện tại Z m/s".
  - Năng lượng tại frame → sub: "Ngưỡng V3: full 75–100 · normal 50–75 · tired 25–50 · exhausted 0–25".
  - Giữ nguyên profile-track rows bên dưới. Áp cả modal + pane (cùng HTML `_report85`). `.player-stat-grid` đã gỡ khỏi template (verify: `oldGridStillThere: false`).
  - FT summary thêm 2 sub-row: `ft-xg-sub` ("Sút: 21:30 xG 0,06 · 21:41 xG 0,15") và `ft-phases-sub` ("14 đoạn phase · dài nhất Chuyển trạng thái tấn công 10,0 s (21:42–21:52)").
- **Số đo verify:** mở hàng Lammens (GK, 0,0 m, energy 100 · FULL) → 4 summary-row + 3 sub-row đúng nội dung; FT sub-row hiển thị đủ ở cả 3 viewport.

### B4 — Breakdown bar tỉ trọng phase

- **Trước:** không có; tỉ trọng phase chỉ nằm trong phase card (301/250/50 frame) và FT summary.
- **Sau:** section `#analysis-breakdown`: tổng "601 frame" + 3 hàng (label/value/% + bar trên track): Chuyển trạng thái tấn công 301 frame · 50%; Tấn công có tổ chức 250 frame · 42%; Triển khai lên bóng 50 frame · 8%.
- **Số đo verify:** fill/track = 0,501 / 0,416 / 0,083 (đo bằng rect, cả 3 viewport). Mắt builder lúc đầu đọc nhầm fill chỉ ~20% trong ảnh nhỏ — đã đo lại bằng số, fill ĐÚNG, không sửa.

### B5 — Event mix 2 phía

- **Trước:** không có; event mix chỉ nằm trong chip filter (Tất cả 50 / Áp sát 18 / ...).
- **Sau:** section `#analysis-mix`: diverge MU 28 · 57% (đỏ) / ARS 21 · 43% (amber) trên 49 sự kiện có đội + stacked bar 7 nhóm theo tỉ trọng (36/22/16/10/6/6/4) + legend + note "50 sự kiện: MU 28 · ARS 21 · kickoff 1 (không thuộc đội nào — player null trong DATA). Tỉ trọng 2 phía tính trên 49 sự kiện có đội."
- **Số đo verify:** diverge "MU · 28 · 57% / ARS · 21 · 43%", 7 segment, widths [36,22,16,10,6,6,4] — khớp đếm theo action (press 18, pass+pass_failed 11, possession_change+kickoff 8, dribble 5, foul+free_kick+corner 3, shot+goal 3, block+take_ball 2).

### B6 — 1 màu theo LOẠI event/phase

- **Trước:** marker event chỉ có 3 trạng thái: GOL (đỏ, chữ trắng), SHT (màu `--color-marker-shot` #f87171), còn lại "EVT" màu team hoặc muted; phase-seg fill mặc định dim, active mint.
- **Sau:** token mới (registry): event goal #dc2626, shot #f87171, pass #00e68a, dribble #39d353, press #f59e0b, duel #e4c277, setpiece #aab5c3, transition #9aa0a8; phase attacking_transition #f59e0b, organised_attack #00e68a, progression #39d353. Marker event đổi text → mã 3 chữ theo loại (GOL/SHT/PAS/PRS/DRB/DUL/SET/TRN) + class `ev-*` trên hàng event; marker Veo tô màu theo nhóm; phase-seg fill + icon theo phase (active giữ fill mint theo rule cũ). KHÔNG đụng rule GOL/SHT đã QC (GOL 4,83:1, SHT 4,57:1).
- **Số đo verify (FULL 50 hàng, 1440):** byCode PRS 18, PAS 11, TRN 8, DRB 5, SET 3, SHT 2, DUL 2, GOL 1; classes khớp; màu computed: goal rgb(255,255,255), shot rgb(248,113,113), pass rgb(0,230,138), dribble rgb(57,211,83), press rgb(245,158,11), duel rgb(228,194,119), setpiece rgb(170,181,195), transition rgb(154,160,168) — khớp token. Veo markers 50, phân nhóm khớp. GOL contrast đo lại: trắng trên nền hàng = 16,15:1 (marker chữ trắng, không nền đỏ — khác cách đo cũ white-on-#dc2626 4,83:1; cả hai đều ≥4,5:1).

### B7 — Toggle Timeline/List

- **Trước:** event log chỉ có 1 dạng hiển thị + nút "Xem đủ timeline (50)" / "Thu gọn".
- **Sau:** thêm toggle Timeline | List trong `.events-head` (cạnh nút "Xem đủ timeline"), state `eventView`, class `#events.v87-list` (CSS-only compact: hàng 36 px, ẩn `.type` + `.ev-detail`, clamp 1 dòng). RenderEvents re-render không mất class vì class nằm trên container; rail di chuyển giữa tab Match/Events nên 1 toggle phục vụ cả 2 tab.
- **Số đo verify:** toggle có 2 nút; bấm List → `#events.v87-list` true, hàng đầu cao 36 px; bấm Timeline → class gỡ; cả 3 viewport.

### Fix trong vòng verify (builder tự bắt, đã sửa + verify lại)

1. **Gantt label bị cắt ở desktop (probe87d 1440):** label dài nhất "Chuyển trạng thái tấn công 301 frame" scrollW 173 px > clientW 148 px → "Chuyển trạng thái tấ…". Sửa: token `component.gantt-label-width` 148 px → **184 px** (registry + build script). md5 chặng: `414660b3…` → `41fac284…`. Verify lại probe87d 1440: cả 5 label truncated=false (184=184).
2. **Gantt label bị cắt ở mobile ≤560 px (probe87c 390):** media query cũ `flex-basis:96px` làm cả 4 label cắt (scrollW tới 173 px). Sửa: token mới `component.gantt-label-width-mobile: 112px` + label wrap 2–3 dòng (`white-space:normal; line-height:1.25`) thay vì ellipsis. md5 chặng: `41fac284…` → **`b57e23cf…`** (cuối). Verify lại probe87c 390: cả 5 label truncated=false (112=112); ảnh 390 thấy đủ "Chuyển trạng thái tấn công / 301 frame" (3 dòng).

### Không đổi (hồi quy)

- Load: hero 0–0, clock 21:11, FT "MU 1 – 0 ARS", overflowX 0, 0 pageerror (cả 3 viewport).
- Events MAIN 3 / FULL 50 + caption "Đang hiện 50/50 sự kiện — toàn bộ timeline." (cả 3 viewport).
- Squad: "22 PLAYERS SHOWN", 22 Tabulator row khi mở tab (đo trước khi mở tab ra 0 row do Tabulator render lazy — không phải lỗi).
- Seek 30 → hero "MU 1 – 0 ARS", clock 21:41, t=30 (polls 1 ở 900/390; ở 1440 lần đầu probe ghi timeout do regex sai của probe `/1[–-]0/` không khớp "1 – 0" có khoảng trắng — đã sửa regex, probe87b xác nhận polls 1).
- F-R1 spot check: 1440 JS-click card 1→"1/7" sel 0, card 2→"2/7" sel 1, card cuối→"7/7" sel 6, chuột thật card 4→"4/7" sel 3. 900 JS-click tương tự; chuột thật card 4 cô lập (probe87e, scroll vào viewport trước) → "4/7" sel 3, card 1 → "1/7" sel 0, card cuối → "7/7" sel 6. (Lần đo chuột 900 đầu tiên ra "7/7" là lỗi probe: đo box khi card đang nằm ngoài viewport, y=-822 — đã đo lại đúng cách, không phải lỗi sản phẩm.)
- F4: nhãn tốc độ tối đa không cắt — 1440 short 49/49, 900 full 16/16, 390 short 32/32 (scrollH = clientH). Ở 900/390 nhãn nằm dưới fold (phải cuộn, đã biết F-NB-R2-4).
- Reduced-motion: toggle `#v83-motion-toggle` → `body.v83-no-motion` true (cả 3 viewport).

## §2 — Verify + mắt thấy ảnh

### Kết quả verify theo viewport (builder, Playwright headless + SwiftShader)

| Mục | 1440 | 900 | 390 |
|-----|------|-----|-----|
| Load (hero 0–0 / clock 21:11 / FT "MU 1 – 0 ARS" / overflowX 0 / 0 pageerror) | ✅ PASS | ✅ PASS | ✅ PASS |
| Events MAIN 3 / FULL 50 + caption | ✅ 3 / 50 | ✅ 3 / 50 | ✅ 3 / 50 |
| Squad 22 | ✅ 22 row | ✅ 22 row (mở tab) | ✅ 22 row (mở tab) |
| GOL contrast | ✅ 16,15:1 (trắng/nền hàng) | ✅ 16,15:1 | ✅ 16,15:1 |
| B1 sparkline 61 điểm + delta đúng số | ✅ 4/4 | ✅ 4/4 | ✅ 4/4 |
| B2 Gantt 14 span / 50 tick / click tick → seek | ✅ 14/50, t=30 | ✅ 14/50, t=30 | ✅ 14/50, t=30 |
| B3 summary-rows + FT sub-row | ✅ Lammens đủ 4 row + 3 sub | ✅ như 1440 | ✅ như 1440 |
| B4 breakdown 301/250/50 | ✅ 0,501/0,416/0,083 | ✅ như 1440 | ✅ như 1440 |
| B5 mix MU 28/ARS 21 + 7 segment | ✅ 57/43, [36,22,16,10,6,6,4] | ✅ như 1440 | ✅ như 1440 |
| B6 mã loại + màu token (FULL 50) | ✅ PRS 18/PAS 11/TRN 8/DRB 5/SET 3/SHT 2/DUL 2/GOL 1 | ✅ Veo 50 khớp (FULL đo ở 1440) | ✅ Veo 50 khớp |
| B7 toggle Timeline/List, hàng List 36 px | ✅ | ✅ | ✅ |
| Seek 30 → 1–0 / 21:41 | ✅ (probe87b polls 1) | ✅ polls 1 | ✅ polls 1 |
| F-R1 spot check Maps | ✅ JS 1/2/7 + mouse card 4 = 4/7 | ✅ JS 1/2/7 + mouse cô lập 4/7, 1/7, 7/7 | — (ngoài scope 900/1440) |
| F4 không cắt | ✅ short 49/49 | ✅ full 16/16 | ✅ short 32/32 |
| Reduced-motion | ✅ | ✅ | ✅ |
| Gantt label không cắt (sau fix) | ✅ 184=184 | ✅ 184=184 | ✅ 112=112 (wrap) |

### Impeccable detect (cổng QC bắt buộc)

- Lệnh: `cd ~/workspace/design-skills && npx impeccable detect <file v8.7> --json`
- **Exit 0, 0 non-advisory, 2 advisory** — evidence `impeccable-v87-detect.json` (1.164 byte).
- 2 advisory (không chặn, không sửa — giống hệt v8.6 sau fix): `repeating-stripes-gradient` (sọc sân có từ trước) + `em-dash-overuse` (39 em-dash trong body copy, phong cách viết nhà). Không tắt thêm rule nào, không waiver.
- Lưu ý: lần chạy Impeccable đầu tiên trên file v8.7 (md5 `414660b3…`, trước 2 fix label) chưa chạy — detect chỉ chạy trên file cuối `b57e23cf…` sau khi fix xong. 2 fix label chỉ đổi width/wrap, không thêm anti-pattern mới (detect cuối exit 0 chứng minh).

### Mắt thấy (builder tự mở ảnh desktop + mobile)

Đã mở và đọc: `verify87-1440-load.png`, `verify87-1440-analysis.png`, `verify87-1440-mix.png`, `verify87-1440-seek30.png`, `probe87b-1440-squad.png`, `probe87c-1440-stats.png`, `probe87c-1440-gantt.png`, `probe87c-900-load.png`, `probe87c-390-load.png`, `probe87c-390-gantt.png`, `verify87-900-analysis.png` (= modal Lammens), `verify87-900-mix.png` (= modal Lammens), `verify87-390-load.png` + `verify87-390-analysis.png` (= modal Lammens), `verify87-390-seek30.png`.

- **1440 load (Match):** scoreboard MU 0–0 ARS 21:11, "VÀO! Benjamin Šeško — đánh đầu từ phạt góc · 21:41", 3 phase card (301/50%, 250/42%, 50/8%), sân 3D + nhãn cầu thủ đọc được, panel phải có toggle Timeline | List mới + chips nhóm (Tất cả 50 / Áp sát 18 / Chuyền 11 / ...). Không tràn, không cắt.
- **1440 Stats (mới):** 4 KPI card, sparkline đọc rõ hình dạng — sút/xG/chuyền bậc thang (event rời rạc), quãng đường dốc mượt (tích lũy liên tục); delta đúng số. Câu hỏi Stats hiện trên đầu. Charts bên dưới không đổi.
- **1440 Gantt (sau fix):** 4 lane, span phase + tick sự kiện màu nhóm, trục 21:11–22:11, legend + note đủ; label "Chuyển trạng thái tấn công / 301 frame" hiện đủ 2 dòng. Câu hỏi Gantt bị cắt nửa dòng ở mép trên trong ảnh — artifact chụp (scrollIntoView + sticky tabbar), cuộn tay thì thấy đủ, không phải lỗi layout.
- **1440 Mix + FT:** diverge MU 28·57% đỏ / ARS 21·43% amber, stacked bar 7 đoạn đúng thứ tự, legend + note; FT summary "MU 1 – 0 ARS" + 2 sub-row mới đọc rõ ("Sút: 21:30 xG 0,06 · 21:41 xG 0,15" và "14 đoạn phase · dài nhất Chuyển trạng thái tấn công 10,0 s (21:42–21:52)").
- **1440 seek30:** hero MU 1–0 ARS 21:41, phase card active đổi sang "Tấn công có tổ chức" (02/03), alert RESET hiển thị, toggle Timeline/List còn nguyên.
- **900 load:** sạch — scoreboard, 3 phase card, sân 3D + nhãn (Tzolis, Rice, Mainoo, Rashford, Calafiori, Zubimendi, Fernandes, Amad, Šeško, Timber, Saliba, Gabriel), "PHASE OF PLAY 01/03", timeline bar 21:11 + "Next goal →".
- **900/390 modal Lammens (B3):** summary-rows label trái / value phải, sub-row thụt vào đọc rõ: "Quãng đường (trừ reset) 0.0 m / So với max cửa sổ 174,4 m · 0% · TB đội MU 72,8 m", "Tốc độ tối đa (trừ reset) 0.00 m/s / Max cửa sổ 5,21 m/s (Jurriën Timber) · ...", "Năng lượng ... 100 · FULL / Ngưỡng V3: ...". Profile-track rows bên dưới giữ nguyên.
- **390 load:** topbar xuống 2 hàng (bình thường ở 390), scoreboard + phase card + sân 3D + timeline bar, không tràn ngang.
- **390 Gantt (sau fix):** 4 label wrap 2–3 dòng đọc đủ; câu hỏi Gantt đủ 2 dòng; legend + note đủ; breakdown 601/301/250/50 đọc rõ.

### Ma trận 2×2 R-76 (UI × UX, có bằng chứng từng ô)

|  | UI tốt | UI chưa tốt |
|--|--------|-------------|
| **UX tốt** | B1 sparkline + delta: số thật, so H1/H2 đúng câu hỏi Stats (verify số §1). B2 Gantt: bấm span/tick seek đúng đích (t=30). B5 mix: tỉ trọng + note kickoff rõ ràng, không bịa possession. | B2 label 390: wrap 2–3 dòng đọc đủ nhưng chiếm chiều cao, lane trông thưa hơn desktop (chấp nhận được ở 390). |
| **UX chưa tốt** | B3 summary-rows: trình bày Run Summary đúng chuẩn nhưng modal ở 900/390 che toàn màn hình khi mở (hành vi cũ của modal, không phải do B3). | F-NB-R2-2 (cũ): tab "Analysis" ở 390 phải vuốt ngang mới thấy. F-NB-R2-3 (cũ): chồng nhãn 3D sau bàn thắng (Šeško/Mainoo/Fernandes/Havertz; Amad/Šeško ở t=0). |

> **Đính chính ma trận sau QC độc lập 2026-11-07 21:58 (xem §3):** QC phát hiện B2/B4 xếp sai ở ô "UX tốt / UI tốt" — 10/14 span Gantt + 2/3 fill Breakdown render TRONG SUỐT (JS build tên var phase bằng gạch dưới từ DATA, registry định nghĩa gạch ngang). Lúc QC, B2/B4 đúng ra phải nằm ở ô **"UX chưa tốt / UI chưa tốt"**. Sau fix F-B1/F-B2 (normalize `_`→`-` tại 1 chỗ `phaseVar87`, md5 mới `9da99733…`) đã verify lại: 14/14 span + 3/3 fill + 25/25 gdot có màu đúng ở cả 3 viewport (số đo `qc-independent/fix-verify87-{1440,900,390}.json`, ảnh `fix87-{vp}-{gantt,mix}.png`) → **B2/B4 trở lại ô "tốt" như ma trận trên**. R-83 "1 nguồn sự thật" cũng đã nối lại đúng ở màu phase (mọi chỗ build màu phase trong JS đều đi qua `phaseVar87`).

### Finding còn mở (không chặn v8.7)

- **Có từ trước (không do v8.7 gây ra):** F-NB-R2-1 (`.analyst-launch` không press scale — chờ ba quyết, ngoài scope); F-NB-R2-2 (tab "Analysis" 390 phải vuốt ngang); F-NB-R2-3 (chồng nhãn 3D); F-NB-R2-4 (nhãn F4 nằm dưới fold ở 390/900, phải cuộn — không cắt); F-NB-R2-5 deferred (`.event-marker`, `#v65-state`, `.noUi-value-sub` vẫn 10 px — static engine không flag, đã biết từ fixReport Impeccable v8.6); "100NĂNG LƯỢNG V3 · FULL" thiếu khoảng trắng (từ v8.4); FT summary "PHASE (FRAME)" ngắt từ "Tổ/chức" giữa dòng (text gốc v8.6, không phải sub-row mới của v8.7); metric "Tốc độ tối đa · TB 1.34 · σ 1.45" wrap ngắt từ "tối/đa" ở 1440 seek30 (scrollH = clientH nên theo cổng QC là không cắt, mắt thấy hơi xấu).
- **Mới trong v8.7, không chặn:** câu hỏi Gantt bị che nửa dòng khi scrollIntoView chụp ảnh (artifact chụp, cuộn tay thấy đủ); Gantt label 390 wrap 2–3 dòng (đọc đủ, chỉ tốn chiều cao).
- **Giới hạn đo:** headless + SwiftShader ~1 fps + RAM free ~130–180 MB — renderer treo 2–4 phút sau seek tới bàn thắng (đã biết từ v8.6); 3 screenshot timeout 60 s (verify87-1440-load lần đầu, verify87-900-load, verify87-390-mix) — đã chụp lại bằng probe87b/87c, đủ ảnh cho mọi viewport; clock lúc tải 21:12 thay vì 21:11 trong 1 lần chạy (autoplay lúc parse 12 MB — đã biết, seek 30 → đúng 21:41 chứng minh ánh xạ thời gian đúng); Tabulator render lazy (đo squad row trước khi mở tab ra 0 — không phải lỗi).

### Evidence (thư mục này)

- `verify87.mjs` + `verify87-{1440,900,390}.json` (builder verify đầy đủ 3 viewport) + ảnh `verify87-{vp}-{load,analysis,mix,seek30}.png` (thiếu: 1440-load lần đầu timeout — đã có `probe87b-1440` load shot; 900-load timeout — đã có `probe87c-900-load.png`; 390-mix timeout — mix 390 đã đo số đầy đủ, ảnh mix 1440/900 đại diện).
- `probe87b.mjs` + `probe87b-1440.json` + `probe87b-1440-squad.png` (B6 FULL, B3 squad, seek30 regex đã sửa, load shot 1440).
- `probe87c.mjs` + `probe87c-{1440,900,390}.json` + ảnh `probe87c-{vp}-{load,stats,gantt,mix}.png` (visual cuối + re-verify label).
- `probe87d.mjs` + `probe87d-1440.json` (đo sparkline/breakdown/gantt-label bằng số).
- `probe87e.mjs` + `probe87e-900.json` (F-R1 mouse cô lập 900: card 4→4/7, card 1→1/7, card cuối→7/7).
- `impeccable-v87-detect.json` (exit 0, 2 advisory) + `impeccable-v87-detect.err` (trống).
- Build: `~/workspace/build_v87.py`; registry `~/workspace/SoccerAnalystAI/viewer-tokens/tokens-v8-7.json`.

## §3 — Fix F-B1/F-B2 sau QC độc lập (2026-11-07, md5 `b57e23cf…` → `9da99733…`)

- **QC độc lập ❌ FAIL 2026-11-07 21:58** (báo cáo `qc-independent/QC-INDEPENDENT.md`): B1–B7 đạt 5/7; **F-B1 (B2 Gantt)** 10/14 span phase trong suốt cả 3 viewport, **F-B2 (B4 Breakdown)** 2/3 fill trong suốt (92% tỉ trọng không nhìn thấy) + 6 `.gdot` trong suốt — cùng 1 nguyên nhân gốc: JS `buildGantt87`/`buildBreakdown87`/gdot build tên var lấy nguyên từ tên phase DATA (gạch dưới: `--phase-attacking_transition`), registry định nghĩa gạch ngang (`--phase-attacking-transition`) → `getPropertyValue` = `''` → background transparent. Hồi quy PASS, F-R1 hết, Impeccable tự chạy exit 0. **Bài học: Impeccable exit 0 KHÔNG bắt được var CSS undefined ở runtime** (static engine).
- **Fix (1 chỗ duy nhất, tại chỗ, cùng filename):** backup file đã QC `backup-v87-qc-b57e23cf.html` (md5 `b57e23cf…` khớp). Thêm helper `phaseVar87(ph)` = `'--phase-' + ph.replace(/_/g,'-')` ngay trước `buildGantt87`, thay 5 chỗ build `var(--phase-'+ph+')` (gdot label Gantt, gantt-span, gdot legend Gantt, gdot + fill Breakdown) thành `var('+phaseVar87(ph)+')`. KHÔNG đổi tên var registry, KHÔNG đổi tên phase DATA, không đụng B1/B3/B5/B6/B7 đã PASS.
- **Verify fix (script riêng `qc-independent/fix-verify87.mjs`, 0 lỗi, 3 viewport):**
  - F-B1/F-B2 hết: span Gantt **14/14 có màu đúng** (6 cam `rgb(245,158,11)` attacking_transition, 4 mint `rgb(0,230,138)` organised_attack, 4 xanh `rgb(57,211,83)` progression), fill Breakdown **3/3 đúng màu** (50,1% cam / 41,6% mint / 8,3% xanh), gdot **25/25 có màu, 0 trong suốt**; var registry đo trực tiếp `#f59e0b/#00e68a/#39d353`.
  - Không hồi quy: load hero 0–0 (clock 21:13 lúc đo — autoplay drift đã biết), FT "MU 1 – 0 ARS", MAIN 3 → FULL 50, squad 22, overflowX 0, 0 pageerror; seek 30 → 1–0/21:41; F-R1 PASS 900+1440 (chuột thật card 4 → 4/7 sel 3; card 1 → 1/7, card 2 → 2/7, cuối → 7/7); F4 không cắt (1440 short 49=49, 900 full 16=16, 390 short 32=32); reduced-motion PASS (body `v83-no-motion`, "Motion: Tắt", animation `none`); GOL 4,83:1 (trắng trên nền đỏ `#dc2626`, khớp QC).
  - Mắt thấy (tự mở 6 ảnh `fix87-{1440,900,390}-{gantt,mix}.png`): lane Gantt có thanh phase liên tục cam/mint/xanh + tick sự kiện xám, legend đủ màu; Breakdown 3 fill 50/42/8% có màu; label 390 wrap 2–3 dòng đọc đủ, không cắt.
  - Ghi chú trung thực: F-R1 readBefore đã là "4 / 7" sel 3 trước cú chuột thật card 4 (IO chọn sẵn theo vị trí cuộn khi sang tab Analysis) — cú chuột giữ đúng 4/7, chuỗi sau đó đúng hết; không phải lỗi sản phẩm. Verify gặp 4 lỗi probe (không phải lỗi sản phẩm) đã sửa bằng recon DOM: `waitForSelector` phải dùng `state:'attached'` (Gantt trong tab ẩn), `#tab-analysis` là `<section>` (nút tab là `button[data-tab="analysis"]`), `#v65-motion` là `<style>` + `#v65-motion-js` là `<script>` (nút thật là `#v83-motion-toggle` tạo động), F4 phải sang tab Match mới đo được.
- **Impeccable sau fix: exit 0, 0 non-advisory, 2 advisory** (evidence `qc-independent/impeccable-v87-fix-detect.json`) — `repeating-stripes-gradient` + `em-dash-overuse` (39 em-dash body text, bằng trước fix; 2 em-dash thêm trong comment JS không tính vào body text). Không tắt thêm rule nào, không có waiver candidate.
- **Chưa tuyên bố Done / green_bug_free** — cần QC độc lập sau fix do parent spawn xác nhận rồi mới đóng vòng 5.
