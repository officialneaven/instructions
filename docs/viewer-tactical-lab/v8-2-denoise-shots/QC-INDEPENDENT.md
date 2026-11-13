# QC ĐỘC LẬP — Tactical Lab Match Viewer v8.2 (Denoise state progress)

- **File QC:** `/home/hatch/workspace/your_files/tactical-lab-matchviewer-real-v8-2-denoise.html`
- **md5 đo được:** `e34861ed09f2f7f4ae574dd12726c3e0` — **khớp** expected. (Đo bằng `md5sum`, không tin lời builder.)
- **Nguồn v8.1:** `/home/hatch/workspace/your_files/tactical-lab-matchviewer-real-v8-1-qc-fix.html`, md5 `6bc9fc948e6be57c8b583e91c8f8cb3f` — **khớp**, không sửa (chỉ đọc + chạy parity probe).
- **QC agent:** độc lập, không build file này. Probe Playwright tự viết (không dùng script/số của builder): `qc-indep/probe-qc-indep.mjs`, `probe2-`…`probe7-`, `discover.mjs` (kèm log chạy `probe*-run.log`).
- **Ngày QC:** 2026-11-06 (giờ UTC ~08:05–09:00; giờ VN ~15:05–16:00).
- **Trạng thái file:** ☐ Not done — chưa `green_bug_free`.

## VERDICT: ❌ FAIL — 1 blocking finding (F1: goal tick sai vị trí)

Mọi mục khác PASS. Lỗi chặn duy nhất là **chấm đỏ goal tick render ở vị trí 3 giờ (25% vòng) thay vì 50%/đáy vòng (6 giờ)** như note builder khẳng định ("đáy vòng") và như task yêu cầu ("goal tick must sit at 50% of the ring"). Đã xác minh bằng 2 phương pháp độc lập (hình học client rect + phân tích pixel ảnh zoom). Nguyên nhân gốc đã xác định (xem F1), sửa 1 dòng là xong — nhưng theo luật QC, con không sửa file; cần builder sửa + build lại + re-QC hẹp phần ring.

---

## F1. Progress ring quanh nút play — ❌ FAIL (1 blocking)

| Kiểm tra | Kết quả đo (của con, không phải builder) | Đạt? |
|---|---|---|
| Hiện ở 900/1440, ẩn ở 390 | 900/1440: `display:block`, 52×52px. 390: `display:none`, 0×0 | ✅ |
| Gradient mint→emerald | stop1 `rgb(0,230,138)` (#00e68a mint), stop2 `rgb(16,185,129)` (#10b981 emerald) | ✅ |
| dashoffset = t/60 | circ 150.80. t=0.8 → 149.04; t=1.2 → 147.78 (= 150.8·(1−1.2/60) chính xác); t=30.0 → **75.40 = circ/2 chính xác**; t=30.2 → 74.9 | ✅ |
| Ring tiến theo playback | Đang play: t 1.0→1.2, dashoffset 148.53→147.78 (giảm = tiến) | ✅ |
| Mắt thấy ring | Ảnh `qc4-1440-transport-seek30.png`: vòng mint quanh nút play thấy rõ; ảnh zoom `qc5-reduce-ring-zoom.png`: cung mint phủ nửa trên vòng | ✅ |
| **Goal tick ở 50% / đáy vòng** | **KHÔNG. Tick đỏ render ở 3 giờ (hướng đông), tức 25% đường tiến, không phải 50%/đáy (6 giờ)** | ❌ **BLOCKING** |

### F1 — Bằng chứng goal tick sai vị trí (đo 2 cách)

**Cách 1 — hình học client rect (paused, t=30.0, 1440):**
- Ring center: (183, 1370.5). Goal dot center: (207, 1370.5). Offset: **dx=+24, dy=0, góc 0° (đông / 3 giờ), khoảng cách 24 = đúng bán kính**.
- SVG attrs: `goalCx=26, goalCy=50` (đáy trong hệ tọa độ SVG), `progCx=26, progCy=26, r=24`; ring `transform: matrix(0,-1,1,0,-26,-26)` = **rotate(-90°)**.
- Vị trí kỳ vọng nếu đúng đáy: dot center phải là (183, 1394.5) (dy=+24). Đo được dy=0.

**Cách 2 — phân tích pixel ảnh zoom `qc5-reduce-ring-zoom.png` (clip 112×112, tâm vòng (56,56)):**
- 16 pixel đỏ (màu goal `rgb(220,38,38)`), tâm cụm (79.5, 55.5) — hướng đông, cách tâm 23.5px. Vị trí đáy kỳ vọng (56, 80): lệch (+23.5, −24.5).
- Cung tiến 50% bắt đầu từ đỉnh, đi chiều kim đồng hồ qua đông, kết thúc ở đáy. Tick ở đông = **25% đường tiến — nằm giữa cung đã tô, không phải cuối cung**.

**Nguyên nhân gốc:** chấm goal là con của SVG đã bị CSS `rotate(-90deg)` (để cung tiến bắt đầu từ đỉnh). Code tính góc trong hệ SVG chưa xoay: `ang = -π/2 + gr·2π` với gr=0.5 → `+π/2` → đáy trong hệ SVG → sau rotate −90° thành hướng đông trên màn hình. Muốn render ở đáy thì phải bù rotation: `ang = gr·2π` (gr=0.5 → π → tây trong SVG → xoay thành nam/đáy trên màn hình), hoặc đặt dot ngoài SVG đã xoay. Note builder (§2/D1 và §5) ghi "đáy vòng" và code comment ghi "bottom of ring" — ý đồ đúng, implement lệch 90°.

**Ảnh hưởng thực tế:** người đọc vòng sẽ hiểu bàn thắng xảy ra ở 25% cửa sổ (~15s, 21:26) thay vì 50% (30s, 21:41). Tick vẫn đỏ, vẫn nằm trên vòng, vẫn đúng bán kính — chỉ sai góc.

---

## F2. State pill `#v65-state` — ✅ PASS

Đo ở cả 3 viewport + 2 chế độ motion (reduce / no-preference). Pill là `::before` dot, không có element con.

| State | Text/class | Màu chữ / nền đo được | Dot đo được | Đạt? |
|---|---|---|---|---|
| PLAYING | `PLAYING` / `playing` | mint `rgb(0,230,138)`, nền mint 12% | mint, **`v82StatusPulse` 2s infinite** (no-reduce, đo đồng bộ) | ✅ |
| PAUSED | `PAUSED` / `paused` | muted `rgb(154,160,168)`, nền muted 10% | muted, đứng yên (`animation:none`) | ✅ |
| SEEKING | `SEEKING` / `seeking` | amber `rgb(245,158,11)`, nền amber 14% | **spinner: nền transparent, viền amber 2px, border-top transparent, `v82Spin` 0.8s linear infinite** (no-reduce, đo đồng bộ ngay sau dispatch seek 30 và seek 10) | ✅ |
| GOAL (t=30) | `GOAL` / `goal` | chữ đen trên nền mint `rgb(0,230,138)` | trắng `rgb(255,255,255)`, đứng yên | ✅ |

- Đúng state đúng lúc: play → PLAYING; click pause → PAUSED; dispatch seek → SEEKING (bắt được 6/6 lần ở probe 1, đọc +80ms, cả 3 viewport, seek 30 và 45); paused seek 30 chờ ổn định → GOAL (1440 + 390).
- Mắt thấy: ảnh `qc4-1440-transport-seek30.png` — pill GOAL mint + dot trắng đọc rõ cạnh nút play; ảnh `qc9-1440-veobar.png` — pill PLAYING mint + dot.
- Lưu ý N1 (không chặn): dưới `prefers-reduced-motion: reduce`, màu dot chậm theo class tối đa ~0.9s sau click (mẫu 300/600ms vẫn mint, từ ~900ms mới muted đúng); settled state luôn đúng ở cả 2 chế độ. Trên máy thật (tick 60fps) độ trễ này tối đa 1–2 frame. Một lần đọc đồng bộ ngay sau seek 45 cho PAUSED thay vì SEEKING (race thứ tự listener trong cùng 1 task; tick tiếp theo hiện SEEKING — bắt được 6/6 ở probe 1).

## F3. Phase bar live + nhãn staged — ✅ PASS

- **Đúng 1 `.phase-seg.active`:** lúc tải `['progression']`, `frameAt(t)=2` khớp; sau paused seek 30 `['organised_attack']`, `frameAt(30)=1` khớp (đo độc lập từ `DATA.frames`: frame t=30.0 code 1; frames 29.0–30.1 code 1, từ 30.2 code 0).
- **Nhãn staged lúc tải (cả 3 size):** `ĐANG XEM · Triển khai lên bóng · 1% cửa sổ · 50 frame` ✅ (progression, 50 frame).
- **Nhãn sau paused seek 30 (1440 + 390):** `ĐANG XEM · Tấn công có tổ chức · 50% cửa sổ · 250 frame` — **khớp từng ký tự** với yêu cầu ✅.
- **Mobile 390:** chỉ đoạn đang xem hiển thị (`display:block`, 2 đoạn còn lại `display:none`) ✅; 900/1440 đủ 3 đoạn ✅.
- Mắt thấy: `qc-1440-phasebar-seek30.png` (đoạn active viền mint + dot góc phải + fill xanh), `qc-390-phasebar-seek30.png` (1 đoạn duy nhất), `qc2-1440-paused-seek30.png` (đoạn giữa active + nhãn đúng + `PHASE OF PLAY 02/03`).
- Lưu ý về drift (không phải lỗi file): khi seek trong lúc đang play, tick headless chậm (~0.1s t / ~1s tường) làm t trôi tới 30.2 → phase thành `attacking_transition`, nhãn `52% · 301 frame`, clock 21:42. Paused seek cho đúng giá trị yêu cầu. V8.1 parity probe cho cùng hành vi (clock 21:41 khi paused seek) — đây là artifact môi trường đo, không phải regression.
- Không có trạng thái "done"/checked ở phase nào (`hasDoneMark=false` cả 3 đoạn; CSS ghi rõ cố tình không có `.done`) ✅. Nhãn không đánh số bước giả ✅. Số % trong nhãn là % cửa sổ đã trôi (`t/60`), đúng như chuỗi yêu cầu.

## F4. Veo markers played/unplayed — ✅ PASS (cơ chế), với lưu ý N3

- Tổng 50 markers. Past (`is-past`, opacity 1) / future (opacity 0.4):
  - t=30.0 paused: **28 past** (cả 1440 và 390) ✅. t=30.2: 30 past — đúng DATA (8 event ở t_rel=30, thêm 2 event ở 30.1).
  - Lúc tải: 1 past ở 390 (t=0.6), 3 past ở 900/1440 (t=0.8) — phụ thuộc t, đúng cơ chế.
  - Future opacity đo được: `0.4` (mẫu 3 marker đầu + tập hợp toàn bộ `{'0.4','1'}` — giá trị `1` duy nhất là marker goal, luôn 1 theo thiết kế).
  - Goal marker: index 22, t_rel=30, class `veo-marker goal is-past`, opacity 1 ✅.
- Mắt thấy (mobile 390, strip có chiều rộng thật): `qc9-390-veobar.png` — track marker trải dài, marker đã qua sáng, marker tương lai mờ, marker đỏ ở giữa kèm nhãn `21:41 · GOAL` ✅.
- **N3 (không chặn, có từ v8.1):** ở desktop 1440, container `.veo-center` của strip này co về **width 0** (`.veo-slider-wrap` w=0, `#veoMarkers` w=0) nên 50 marker chồng lên nhau tại x≈1107 (center gap median 0). Ở 390 strip rộng 322px và marker trải đúng. Đo parity v8.1 cho kết quả y hệt (container w=0, gap median 0) → **không phải regression của v8.2**, nhưng strip marker trên desktop thực chất không đọc được bằng mắt — chỉ cơ chế class/opacity (cái F4 yêu cầu) là đúng.

## Regression (từ v8.1) — ✅ PASS toàn bộ, trừ 1 mục không tái hiện được (N4)

| Mục | Đo được | Đạt? |
|---|---|---|
| pageerror 390/900/1440 | **0** ở mọi probe (kèm 0 console-error thu được) | ✅ |
| MAIN / FULL | MAIN **3 rows**, FULL **50 rows** (nút `Xem đủ timeline (50)` ↔ `Thu gọn: MAIN (3)`; rail `3 EVENTS · MAIN` ↔ `50 EVENTS · FULL`) | ✅ |
| Seek 30 → clock/score | Paused seek: clock **21:41**, score **1 – 0** (cả 3 size; parity v8.1 cũng 21:41) | ✅ |
| Squad | `22 PLAYERS SHOWN` + **22 Tabulator rows visible** (Lammens GK, Mazraoui D, de Ligt DC đầu bảng) | ✅ |
| GOL pill contrast | Trắng `rgb(255,255,255)` trên đỏ `rgb(220,38,38)` = **4.83:1** (≥4.5) | ✅ |
| FT score | `MU 1 – 0 ARS` lúc tải VÀ sau seek, cả 3 size | ✅ |
| Topbar full-bleed | x=0, w=viewport (390/900/1440) | ✅ |
| Horizontal overflow | `scrollWidth == innerWidth`, `hOverflow=false`, cả 3 size | ✅ |
| Phase counts | **301/250/50** — khớp 3 nguồn: `DATA.phase_counts`, đếm thô `DATA.frames` theo code {0:301, 1:250, 2:50}, chữ trong UI (FT summary + nhãn đoạn) | ✅ |
| Frames/events | 601 frames, 50 events, goal t_rel=30.0 (Benjamin Šeško header) | ✅ |
| Marker gap 12px | **KHÔNG TÁI HIỆN ĐƯỢC** (xem N4) | ⚠️ N4 |

### N4 — "Marker gap 12px" không đo được ở v8.2 lẫn v8.1
Markers đặt tuyệt đối theo thời gian (`left: 0%…97.17%`, 32 vị trí khác nhau), không có CSS `gap` (container `gap: normal`, `display: block`). Khoảng cách giữa các marker thay đổi theo mật độ event (median center-gap 0 ở 1440 do strip co width 0; ở 390 strip 322px/50 marker ≈ 6.4px trung bình). Chiều rộng marker đo được: 8px thường, **12px goal** (12.8 đo cả viền) — có thể "12px" trong QC cũ thực ra là **rộng marker goal**, không phải gap. Vì v8.2 == v8.1 ở mọi số đo này nên **không phải regression**; chỉ là nhãn kiểm tra không có cơ sở đo — ghi lại để lần sau sửa checklist, không chặn.

## Honesty — đối chiếu note builder (DENOISE-NOTE.md)

| Claim trong note | Kết quả QC độc lập |
|---|---|
| Ring "chấm đỏ ở đáy vòng (50%)" | ❌ **SAI — render ở 3 giờ (25%)**. Xem F1. |
| Pill PAUSED lúc tải (probe-v82.json, cả 3 size) | ⚠️ Không tái hiện: con đo **PLAYING lúc tải** (autoplay, t≈0.6–0.8 sau 1.5s) ở cả 3 size. V8.1 parity cũng autoplay (t=0.7, playing). Builder có lẽ đã pause trước khi đo. Không phải lỗi file. |
| Markers past lúc tải = 1 (cả 3 size) | ⚠️ Phụ thuộc t: 1 ở 390 (t=0.6), 3 ở 900/1440 (t=0.8). Không phải lỗi. |
| Seek 30 → clock 21:41 | ✅ Đúng khi paused seek. Khi seek lúc đang play, headless drift cho 21:42 (artifact môi trường; v8.1 y hệt). |
| Nhãn staged lúc tải / sau seek 30 | ✅ Khớp từng ký tự (cả 2 mốc, cả 3 size lúc tải, 1440+390 sau seek). |
| Phase active lúc tải progression / sau seek organised_attack | ✅ Khớp (khi t đúng 30.0). |
| Markers past 1 / 28 | ✅ Khớp khi t đúng (28 ở t=30.0). |
| Phase counts 301/250/50, không phase "done" | ✅ Khớp cả 3 nguồn; không có done/✓. |
| GOL 4.83:1, FT 1:0, topbar full-bleed, 0 pageerror | ✅ Khớp toàn bộ. |
| Mobile: ring ẩn, phase bar 1 đoạn | ✅ Khớp. |

## Findings

### Blocking
- **F1 — Goal tick sai góc 90°:** tick đỏ render ở 3 giờ (25% vòng) thay vì đáy vòng (50%). Bằng chứng: client rect (ring center (183,1370.5), dot (207,1370.5), offset (+24,0)); pixel zoom (cụm đỏ tâm (79.5,55.5) vs tâm vòng (56,56)); SVG `goalCy=50` + CSS `rotate(-90deg)` trên `.v82-ring`. Sửa gợi ý: bỏ số hạng `−π/2` trong công thức góc (`ang = gr·2π`) hoặc đặt dot ngoài SVG đã xoay. Cần build lại + re-QC hẹp phần ring (tick ở đáy + dashoffset + regression spot-check).

### Non-blocking
- **N1 — Dot pill chậm theo class dưới reduced-motion:** tối đa ~0.9s sau đổi state trong môi trường headless chậm; settled state luôn đúng. Không chặn.
- **N2 — Phase bar: 3 box rộng bằng nhau (410.7px ở 1440) trong khi nhãn ghi tỉ trọng 50%/42%/8%.** Các fill bar mỏng bên trong nhìn roughly theo tỉ trọng; chữ thì đúng. Kế thừa y hệt từ v8.1 (đo parity: 410.7px cả 3 đoạn) — là lựa chọn thiết kế cũ, không phải lỗi v8.2. Ghi chú để ba biết, không chặn.
- **N3 — Strip marker `#veoMarkers` co width 0 ở desktop 1440** (marker chồng nhau), trong khi ở 390 rộng 322px và trải đúng. Có từ v8.1 (parity y hệt). Cơ chế F4 (class/opacity) vẫn đúng. Không chặn vòng này, nhưng desktop không đọc được strip này bằng mắt.
- **N4 — "Marker gap 12px" không tái hiện được** ở cả 2 version (xem bảng regression). Không chặn (parity giữ).
- **N5 — Pre-existing ngoài vòng này (đã thấy trong ảnh, không đo thêm):** nhãn cầu thủ 3D cắt nửa ở mép trên sân mobile lúc mở đầu (`Tzolis`…); các label cầu thủ chồng nhau giữa sân (Šeško/Mainoo/Fernandes/Havertz); sân 3D còn xanh nhạt. Builder đã ghi các mục này trong note §6–7; con xác nhận vẫn còn, không tính vào verdict v8.2.

## Limits của lần QC này
- Headless Chromium (SwiftShader, `chromium_headless_shell`): render ~1fps → playback t chỉ tiến ~0.1s / ~1s tường; mọi đo "đang play" đều drift (đã khắc phục bằng paused seek + đối chiếu parity v8.1, hành vi giống hệt).
- Click/seek bằng JS dispatch (click chuột thật hay timeout trên trang này dưới SwiftShader — đúng như note builder); không chứng minh được hành vi click thật.
- Safe-area / notch máy thật không chứng minh được headless — vẫn cần ba kiểm trên Oppo Find N5.
- 3 lần chụp screenshot timeout (25–30s) do renderer chậm (`qc2-390-paused-seek30`, `qc5-noreduce-ring-zoom`, `qc6-ring-zoom-dsf2`) — đủ ảnh khác để kết luận; ảnh ring zoom bản reduce + phân tích pixel + hình học client rect đã đủ cho F1.
- Playwright trong build này: truyền function dạng string cho `page.evaluate` trả về `undefined` — probe đã chuyển sang dạng IIFE-expression string; không ảnh hưởng kết quả đo.

## Evidence (thư mục `v8-2-denoise-shots/qc-indep/`)
- Raw JSON (số đo của con): `qc-indep.json` (probe 1: 3 viewport, load/pause/play/seek/toggle), `qc-indep-2.json` (paused seek 30, dot không reduce, toggle/squad, parity v8.1), `qc-indep-3.json` (dot series theo thời gian, SEEKING poll, toggle/squad lần 2), `qc-indep-4.json` (pill sequence, toggle đúng nút, squad 22 rows, ring state), `qc-indep-5.json` (đọc đồng bộ SEEKING spinner + ring zoom), `qc-indep-6.json` (hình học goal tick), `qc-indep-7.json` (marker gap v8.2 vs v8.1).
- Probe scripts + log: `probe-qc-indep.mjs`, `probe2-qc-indep.mjs`, `probe3-qc-indep.mjs`, `probe4-qc-indep.mjs`, `probe5-qc-indep.mjs`, `probe6-qc-indep.mjs`, `probe7-qc-indep.mjs`, `discover.mjs`, `probe*-run.log`. (Script chạy từ `~/tools/pw/qc-v82-indep*.mjs` vì Playwright resolve theo vị trí script.)
- Screenshots đã tự mở và xem: `qc-1440-viewport-load.png`, `qc-1440-viewport-seek30.png`, `qc-900-viewport-seek30.png`, `qc-390-viewport-load.png`, `qc-390-viewport-seek30.png`, `qc-1440-phasebar-seek30.png`, `qc-390-phasebar-seek30.png`, `qc2-1440-paused-seek30.png`, `qc4-1440-transport-seek30.png`, `qc5-reduce-ring-zoom.png`, `qc9-390-veobar.png`, `qc9-1440-veobar.png`.
- Những gì con thấy bằng mắt: ring mint quanh nút play + pill GOAL trắng/dot trắng (qc4); nhãn staged đúng từng chữ ở t=30 (qc2); phase bar 1 đoạn duy nhất ở 390 (qc-390-phasebar); marker strip mobile trải dài với marker đỏ ở giữa + nhãn `21:41 · GOAL` (qc9-390); topbar full-bleed, không tràn ngang ở cả 3 size.

---

# RE-QC — one-line ring fix (F1) — 2026-11-06 (giờ VN ~16:20; UTC ~09:20)

- **QC agent:** độc lập, khác người build file này. Probe Playwright tự viết mới hoàn toàn (không dùng script/số của builder, không dùng lại script probe của lần QC trước): `qc-indep/reqc-v82-ring.mjs`, `reqc-v82-b.mjs`, `reqc-v82-squad.mjs`, `reqc-v82-squad2.mjs` (chạy từ `~/tools/pw/`), log `reqc-run.log`, `reqc-b-run.log`, raw JSON `reqc-v82.json`, `reqc-v82-b.json`, `reqc-squad.json`.
- **File QC:** `/home/hatch/workspace/your_files/tactical-lab-matchviewer-real-v8-2-denoise.html` — md5 đo được `b560dd0a37210375072676410f46b3da` — **khớp** expected trong task. Nguồn v8.1 không sửa (md5 `6bc9fc948e6be57c8b583e91c8f8cb3f` đã verify lại trước khi chạy probe).
- **Phạm vi:** chỉ re-QC hẹp phần fix F1 + spot regression theo task. Không redo full suite. Không sửa file viewer.

## VERDICT RE-QC: ✅ PASS — F1 đã sửa đúng, không finding chặn mới, spot regression sạch

## 1. Code fix — ✅ đúng như builder claim

- Dòng fix có mặt (dòng 62539): `var ang = gr * 2 * Math.PI;` kèm comment giải thích đúng cơ chế (SVG xoay −90° nên góc không được cộng `−π/2`; gr=0.5 → tây trong hệ SVG → đáy sau khi xoay).
- Công thức cũ đã biến mất: `grep -c "Math.PI/2 + gr"` = **0** trong toàn file.
- CSS `.v82-ring` vẫn `transform: translate(-50%,-50%) rotate(-90deg)` (dòng 502) — không đổi, đúng như kỳ vọng (fix ở phía góc, không đụng CSS).
- **Giới hạn xác minh "không đổi gì khác":** build cũ (md5 `e34861ed…`) không còn giữ dưới dạng file riêng nên **không diff toàn file được**. Cái con xác minh được: dòng góc + comment là đúng claim, và mọi số đo spot regression dưới đây khớp giá trị lần QC trước — không có dấu hiệu đổi khác ngoài fix. Nếu cần chắc chắn tuyệt đối thì phải diff với bản build cũ (hiện không có).

## 2. Goal tick — ✅ PASS (đáy vòng, 90°, cả 1440 và 900)

Đo bằng client rect trong cùng một snapshot (paused seek t=30.0), đo lặp 2 lần (trước và sau khi scroll ring vào giữa viewport — số tương đối giống hệt):

| Viewport | Ring center | Goal dot center | Offset (dx, dy) | Góc | Khoảng cách |
|---|---|---|---|---|---|
| 1440 | (183, 1370.5) | (183, 1394.5) | (0, +24) | **90° (thẳng xuống / đáy)** | 24 = bán kính |
| 900 | (103, 1425.38) | (103, 1449.38) | (0, +23.99) | **90° (thẳng xuống / đáy)** | 23.99 ≈ bán kính |
| 390 | ring `display:none` (thiết kế ≤560px) | — | — | — | SVG attrs vẫn đúng (xem dưới) |

- Trước fix (lần QC trước): dot (207, 1370.5), offset (+24, 0), góc 0° (3 giờ). Nay: (0, +24), 90° — **đảo đúng 90° về đáy**.
- SVG attrs: `goalCx=2, goalCy=26.000000000000004` (tâm c=26, r=24 → tây trong hệ SVG) + ring `transform: matrix(0,-1,1,0,-26,-26)` (= rotate −90°) → đáy trên màn hình. Khớp lý thuyết fix.
- **Mắt thấy** (ảnh của con, đã tự mở xem): `reqc-1440-transport-seek30.png` và `reqc-1440-ring-zoom.png` — chấm đỏ nằm ở **đáy vòng**, đúng cuối cung mint 50%, cạnh pill GOAL; `reqc-900-transport-seek30.png` — chấm đỏ đáy vòng, pill GOAL, chip 21:15/21:30. `reqc-1440-viewport-seek30.png` — toàn trang đúng trạng thái seek 30 (MU 1–0, 21:41).
- Lưu ý đo lường (không phải lỗi file): `elementFromPoint` tại 4 điểm chính **không dùng được** — `.v82-ring` có `pointer-events:none` nên hit-test xuyên qua SVG và trả về container `transport` ở cả 4 điểm. Bằng chứng là hình học client rect + SVG attrs + ảnh, không phải elementFromPoint.
- Lưu ý nhỏ: tâm vòng tuyệt đối dịch y giữa lúc tải (cy=1307.5) và sau seek 30 (cy=1370.5) ở 1440 (layout settle); số tương đối dot-vs-ring trong cùng snapshot không bị ảnh hưởng.

## 3. Ring progress — ✅ PASS

- `circ = 150.796` (dasharray `150.79644737231007`); t=30.0 → `dashoffset = 75.39822368615503` = **đúng circ/2** (khớp chính xác tới 0.001).
- t≈0.7–0.9 lúc tải → dashoffset ≈149.04/148.53, đúng công thức `circ·(1−t/60)`.
- Ring `display:block`, 52×52px ở 900 và 1440; `display:none`, 0×0 ở 390. ✅ như lần trước.

## 4. Spot regression — ✅ PASS toàn bộ (không breakage)

| Mục | Đo được (của con) | Đạt? |
|---|---|---|
| pageerror / console-error | **0** ở cả 3 viewport, cả 2 probe chính (errors array chỉ chứa lỗi chụp ảnh của probe, xem §5) | ✅ |
| MAIN / FULL | MAIN: toggle `Xem đủ timeline (50)`, rail `3 EVENTS · MAIN`, **3 rows**; FULL: toggle `Thu gọn: MAIN (3)`, rail `50 EVENTS · FULL`, **50 rows**; bấm lại về MAIN 3 rows | ✅ |
| Seek 30 (paused) | clock **21:41**, score **1 – 0**, t=30.0 đúng, cả 3 size | ✅ |
| FT score | `MU 1 – 0 ARS` lúc tải VÀ sau seek, cả 3 size | ✅ |
| Pill ở t=30 | **GOAL** / class `goal` (lúc tải PLAYING, sau pause PAUSED) | ✅ |
| Step label t=30 | `ĐANG XEM · Tấn công có tổ chức · 50% cửa sổ · 250 frame` — **khớp từng ký tự**, cả 3 size | ✅ |
| Step label lúc tải | 1440/900: `ĐANG XEM · Triển khai lên bóng · 1% cửa sổ · 50 frame`; 390: `… · 2% cửa sổ · 50 frame` ở t=0.933 — đúng toán (round(0.933/60·100)=2), lệch % chỉ do thời điểm đo | ✅ |
| Phase active t=30 | `['organised_attack']`, lúc tải `['progression']` | ✅ |
| GOL contrast | trắng `rgb(255,255,255)` trên đỏ `rgb(220,38,38)` = **4.83:1** | ✅ |
| Squad | `22 PLAYERS SHOWN`; sau khi bấm tab Squads: **22 `.tabulator-row`, 22 visible**, row đầu Lammens GK (xem §5 về lần đếm 0) | ✅ |
| Horizontal overflow | `scrollWidth == innerWidth`, `hOverflow=false`, cả 3 size | ✅ |

## 5. Ghi chú trung thực về probe (không phải lỗi file)

- **Probe 1 — lỗi chụp ảnh của con:** clip transport/zoom ở 1440/900 fail "Clipped area is either empty or outside the resulting image" vì ring nằm dưới fold (y≈1370 > viewport 900) mà con clip theo tọa độ page. Đã chụp lại sau `scrollIntoView` ở probe 2: `reqc-1440/900/390-transport-seek30.png` + `reqc-1440-ring-zoom.png` đều có. Một lần chụp zoom ở 900 timeout 30s (renderer SwiftShader chậm, đã biết từ lần trước); ảnh transport 900 vẫn đủ để kết luận bằng mắt.
- **Probe 1 — step label đọc nhầm:** finder theo text đã match cả node `<script>` chứa chuỗi "ĐANG XEM" (nội dung script dài ~93KB lọt vào JSON). Probe 2 đọc thẳng `#phaseStepLabel` — số liệu ở §4 mới là số đúng.
- **Probe 1 — squad đếm 0 `.tabulator-row`:** Tabulator virtual DOM — rows chỉ render khi tab Squads được kích hoạt. `window._squadTabs` lúc nào cũng có data 11+11 và `getRows()` 11+11. Micro-probe riêng: bấm tab Squads → 22 rows, 22 visible. **Không phải regression.**
- **Probe 1 — `elementFromPoint` trả null ở 1440/900:** điểm đo nằm dưới fold, ngoài viewport 900px. Probe 2 scroll vào view rồi đo lại; kết quả elementFromPoint vẫn không dùng được vì `pointer-events:none` (xem §2).

## 6. Findings mới

- **Blocking: không có.** F1 đã đóng.
- **Non-blocking: không có mục mới.** Các N1–N5 của lần QC trước không thuộc phạm vi re-QC này và không được đo lại (trừ các mục trong bảng §4, vẫn giữ nguyên giá trị).

## Limits của lần re-QC này

- Click/seek bằng JS dispatch; không chứng minh được click chuột thật.
- Safe-area / notch máy thật không chứng minh được headless — vẫn cần ba kiểm trên Oppo Find N5.
- Headless Chromium (SwiftShader): playback t tiến chậm (~0.1s t / ~1s tường); mọi đo seek đều dùng paused seek để tránh drift.
- Không diff toàn file với build cũ (build cũ không còn file riêng) — xem §1.

## Evidence (thư mục `v8-2-denoise-shots/qc-indep/`, file mới, không ghi đè file cũ)

- Raw JSON: `reqc-v82.json` (probe 1: 3 viewport × load/paused/seek30/full/back), `reqc-v82-b.json` (probe 2: step label, in-view geometry, squad recount), `reqc-squad.json` (Tabulator DOM).
- Probe scripts + log: `reqc-v82-ring.mjs`, `reqc-v82-b.mjs`, `reqc-v82-squad.mjs`, `reqc-v82-squad2.mjs`, `reqc-run.log`, `reqc-b-run.log` (script chạy từ `~/tools/pw/`).
- Screenshots đã tự mở và xem: `reqc-1440-viewport-seek30.png`, `reqc-900-viewport-seek30.png`, `reqc-390-viewport-seek30.png`, `reqc-1440-transport-seek30.png`, `reqc-900-transport-seek30.png`, `reqc-390-transport-seek30.png`, `reqc-1440-ring-zoom.png`.
- Những gì con thấy bằng mắt: chấm đỏ ở đáy vòng (cuối cung mint 50%) + pill GOAL ở cả 1440 và 900; toàn trang 1440 đúng trạng thái seek 30 (MU 1–0, 21:41, nhãn staged đúng từng chữ, phase 02/03 active, event log 3 EVENTS · MAIN).
