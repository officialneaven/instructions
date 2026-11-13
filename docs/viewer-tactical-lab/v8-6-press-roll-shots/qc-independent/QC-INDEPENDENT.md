# QC ĐỘC LẬP — viewer v8.6 (vòng 4, vòng lặp cải thiện 24h)

- **File QC:** `~/workspace/your_files/tactical-lab-matchviewer-real-v8-6-press-roll.html`
- **md5 (đã kiểm trước khi đo):** `4a0629e3ed3677da390f2f29fe368a15` — đúng, 12.304.862 byte
- **File so sánh:** v8.5 `tactical-lab-matchviewer-real-v8-5-audit-fix.html`, md5 `5aded884715be38b7f8faab1c9ce49a4` — đúng
- **Ngày QC:** 2026-11-07 (giờ UTC+7, chạy trong ngày)
- **Phương pháp:** script Playwright do QC tự viết từ đầu (`qc-probe.mjs`, `qc-v86-measure.mjs`, `qc-fixups.mjs`, `qc-kpi-prog.mjs`, `qc-reduced.mjs`, `qc-v86-shots.mjs`, `qc-kpi-shot.mjs`, `qc-390-mapcard-press.mjs`, `qc-crash-probe.mjs`). Không dùng số đo, script hay JSON của bên build/sửa; chỉ dùng chúng làm gợi ý cần kiểm chứng. Không sửa file viewer.
- **Thư mục bằng chứng:** `~/workspace/your_files/v8-6-press-roll-shots/qc-independent/`

## VERDICT: ❌ FAIL — 1 finding CHẶN (F-R1, hồi quy v8.6, đã tái hiện độc lập)

Counter + selected của Maps drift +1 sau khi bấm card ở 900 và 1440 (2/2 vòng mỗi viewport, cả 2 bản đo), trong khi v8.5 đúng hết 3 vòng tương đương. Chi tiết ở §F-R1.

## 1. Kiểm md5 (trước và sau mọi thao tác)

| File | md5 | Kết quả |
|---|---|---|
| v8.6 (QC) | `4a0629e3…368a15` | đúng |
| v8.5 (so sánh) | `5aded884…ce49a4` | đúng |
| v8.2 | `b560dd0a…` | không đổi |
| v8.3 | `2a601c37…` | không đổi |
| v8.4 | `e04a099c…` | không đổi |

Không file cũ nào đổi sau mọi thao tác QC.

## 2. Code review độc lập (diff v8.5 → v8.6, tự diff bằng tay)

Diff toàn bộ `<style>` + từng `<script>` custom cho thấy v8.6 chỉ đổi đúng 4 chỗ, còn lại giống hệt v8.5:

- **CSS:** `button` thêm `transition:transform`, `:active` scale `.98 → 0.97`; `.kpi-card` thêm `transform` vào transition; thêm block `<style id="v86-press-roll">` (press/overshoot/roll/`✓`/font-weight 700).
- **JS v84:** `driveProgress84` gọi `__rollCount86`; nhãn tốc độ tối đa rút ngắn (full `…· TB 1.34 m/s · σ 1.45`, short `…· TB 1.34 · σ 1.45`).
- **JS v85:** `setMap85` gọi `__rollCount86` (roll counter).
- **JS mới:** `<script id="v86-press-roll">` (delegate click gắn `.v86-press` + `__rollCount86`).
- **`activate()`, `__syncMapCounter85()`, IO callback của Maps: giống hệt nhau từng byte ở 2 bản** (đã diff trực tiếp). Vậy drift KHÔNG đến từ logic map cũ — nó đến từ tương tác giữa press mới và scroll-snap/khóa cũ (§F-R1).

## 3. Thay đổi v8.6 — kết quả từng mục

### 3.1 F4-NB1 — nhãn "Tốc độ tối đa": ✅ PASS ở cả 3 viewport

| Viewport | Nhãn hiển thị | Kích thước | scrollH/clientH | scrollW/clientW | Cắt? |
|---|---|---|---|---|---|
| 1440 | short `Tốc độ tối đa · TB 1.34 · σ 1.45` (full `display:none`) | 67,5 × 48,6 | 49/49 | 68/68 | không |
| 900 | full `Tốc độ tối đa · TB 1.34 m/s · σ 1.45` (short `display:none`) | 399 × 16,2 | 16/16 | 399/399 | không |
| 390 | short `Tốc độ tối đa · TB 1.34 · σ 1.45` (full `display:none`) | 144 × 32,4 | 32/32 | 144/144 | không |

Giá trị `5.21 m/s` đúng ở cả 3 viewport. Mắt thấy ở 1440: nhãn short wrap thành 3 dòng trong cột hẹp (~68px), đọc được đủ, không bị cắt nửa như v8.5 — đạt tiêu chí đo (scrollHeight == clientHeight). Container query chuyển short/full đúng theo bề rộng rail.

### 3.2 Press 0.97 + overshoot (Lucian Buttons): ✅ PASS (giữ chuột thật)

| Mục | Giữ (scale) | Thả (+60ms) | Settled |
|---|---|---|---|
| Chip 1440 | **0.97** | 1.028, `v86Overshoot`, `v86-press` ✓ | 1.0 |
| Chip 900 | **0.97** | 0.97, `v86Overshoot`, `v86-press` ✓ | 1.0 |
| Chip 390 | **0.97** | 1.0, `v65ChipPop`, `v86-press` false (xem F-NB3) | 1.0 |
| KPI xg 1440 | **0.97** | 0.97, `v86Overshoot`, `v86-press` ✓ | — |
| KPI xg 900 | **0.97** | 0.97, `v86Overshoot`, `v86-press` ✓ | — |
| KPI xg 390 | **0.97** | 0.97, `v86Overshoot`, `v86-press` ✓ | — |
| Mapcard 1440 | **0.97** | 0.97, `v86Overshoot`, `v86-press` ✓ | 0.985 (`v65Rise`, xem ghi chú) |
| Mapcard 900 | **0.97** | 0.97, `v86Overshoot`, `v86-press` ✓ | 0.985 (`v65Rise`) |
| Mapcard 390 | **0.97** | 0.97, `v86Overshoot`, `v86-press` ✓ | 0.993 (`v65Rise`) |

Keyframe `v86Overshoot` đúng `.97 → 1.03 → 1`, 180ms (token `--motion-duration-fast`). Ghi chú: scale settled 0.985–0.993 + `anim=v65Rise` là animation enter của v65 bị kẹt giữa chừng dưới SwiftShader headless (frame đóng băng — bên build cũng từng đo rAF dừng ở 119); trên browser thật animation này chạy xong trong <1s. Không phải lỗi v8.6.

### 3.3 R-UIUX-73 (Charles Liu): ✅ PASS

- **(a) Trạng thái đọc được bằng màu + HÌNH DẠNG:**
  - `.overlaylist button.active`: font-weight **700** khi active, **400** khi inactive (đo ở cả 3 viewport: trước click 700 → sau click 400 vì nút đang active bị toggle off — quy tắc hoạt động đúng).
  - `.mapcard.selected .cardhead::before`: content **`"✓"`**, màu `rgb(0, 230, 138)` = accent `#00e68a` (đo ở cả 3 viewport; mắt thấy trong ảnh analysis 1440: `✓ Free space` rõ ràng).
- **(b) Không spinner:** 0 phần tử `.spinner`, 0 text chứa "spinner" ở cả 3 viewport.
- **(c) Roll count — counter Maps:**
  - ±1 tăng: `1/7 → 2/7` class `v86-roll-up` tại +0ms ✓; `2/7 → 3/7` roll-up ✓ (probe sạch 1440).
  - ±1 giảm: `3/7 → 2/7` class `v86-roll-down` ✓; `1/7 → 0/7` (tiến độ) roll-down ✓.
  - |đổi| > 1: `2/7 → 7/7` (|d|=5) hiện số mới luôn, KHÔNG có class roll ✓; `0/3 → 3/3` (|d|=3) không roll ✓.
  - Tiến độ "Đã xem x/3": `0/3 → 1/3` roll-up tại +0ms; `1/3 → 0/3` roll-down; `0/3 → 3/3` không roll (đo ở 1440 và 390, giống nhau).
  - Ngoại lệ nhỏ (F-NB4, không chặn): roll animation có thể vắng mặt ở lần đổi ±1 ĐẦU TIÊN sau khi tải nếu IO chưa kịp khởi tạo `__mapNum86` (gặp 1 lần ở 390: text vẫn đúng `2/7`, chỉ thiếu class roll). Text không bao giờ sai do việc này.
- **Bước 5 double-tap + bước 6 particle: VẮNG MẶT — ĐÚNG, không phải thiếu.** DOM/CSS không có double-tap/particle; comment trong block v8.6 nêu đủ lý do (không có feed/like target, xung đột seek/zoom; particle tùy chọn, nhiều màn hình chính). Xác nhận theo đúng brief.

## 4. Hồi quy v8.5 (390 / 900 / 1440 — đo đầy đủ, 0 pageerror/console-error)

| Hạng mục | 390 | 900 | 1440 |
|---|---|---|---|
| pageerror / console-error | 0 | 0 | 0 |
| Hero lúc tải | 0–0 / 21:11 | 0–0 / 21:11 | 0–0 / 21:11 |
| FT lúc tải | MU 1–0 ARS | MU 1–0 ARS | MU 1–0 ARS |
| MAIN mặc định | 3 event | 3 event | 3 event |
| FULL toggle | 50 → về 3 | 50 → về 3 | 50 → về 3 |
| Seek t=30 | 1–0 / 21:41 | 1–0 / 21:41 | 1–0 / 21:41 |
| FT sau seek | MU 1–0 ARS | MU 1–0 ARS | MU 1–0 ARS |
| Squad (mở tab Squads) | 22 dòng | 22 dòng | 22 dòng |
| GOL contrast | 4.83:1 (trắng #fff trên đỏ rgb(220,38,38)) | 4.83:1 | 4.83:1 |
| Topbar full-bleed | left 0, w 390 | left 0, w 900 | left 0, w 1440 |
| Tràn ngang | 0 (scrollW 390) | 0 (scrollW 900) | 0 (scrollW 1440) |
| Nhãn 3D bị cắt text | 0/22 | 0/22 | 0/22 |
| Motion C7 (seek qua bàn) | glow `v83-goal-glow-on` + count-up `v83-countup` trên `#v83-goal-glow` | như 390 | như 390 |
| Stripe sân (ảnh thật) | — | — | tương phản dải 1.72–1.81 (≥1.5 ✓), sân xanh lá, pixel (43,87,25)/(75,138,54) |
| Detail pane (Events tab, 1440) | — | — | `.ev-detail.open` 1112×72, display block, nằm gọn trong viewport |
| KPI mở rộng (tab Stats) | full-width 358px, extra 2 dòng, overflow 0 | span-2 đúng 426px (=205+16+205), extra 2 dòng, overflow 0 | span-2 (grid reflow 5 track → 489,6px), extra 2 dòng, overflow 0 |
| Container queries | short/full chuyển đúng; KPI grid reflow đúng | như 1440 | như 1440 |

**Reduced-motion (1440, `prefers-reduced-motion: reduce`):** seek qua bàn → hero vẫn 1–0/21:41 nhưng glow KHÔNG fire (`glowCls ""`, `animationName none`), count-up KHÔNG fire (`hero-num` trơn); giữ chip → scale **1** (không press scale), animation none. ✅ PASS.

## 5. F-R1 — TÁI HIỆN ĐỘC LẬP: ❌ CHẶN — HỒI QUY v8.6

Chuỗi tái hiện (y hệt brief, mỗi bản ≥2 vòng, ghi lock + scrollLeft ở +0ms/+100ms/settled +1500ms):
mở tab Analysis → bấm chuột thật card 4 (index 3, `scrollIntoView({behavior:'instant'})` + chờ 500ms + đọc lại tọa độ trước khi bấm — lưu ý: `scrollIntoView` mặc định bị CSS `scroll-behavior:smooth` của `#maps` làm trễ, bấm ngay tọa độ cũ sẽ trượt ra ngoài viewport 900; probe đầu của QC đã vấp đúng bẫy này và đã sửa) → JS-click card 1 (index 0) → JS-click card 2 (index 1).

### 5.1 v8.6 — 900 (2/2 vòng drift)

| Vòng 1 | +0ms | +100ms | settled +1500ms |
|---|---|---|---|
| Card 4 (chuột thật) | 4/7, sel 3, sl 808, lock (3,806) | **5/7, sel 4**, sl 806 | 4/7, sel 3, sl 804 (tự lành) |
| Card 1 (JS) | 1/7, sel 0, sl 4, lock (0,0) | **2/7, sel 1**, sl 0 | **2/7, sel 1**, sl 0 (KHÔNG lành) |
| Card 2 (JS) | 2/7, sel 1, sl 272, lock (1,268) | **3/7, sel 2**, sl 264 | **3/7, sel 2**, sl 268 (KHÔNG lành) |

Vòng 2 giống hệt (card 4: 4/7 → 5/7 ở +100ms → 4/7 settled; card 1: 1/7 → 2/7 vĩnh viễn; card 2: 2/7 → 3/7 vĩnh viễn).

### 5.2 v8.6 — 1440 (2/2 vòng drift)

| Vòng 1 | +0ms | +100ms | settled |
|---|---|---|---|
| Card 4 (chuột thật) | 4/7, sel 3, sl 654, lock (3,654) | 4/7, sel 3, sl 654 | 4/7, sel 3, sl 654 (không drift) |
| Card 1 (JS) | 1/7, sel 0, sl 4, lock (0,0) | **2/7, sel 1**, sl 2 | **2/7, sel 1**, sl 0 (KHÔNG lành) |
| Card 2 (JS) | **3/7, sel 2**, sl 272, lock (1,268) | **3/7, sel 2**, sl 270 | **3/7, sel 2**, sl 268 (KHÔNG lành) |

Vòng 2 giống hệt (card 1: 1/7 → 2/7 vĩnh viễn; card 2: 2/7 → 3/7 vĩnh viễn). Card 4 ở 1440 không drift vì geometry tie-break rơi đúng idx3 (4 card hiện đủ 1.0, lấy index thấp nhất).

### 5.3 v8.6 — 390 (2/2 vòng KHÔNG drift counter, nhưng cơ chế vẫn chạy ngầm)

scrollLeft vẫn lệch khỏi lock (+2..+4px: 808 vs 806, 4 vs 0, 272 vs 268) ở nhiều mốc đo, nhưng counter luôn đúng vì viewport 390 chỉ hiện đủ 1 card tại một thời điểm (clientW 324, card 252px) — geometry không có "card kề hiện đủ" để chọn nhầm. Cơ chế lỗi vẫn hiện diện, chỉ bị che bởi bề rộng hẹp.

### 5.4 v8.5 — đối chiếu CÙNG chuỗi, CÙNG điều kiện: ✅ đúng hết

- **900, vòng 1+2:** card 4: 4/7, sl 804, lock (3,804) ở cả 3 mốc; card 1: 1/7, sl 0, lock (0,0) ở cả 3 mốc; card 2: 2/7, sl 268, lock (1,268) ở cả 3 mốc. **scrollLeft == lockLeft tuyệt đối mọi lần đo.**
- **1440, vòng 1+2:** giống hệt 900 (card 4: sl 654 = lock 654; card 1: 0 = 0; card 2: 268 = 268). **0 drift trong 18/18 mốc đo.**

### 5.5 Cơ chế gây drift (đã kiểm chứng bằng số đo, không phải giả thuyết suông)

1. **v8.6 thêm press scale lên `.mapcard`:** `:active{transform:scale(0.97)}` + `transition:transform 180ms` + keyframe overshoot `.97 → 1.03 → 1` (class `.v86-press` gắn sau click).
2. **Scale làm lệch hình học của card đang bấm:** card 260px scale 0.97 → mép trái dịch ~3,9px. Chuỗi số đo:
   - Bấm chuột thật card 4 (900): `activate()` đọc rect lúc transition `:active → 1` đang chạy dở → target tính ra **806** thay vì điểm snap thật **804** → `lockLeft=806` (v8.5: `lockLeft=804` chính xác).
   - Bấm JS card 1/2: target tính đúng (`lockLeft=0/268`) nhưng **sau** `scrollTo`, class `.v86-press` (overshoot) làm scroll-snap tự chỉnh lại: `scrollLeft` đo được **4 thay vì 0**, **272 thay vì 268** (+4px ≈ 260×0,03/2).
3. **Khóa click dung sai <2px vỡ:** `|scrollLeft − lockLeft|` = 2–4 (≥2) → `__syncMapCounter85()` và IO bỏ qua khóa, chuyển sang hình học.
4. **Hình học chọn card KỀ:** card vừa bấm bị cắt 2–4px → tỉ lệ hiện ~0,985, trong khi card kề hiện đủ 1,0 → tie-break chọn card kề (số đo ratios: `[1, 1, 1, 0.131…]` → chọn idx1 thay vì idx0; `[0, 1, 1, 1, 0.131…]` → chọn idx2 thay vì idx1).
5. **Không tự lành (lỗi logic, không phải timing):** khi `scrollLeft` snap về đúng target, khóa lại giữ (`|0−0|<2`) → IO early-return chỉ gán `cur85 = lockIdx` mà **không gọi `setMap85()`** → counter/selected trên DOM kẹt ở giá trị drift vĩnh viễn. Đây là lý do card 1/2 không lành, trong khi card 4 ở 900 tự lành (tại settled `|804−806|=2` vẫn vỡ khóa → geometry chọn lại đúng idx3).
6. **Bằng chứng phụ từ probe roll sạch (1440):** mọi click chuột thật ±1 đều drift +1 ở +80ms rồi mới lành ở +780ms; click card cuối (idx6) settled ở **4/7, sel 3** trong khi phải là 7/7, sel 6 — không lành vì ở max-scroll card cuối không snap được về đầu, geometry tie-break rơi vào idx3.

Kết luận F-R1: **drift tái hiện 100% (2/2 vòng × 900/1440), là hồi quy v8.6** (v8.5: 0/18 mốc sai; v8.6: sai ở cả 2 viewport desktop). Nguyên nhân gốc là press scale/overshoot mới làm lệch rect + scroll-snap trong cửa sổ 180ms, cộng với khóa <2px và đường early-return của IO không đồng bộ lại DOM. Sửa gợi ý (không bắt buộc): loại press transform khỏi `.mapcard` (giữ overshoot cho button/chip/KPI), hoặc nới dung sai khóa, hoặc bắt IO gọi `setMap85(lockIdx)` khi khóa giữ thay vì return trơ.

## 6. Mắt thấy (ảnh do QC tự chụp, đã mở xem từng ảnh)

- **1440 load:** hero 0–0/21:11; sân xanh tươi, stripe đọc rõ; nhãn 3D đọc được (Rice, Mainoo, Rashford, Zubimendi, Calafiori, Fernandes, Amad, Šeško, Timber), không nhãn nào bị cắt nửa chữ; nhãn "Tốc độ tối đa · TB 1.34 · σ 1.45" wrap 3 dòng trong cột hẹp, đọc đủ, không cắt. 2 cầu thủ ở mép trên sân bị khuất nửa người (camera follow-ball chỉ hiện một phần sân — hành vi có từ trước, xem F-NB2).
- **1440 seek30:** hero 1–0/21:41, phase active chuyển sang "Tấn công có tổ chức"; nhãn Havertz/Eze chồng nhau (cầu thủ đứng sát nhau — xem F-NB5).
- **1440 analysis (BẰNG CHỨNG TRỰC QUAN CỦA F-R1):** toast dưới màn hình ghi `Ball path · Bóng engine 601 frame` (card vừa bấm) nhưng card được chọn (viền xanh + `✓`) lại là **Free space**, counter **3/7** — counter/selected lệch khỏi card đã bấm. Marker `✓` trên card selected thấy rõ, màu accent.
- **1440 KPI-expanded (tab Stats):** card SÚT mở rộng, viền glow xanh, hiện thêm 2 dòng (Bruno Fernandes · 21:30 xG 0.06; Šeško · 21:41 xG 0.15) + "— Thu lại"; layout sạch, không vỡ, không tràn.
- **390 load/seek30:** hero đúng (0–0/21:11 → 1–0/21:41); sân + stripe rõ; nhãn đọc được hết; không tràn ngang; thanh transport + legend đầy đủ.
- **390 analysis:** counter **2/7**, card **Ball path** được chọn + `✓`, toast khớp — counter/selected/toast đồng nhất (không drift ở 390, khớp số đo).
- **390 KPI-expanded (tab Stats):** card SÚT full-width, hiện đủ 2 dòng extra; xếp chồng sạch.

Lưu ý: ảnh `qc-v86-*-shots-kpi-expanded.png` (chụp ở tab Match) không hiện KPI mở rộng vì KPI grid ẩn ở tab Match — đã chụp lại đúng bằng `qc-v86-*-shots-kpi-expanded-stats.png` (tab Stats mở).

## 7. Findings

| ID | Mức | Nội dung | Bằng chứng |
|---|---|---|---|
| **F-R1** | **CHẶN** | Counter + selected Maps drift +1 sau khi bấm card (900/1440), không tự lành ở đường JS/keyboard và ở card cuối; hồi quy v8.6 | §5: v8.6 sai 2/2 vòng × 900/1440; v8.5 đúng 18/18 mốc; ảnh analysis 1440 (toast Ball path vs selected Free space, counter 3/7) |
| F-NB2 | Không chặn (có từ trước) | 14/22 nhãn 3D nằm ngoài rect `#stage` lúc tải ở 1440 (chỉ 8 nhãn trong khung: Mainoo, Fernandes, Rashford, Amad, Šeško, Calafiori, Zubimendi, Rice); bị `overflow:hidden` cắt khỏi hiển thị. 0 nhãn bị cắt chữ (tiêu chí "0 nhãn cắt" vẫn đạt). Cần ba quyết: follow-cam cố tình chỉ hiện quanh bóng, hay là lỗi framing? Code định vị nhãn giống hệt v8.5 (không phải hồi quy v8.6) | `qc-fixups-v86-1440.json` → LABELS (n=22, clipped=[], outsideStage=14) + ảnh load 1440 |
| F-NB3 | Không chặn | Overshoot chip ở 390 không quan sát được ở +60ms (node chip bị thay bởi re-render sau khi lọc, `hasPress` false, `v65ChipPop` chạy); press-giữ 0.97 vẫn đo được; overshoot chip đã xác nhận ở 900/1440, overshoot KPI/mapcard xác nhận ở cả 3 viewport | `qc-v86-390-full.json` → F_press.chip |
| F-NB4 | Không chặn (nhỏ) | Roll animation có thể vắng ở lần đổi ±1 đầu tiên sau tải nếu IO chưa khởi tạo `__mapNum86` (gặp 1 lần ở 390); text counter luôn đúng | `qc-v86-390-full.json` → G_analysis.roll |
| F-NB5 | Không chặn (có từ trước) | Nhãn Havertz/Eze chồng nhau khi cầu thủ đứng sát (ảnh seek30 1440 + 390) | Ảnh `qc-v86-1440-shots-seek30.png`, `qc-v86-390-shots-seek30.png` |

Không có finding nào khác. Toàn bộ hạng mục hồi quy còn lại PASS (xem §4).

## 8. Hạn chế môi trường đo (ghi nhận, không ảnh hưởng verdict)

- VM 8GB RAM, nhiều agent chạy Chromium song song → renderer thỉnh thoảng chết (`Target closed`) và screenshot treo ở "waiting for fonts" (do `/dev/shm` 794MB + SwiftShader). Đã khắc phục bằng `--disable-dev-shm-usage`, tách đo và chụp ảnh thành browser riêng, chụp ảnh với animations đóng băng; mọi section đều đo lại tới khi có số.
- Frame SwiftShader có lúc đóng băng (animation enter v65Rise kẹt ở scale 0.985) — chỉ ảnh hưởng số đo settled của animation, không ảnh hưởng logic drift (v8.5 chạy cùng điều kiện không drift).
- Lần probe FR1 đầu của QC tự vấp bẫy `scrollIntoView` smooth (bấm trượt ngoài viewport 900) — đã phát hiện qua lock `(None,None)`, sửa probe (behavior `'instant'` + đọc lại tọa độ) rồi chạy lại toàn bộ; số liệu trong báo cáo này là từ probe đã sửa.

## 9. File bằng chứng (thư mục `qc-independent/`)

- Báo cáo này: `QC-INDEPENDENT.md`
- Script QC tự viết: `qc-probe.mjs`, `qc-v86-measure.mjs` (+ bản `qc-v86.mjs` gốc), `qc-fixups.mjs`, `qc-kpi-prog.mjs`, `qc-reduced.mjs`, `qc-v86-shots.mjs`, `qc-kpi-shot.mjs`, `qc-390-mapcard-press.mjs`, `qc-crash-probe.mjs`
- Code diff tham chiếu: `v86-block.css` (trích block `<style id="v86-press-roll">`)
- JSON số đo: `qc-v86-1440-full.json`, `qc-v86-900-full.json`, `qc-v86-390-full.json`, `qc-v86-1440-reduced-full.json`, `qc-v86-900-fr1.json`, `qc-v86-1440-fr1.json`, `qc-v86-390-fr1.json`, `qc-v85-900-fr1.json`, `qc-v85-1440-fr1.json`, `qc-fixups-v86-1440.json`, `qc-kpi-prog-v86-1440.json`, `qc-kpi-prog-v86-900.json`, `qc-kpi-prog-v86-390.json`, `qc-reduced-1440.json`, `qc-390-mapcard-press.json`, `qc-v86-1440-shots.json`, `qc-v86-390-shots.json`, `probe-1440.log`
- Ảnh: `qc-v86-1440-shots-{load,seek30,analysis,kpi-expanded,kpi-expanded-stats}.png`, `qc-v86-390-shots-{load,seek30,analysis,kpi-expanded,kpi-expanded-stats}.png`, `qc-v86-1440-full-load.png`
