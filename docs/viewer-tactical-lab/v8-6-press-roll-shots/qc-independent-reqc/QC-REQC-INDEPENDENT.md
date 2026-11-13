# RE-QC ĐỘC LẬP — viewer v8.6 sau fix F-R1 (vòng 4, vòng lặp cải thiện viewer 24h)

- **File RE-QC:** `~/workspace/your_files/tactical-lab-matchviewer-real-v8-6-press-roll.html`
- **md5 (kiểm trước khi đo VÀ sau mọi thao tác):** `70c36f8018eb1c7b073632ebc126e902` — đúng, 12.305.106 byte
- **File gốc đã QC (đối chiếu diff, không sửa):** `~/workspace/your_files/v8-6-press-roll-shots/backup-v86-qc-4a0629e3.html`, md5 `4a0629e3ed3677da390f2f29fe368a15` — đúng
- **File so sánh v8.5:** `~/workspace/your_files/tactical-lab-matchviewer-real-v8-5-audit-fix.html`, md5 `5aded884715be38b7f8faab1c9ce49a4` — đúng
- **Ngày RE-QC:** 2026-11-07 (giờ UTC+7)
- **Phương pháp:** script Playwright do QC tự viết từ đầu (`reqc.mjs`, `reqc-shots.mjs`, `chip390.mjs`, `motion-probe.mjs`). Không dùng số đo, script hay JSON của bên build/sửa; chỉ dùng chúng làm gợi ý cần kiểm chứng. Không sửa file viewer.
- **Thư mục bằng chứng:** `~/workspace/your_files/v8-6-press-roll-shots/qc-independent-reqc/`
- **Báo cáo QC vòng 1 (tham chiếu finding cũ, không copy kết luận):** `~/workspace/your_files/v8-6-press-roll-shots/qc-independent/QC-INDEPENDENT.md` — verdict FAIL, 1 chặn F-R1 + 4 không chặn F-NB2–NB5.

## VERDICT: ✅ PASS — F-R1 ĐÃ HẾT, không còn finding chặn

Counter + selected của Maps khớp đúng card đã bấm ở mọi mốc đo, mọi vòng, mọi viewport (60/60 mốc FR1 + 3/3 card cuối + 8/8 mốc chuột thật ±1). Toàn bộ hồi quy 390/900/1440 PASS, reduced-motion PASS. 4 finding không chặn của vòng 1: F-NB2, F-NB4, F-NB5 tái hiện đúng dạng cũ (không chặn); F-NB3 ĐÃ ĐÓNG (xác minh được press/overshoot chip ở 390 — lần trước là lỗi probe, không phải lỗi sản phẩm). Không có finding chặn mới.

## 1. Kiểm md5 (trước và sau mọi thao tác)

| File | md5 | Kết quả |
|---|---|---|
| v8.6 sửa (RE-QC) | `70c36f80…26e902` | đúng, không đổi sau mọi thao tác |
| v8.6 gốc đã QC (backup) | `4a0629e3…368a15` | đúng |
| v8.5 (so sánh) | `5aded884…ce49a4` | đúng |
| v8.2 | `b560dd0a…` | không đổi |
| v8.3 | `2a601c37…` | không đổi |
| v8.4 | `e04a099c…` | không đổi |

## 2. Xác minh fix bằng diff thật (backup → file sửa)

Diff trực tiếp 2 file: **đúng 3 chỗ thay đổi, không còn khác biệt nào khác, delta +244 byte** (12.304.862 → 12.305.106):

1. `activate()`: target tính từ `offsetLeft` thay vì `getBoundingClientRect()` — `(b.offsetParent===_m85)?b.offsetLeft:(b.offsetLeft-_m85.offsetLeft)`. offsetLeft là layout, không bị transform press 0.97/overshoot làm lệch rect.
2. `__syncMapCounter85()`: dung sai khóa `<2` → `<6`, và nhánh khóa-giữ giờ gọi `setMap85(window.__mapClickIdx85)` (trước đây chỉ gán `cur85` rồi return trơ).
3. IO callback: dung sai `<2` → `<6`, và nhánh khóa-giữ giờ gọi `setMap85(window.__mapClickIdx85)` thay vì return trơ.
- Press transform trên `.mapcard` ĐƯỢC GIỮ (đã kiểm chứng CSS: `.mapcard:active{transform:scale(0.97)}` còn nguyên; `transform:none` chỉ nằm trong `@media(prefers-reduced-motion)` và `body.v83-no-motion`).

## 3. F-R1 — TÁI HIỆN ĐỘC LẬP TRÊN FILE SỬA: ✅ HẾT

Chuỗi tái hiện (y hệt brief, browser mới mỗi vòng): mở tab Analysis → bấm chuột thật card 4 (idx3, `scrollIntoView({behavior:'instant'})` + chờ 500ms + đọc lại tọa độ trước khi bấm) → JS-click card 1 → card 2 → card 3, ghi counter/selected/scrollLeft/lock ở +0ms/+100ms/settled (+1500ms). Vòng 1 mỗi viewport thêm: JS-click card cuối idx6 + bấm chuột thật ±1 (idx1 rồi idx2, đọc +80ms/+800ms).

Đúng = mọi settled khớp card đã bấm (card 1→"1/7" sel 0, card 2→"2/7" sel 1, card 3→"3/7" sel 2, card 4→"4/7" sel 3, card cuối→"7/7" sel 6).

### 3.1 File sửa — 1440 (2/2 vòng đúng hết)

| Vòng 1 | +0ms | +100ms | settled +1500ms |
|---|---|---|---|
| Card 4 (chuột thật) | 4/7, sel 3, sl 654, lock (3,654) | 4/7, sel 3, sl 654 | 4/7, sel 3, sl 654 |
| Card 1 (JS) | 1/7, sel 0, sl 4, lock (0,0) | 1/7, sel 0, sl 0 | 1/7, sel 0, sl 0 |
| Card 2 (JS) | 2/7, sel 1, sl 272, lock (1,268) | 2/7, sel 1, sl 272 | 2/7, sel 1, sl 270 |
| Card 3 (JS) | 3/7, sel 2, sl 540, lock (2,536) | 3/7, sel 2, sl 540 | 3/7, sel 2, sl 538 |
| Card cuối idx6 (JS) | 7/7, sel 6, sl 654, lock (6,654) | 7/7, sel 6 | 7/7, sel 6 |
| Chuột thật idx1 → idx2 | +80ms: 2/7 sel 1; +800ms: 2/7 sel 1 | +80ms: 3/7 sel 2 (roll-up); +800ms: 3/7 sel 2 | — |

Vòng 2 giống hệt (card 2 +100ms sl 264; mọi counter/selected đúng). **Trước fix: card 1→"2/7", card 2→"3/7" vĩnh viễn, card cuối settled "4/7". Sau fix: đúng hết.**

### 3.2 File sửa — 900 (2/2 vòng đúng hết)

| Vòng 1+2 (giống hệt nhau) | +0ms | +100ms | settled |
|---|---|---|---|
| Card 4 (chuột thật) | 4/7, sel 3, sl 808, lock (3,806) | 4/7, sel 3, sl 800 | 4/7, sel 3, sl 804 |
| Card 1 (JS) | 1/7, sel 0, sl 4, lock (0,0) | 1/7, sel 0, sl 0 | 1/7, sel 0, sl 0 |
| Card 2 (JS) | 2/7, sel 1, sl 272, lock (1,268) | 2/7, sel 1, sl 272 | 2/7, sel 1, sl 270 |
| Card 3 (JS) | 3/7, sel 2, sl 540, lock (2,536) | 3/7, sel 2, sl 540 | 3/7, sel 2, sl 538 |
| Card cuối idx6 (vòng 1) | 7/7, sel 6, sl 1034, lock (6,1034) | 7/7, sel 6 | 7/7, sel 6 |
| Chuột thật ±1 (vòng 1) | +80ms: 2/7 sel 1 → 3/7 sel 2; +800ms: giữ đúng | — | — |

**Trước fix: card 4 drift "5/7" ở +100ms, card 1/2 kẹt "2/7"/"3/7" vĩnh viễn. Sau fix: đúng hết mọi mốc.**

### 3.3 File sửa — 390 (1/1 vòng đúng hết)

Card 4: 4/7 sel 3, sl 808→806→804, lock (3,806). Card 1: 1/7 sel 0, sl 4→0→0. Card 2: 2/7 sel 1, sl 272→267→270, lock (1,268). Card 3: 3/7 sel 2, sl 540→540→538, lock (2,536).

### 3.4 scrollLeft có dịch thoáng qua không? Có — nhưng counter không chạy theo nữa

- Dịch thoáng qua do overshoot vẫn hiện diện: +4px (sl 272 vs lock 268; 540 vs 536; 808 vs 806) ở +0ms/+100ms, settled về trong ±2px của lock (270 vs 268; 538 vs 536; 804 vs 806). Đúng như fix claim (dịch snap ~4px ≈ 260×0,03/2).
- Trường hợp biên đáng ghi: 900, card 4, +100ms sl 800 vs lock 806 → |800−806| = 6, KHÔNG < 6 nên khóa không giữ tại đúng mốc đó — nhưng counter vẫn 4/7 đúng nhờ geometry (card 3 chiếm ưu thế tại sl 800); tới settled sl 804 (|804−806| = 2 < 6) khóa giữ + `setMap85(3)` đồng bộ lại. Cơ chế tự lành hoạt động đúng như thiết kế.
- Tổng cộng: **60/60 mốc FR1 đúng** (5 vòng × 4 click × 3 mốc), **card cuối 3/3 đúng**, **chuột thật ±1 8/8 mốc đúng** (không còn drift +1 ở +80ms như trước fix).

### 3.5 Đối chiếu v8.5 bằng CÙNG chuỗi: ✅ đúng hết, không hồi quy thêm

- **900, 1 vòng:** card 4: 4/7, sl 804 = lock 804 ở cả 3 mốc; card 1: 1/7, sl 0 = lock 0; card 2: 2/7, sl 268 = lock 268; card 3: 3/7, sl 536 = lock 536. **scrollLeft == lockLeft tuyệt đối mọi mốc** (v8.5 không có press transform nên không có dịch thoáng qua).
- **1440, 1 vòng:** giống hệt (card 4: sl 654 = lock 654; card 1: 0 = 0; card 2: 268 = 268; card 3: 536 = 536). 0 drift trong 12/12 mốc.
- So sánh: v8.6-sửa có thêm dịch thoáng qua ±4px do overshoot (đặc trưng press mới, đã được fix dung sai <6 hấp thụ), còn v8.5 không có — nhưng counter/selected của cả hai đều đúng 100%. Không hồi quy.

## 4. Hồi quy đầy đủ (390 / 900 / 1440 — 0 pageerror, 0 console-error mọi run)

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
| GOL contrast (trắng #fff trên đỏ rgb(220,38,38)) | 4.83:1 | 4.83:1 | 4.83:1 |
| Topbar full-bleed | left 0, w 390 | left 0, w 900 | left 0, w 1440 |
| Tràn ngang (scrollW − innerW) | 0 | 0 | 0 |
| F4 nhãn tốc độ tối đa | short 144×32,4; 32=32; full ẩn | full 399×16,2; 16=16; short ẩn | short 67,5×48,6; 49=49; full ẩn |
| Giá trị tốc độ tối đa | 5.21 m/s | 5.21 m/s | 5.21 m/s |
| Motion C7 (seek qua bàn) | glow `v83-goal-glow-on` + count-up `v83-countup` trên `#v83-goal-glow` | như 390 | như 390 |
| Stripe sân (ảnh thật, 2 cụm xanh) | tương phản 2.28 | tương phản 2.18 | tương phản 2.08 |
| Nhãn 3D bị cắt chữ | 0/22 | 0/22 | 0/22 |
| Detail pane (Events tab) | `.ev-detail.open` 222×216 trong viewport | — | `.ev-detail.open` 1112×72 trong viewport |
| KPI mở rộng (tab Stats) | SÚT full-width 358px, extra 2 mục, overflow 0 | SÚT span-2 426px, extra 2 mục, overflow 0 | SÚT span-2 489,6px, extra 2 mục, overflow 0 |
| Container queries | short/full chuyển đúng theo bề rộng rail; KPI grid reflow đúng (358/426/489,6px) | như 390 | như 390 |

**Reduced-motion (1440, `prefers-reduced-motion: reduce`):** seek qua bàn → hero vẫn 1–0/21:41 nhưng glow KHÔNG fire (`glowCls ""`, `animationName none`), count-up KHÔNG fire (`hero-num` trơn), `body.v83-no-motion`; giữ chip → scale **1**, animation none. ✅ PASS.

### 4.1 Press 0.97 + overshoot (giữ chuột thật, đã đo lại bằng probe không-scroll)

Probe cũ của QC (đọc scale trong hàm có `scrollIntoView` smooth) cho kết quả sai ở 900/390 (KPI held 1, chip "no element") — đã phát hiện nguyên nhân (scroll lại trong lúc giữ chuột làm mất `:active`) và đo lại đúng bằng probe đọc-không-scroll:

| Mục | Giữ (scale) | Thả (+60ms) | Settled |
|---|---|---|---|
| Chip 1440 | **0.97** | 0.97, `v86Overshoot`, `v86-press` ✓, label đổi "Thu gọn: MAIN (3)" | 1.0 |
| Chip 390 (probe tập trung, đã verify `elementFromPoint` = đúng nút) | **0.97** | `v86Overshoot`, `v86-press` ✓, label đổi "Thu gọn: MAIN (3)" | — |
| KPI xg 1440 | **0.971** | 0.97, `v86Overshoot`, `v86-press` ✓ | 1.0 |
| KPI xg 390 | **0.97** | 0.97, `v86Overshoot`, `v86-press` ✓ | 1.0 |
| Mapcard 1440 / 900 / 390 | **0.97** | 0.97, `v86Overshoot`, `v86-press` ✓ | 0.985 (`v65Rise`, xem ghi chú) |

Ghi chú: scale settled 0.985 + `anim=v65Rise` là animation enter của v65 bị kẹt giữa chừng dưới SwiftShader headless (giống QC vòng 1) — trên browser thật animation này chạy xong trong <1s. Không phải lỗi v8.6.

### 4.2 R-UIUX-73 (Charles Liu): ✅ PASS

- **(a) Trạng thái đọc được bằng màu + HÌNH DẠNG:** `.overlaylist button.active` font-weight **700** khi active, **400** khi inactive (đo ở cả 3 viewport). `.mapcard.selected .cardhead::before`: content **`"✓"`**, màu `rgb(0, 230, 138)` = accent `#00e68a` (cả 3 viewport; mắt thấy trong ảnh analysis 1440/900/390: `✓ Free space` rõ ràng).
- **(b) Không spinner:** 0 phần tử `.spinner`, 0 text chứa "spinner" ở cả 3 viewport. Double-tap/particle vắng mặt — đúng theo brief.
- **(c) Roll count — counter Maps (đo trên thay đổi ±1 thật):**
  - +1: `1/7 → 2/7` class `v86-roll-up` tại +0ms và +80ms, hết ở settled ✓ (1440, 900, 390).
  - −1: `2/7 → 1/7` và `6/7 → 5/7` class `v86-roll-down` tại +0ms/+80ms ✓ (1440, 390).
  - |đổi| > 1: `1/7 → 6/7` (|d|=5) hiện số mới luôn, KHÔNG có class roll ✓ (1440, 390).
  - Tiến độ "Đã xem 0/3 khoảnh khắc chính" không đổi khi bấm mapcard — đúng thiết kế (đó là counter khoảnh khắc, không phải counter map; roll helper áp cho cả hai nhưng chỉ khoảnh khắc mới tăng nó).

### 4.3 KPI extra — đã đọc `innerText` thật

Extra của card SÚT (cả 3 viewport): `Bruno Fernandes · 21:30 / xG 0.06 / Benjamin Šeško · 21:41 / xG 0.15` — đúng 2 mục sút. (Số `extraLines: 1` trong JSON full-run là do đếm `\n` trên `textContent` — sai phương pháp đếm của probe cũ, đã đo lại bằng `innerText`.)

### 4.4 Stripe sân — phương pháp đo

Lấy pixel xanh lá trong vùng stage của ảnh load thật, tách 2 cụm (xanh đậm / xanh nhạt theo trung vị luminance), tính tương phản giữa trung bình 2 cụm: **1440: 2.08; 900: 2.18; 390: 2.28** (đều ≥1,5). Pixel mẫu trùng đúng palette QC vòng 1 đo: `(43,87,25)/(75,138,54)`. Sân xanh tươi, stripe đọc rõ bằng mắt ở cả 3 ảnh load.

## 5. Mắt thấy (ảnh do QC tự chụp, đã mở xem từng ảnh)

- **1440 load:** hero 0–0/21:11; sân xanh tươi, stripe đọc rõ; nhãn 3D đọc được (Rice, Mainoo, Rashford, Zubimendi, Calafiori, Fernandes, Amad, Šeško, Timber), không nhãn nào bị cắt nửa chữ; nhãn "Tốc độ tối đa · TB 1.34 · σ 1.45" wrap 3 dòng trong cột hẹp, đọc đủ, không cắt. 2 cầu thủ ở mép trên sân bị khuất nửa người (follow-cam — xem F-NB2).
- **1440 seek30:** hero 1–0/21:41, phase active chuyển sang "Tấn công có tổ chức"; nhãn Havertz/Eze chồng nhau (xem F-NB5); thẻ RESET (artifact disclosure) hiện rõ.
- **1440 analysis (BẰNG CHỨNG TRỰC QUAN F-R1 ĐÃ HẾT):** counter **"3 / 7"**, card **Free space** được chọn (viền xanh + `✓`), toast dưới màn hình ghi `Free space · Khoảng cách tới đối thủ > 12 m` — **counter/selected/toast đồng nhất**. (Trước fix: toast Ball path nhưng selected Free space, counter 3/7.)
- **1440 KPI-expanded (tab Stats):** card xG mở rộng span-2, viền glow xanh, hiện thêm 2 dòng (Bruno Fernandes · 21:30 xG 0.06; Šeško · 21:41 xG 0.15) + "— Thu lại"; layout sạch, không vỡ, không tràn.
- **900 load:** hero 0–0/21:11; sân + stripe rõ; nhãn Tzolis/Rice/Mainoo/Rashford/Calafiori/Zubimendi/Fernandes/Amad/Šeško/Timber/Saliba/Gabriel đọc được, không cắt; topbar đầy đủ (Motion: Bật hiện trọn, không cắt — đã đo rect: r=884 < 900).
- **900 analysis:** counter "3 / 7", card Free space selected + `✓`, toast khớp — đồng nhất như 1440. Summary "MU 1 – 0 ARS", Rashford 174.4 m, tốc độ tối đa 5.21 m/s.
- **390 load/seek30:** hero đúng (0–0/21:11 → 1–0/21:41); sân + stripe rõ; nhãn đọc được hết; không tràn ngang; topbar wrap 2 hàng, nút nào cũng hiện trọn.
- **390 analysis:** counter **"3 / 7"**, card **Free space** selected + `✓`, toast khớp — đồng nhất.
- **390 KPI-expanded (tab Stats):** card SÚT full-width 358px, hiện đủ 2 dòng extra + "— Thu lại"; xếp chồng sạch, không vỡ.
- Kiểm tra thêm (nghi ngờ ban đầu của QC): nút "Motion: Bật" ở 1440 trông như bị cắt mép phải trong ảnh chụp — đã đo rect thật: l=1249, r=1344 < 1440 (900: r=884 < 900), topbar scrollW == clientW. **Không cắt** — cảm giác cắt là do ảnh thu nhỏ khi xem. Không có finding.

## 6. Findings

| ID | Mức | Nội dung | Bằng chứng |
|---|---|---|---|
| **F-R1** | **~~CHẶN~~ → ĐÃ SỬA, RE-QC PASS** | Counter + selected Maps drift +1 sau khi bấm card (QC vòng 1) — **nay đúng hết** 60/60 mốc FR1 + 3/3 card cuối + 8/8 mốc chuột thật ±1 trên file sửa; v8.5 đối chiếu vẫn đúng | §3; `reqc-fix-{1440,900,390}-fr1.json`; ảnh analysis 1440/900/390 (counter/selected/toast đồng nhất) |
| F-NB2 | Không chặn (có từ trước) | 14/22 nhãn 3D nằm ngoài rect `#stage` lúc tải ở 1440 (chỉ 8 nhãn trong khung: Mainoo, Fernandes, Rashford, Amad, Šeško, Calafiori, Zubimendi, Rice); bị `overflow:hidden` cắt khỏi hiển thị. 0 nhãn bị cắt chữ (tiêu chí "0 nhãn cắt" vẫn đạt). Cần ba quyết: follow-cam cố tình chỉ hiện quanh bóng, hay là lỗi framing? Code định vị nhãn không đổi so với v8.5 | `reqc-fix-1440-tail.json` → T_tail.labels (n=22, clipped=[], outsideCount=14, đúng 14 tên như QC vòng 1) + ảnh load 1440 |
| F-NB3 | Không chặn → **ĐÃ ĐÓNG** | Overshoot chip ở 390 không quan sát được (QC vòng 1) — **nay xác minh được**: chip 390 giữ 0.97, thả `v86Overshoot` + `v86-press`, label đổi "Thu gọn: MAIN (3)". Cả 2 lần trước đều là lỗi probe (lần 1: node chip bị re-render thay; lần 2 của QC này: tọa độ stale sau scroll — đã chứng minh bằng probe tập trung có `elementFromPoint` = đúng nút). Không phải lỗi sản phẩm | `chip390.log` (INFO/HELD/RELEASED); `reqc-fix-390-roll.json` → C_pressReprobe.chip (sau khi đo lại) |
| F-NB4 | Không chặn (nhỏ) | Roll animation có thể vắng ở lần đổi ±1 sau bấm chuột thật nếu IO re-sync ngay sau click (gặp ở 390 G.roll +80ms: text đúng `2/7`, chỉ thiếu class roll). Text không bao giờ sai do việc này. Cơ chế: `__rollCount86` gỡ class trước rồi return sớm khi `oldNum === newNum` ở lần sync thứ hai | `reqc-fix-390-full.json` → G_analysis.roll.afterIdx1_80 (counterCls `map-counter`, counter đúng `2/7`); đối chiếu FR1 (JS-click) class roll hiện đủ |
| F-NB5 | Không chặn (có từ trước) | Nhãn Havertz/Eze chồng nhau khi cầu thủ đứng sát (ảnh seek30 1440); ở 390 seek30 hai nhãn nằm kề nhau, vẫn đọc được | Ảnh `reqc-fix-1440-full-seek30.png`, `reqc-fix-390-full-seek30.png` |

Không có finding chặn mới. Không có finding nào khác.

## 7. Hạn chế môi trường đo (ghi nhận, không ảnh hưởng verdict)

- VM 8GB RAM, nhiều agent chạy Chromium/wrangler song song → renderer thỉnh thoảng chết (`Target closed` / `Target crashed`) và screenshot treo ở "waiting for fonts to load" (kể cả sau khi fonts loaded). Đã khắc phục bằng `--disable-dev-shm-usage`, tách đo/chụp thành browser riêng, đóng băng animation trước khi chụp, timeout screenshot 120s + retry; mọi section đều đo lại tới khi có số.
- `page.goto` reload cùng file 12MB treo 300s sau khi page đã dùng nặng — FR1 chạy bằng browser mới mỗi vòng thay vì reload (kết quả FR1 không bị ảnh hưởng).
- Frame SwiftShader có lúc đóng băng (animation enter v65Rise kẹt ở scale 0.985) — chỉ ảnh hưởng số đo settled của animation, không ảnh hưởng logic drift (v8.5 chạy cùng điều kiện không drift; sau khi chờ 3s cho v65Rise chạy xong, mapcard đo được 0.97 đúng).
- Lỗi probe của QC trong vòng này (đã sửa, ghi để vòng sau khỏi lặp lại):
  - Patch script dùng `str.replace` không giới hạn số lần đã chèn đoạn tail (`T.analysisState`) cả vào runFull → `K_detail` của run 900-full lỗi `T is not defined`; đã sửa script và đo lại K bằng tail-run 1440 + full-run 390.
  - Đo press trong hàm có `scrollIntoView` (smooth theo CSS) làm mất `:active` → held scale 1 / chip "no element"; đã đo lại bằng probe đọc-không-scroll (scroll 1 lần trước, đọc sau không scroll).
  - Đếm dòng extra KPI bằng `\n` trên `textContent` (luôn = 1) — đúng là đọc `innerText` (4 dòng = 2 mục sút).
  - Đo labels 3D khi đang ở tab Analysis (stage `display:none`, rect 0) — đúng là đo ở tab Match mặc định (tail-run).
  - Đo glow trên `body` thay vì `#v83-goal-glow`, đếm squad phải sau khi mở tab Squads, press probe phải scrollIntoView trước — đã tránh từ đầu theo bài học QC vòng 1.
- 2 lần thử đối chiếu v8.5-1440 thất bại do môi trường (renderer crash khi bấm chuột; tool dispatch timeout) trước khi lần thứ 3 thành công — không phải lỗi sản phẩm; dữ liệu lần 3 đầy đủ và khớp v8.5-900.

## 8. File bằng chứng (thư mục `qc-independent-reqc/`)

- Báo cáo này: `QC-REQC-INDEPENDENT.md`
- Script QC tự viết: `reqc.mjs` (fr1/full/reduced/tail/roll), `reqc-shots.mjs` (ảnh theo trạng thái, browser mới mỗi ảnh), `chip390.mjs` (probe tập trung chip 390), `motion-probe.mjs` (rect nút Motion)
- JSON số đo: `reqc-fix-1440-fr1.json`, `reqc-fix-900-fr1.json`, `reqc-fix-390-fr1.json`, `reqc-v85-1440-fr1.json`, `reqc-v85-900-fr1.json`, `reqc-fix-1440-full.json`, `reqc-fix-900-full.json`, `reqc-fix-390-full.json`, `reqc-fix-1440-reduced.json`, `reqc-fix-1440-tail.json`, `reqc-fix-1440-roll.json`, `reqc-fix-390-roll.json`, `reqc-fix-390-shots.json`, `reqc-fix-900-shots.json`
- Ảnh: `reqc-fix-1440-full-{load,seek30,kpi-expanded}.png`, `reqc-fix-1440-tail-analysis.png`, `reqc-fix-1440-reduced-reduced.png`, `reqc-fix-900-full-{load,seek30}.png`, `reqc-fix-900-shots-{analysis,kpi-expanded}.png`, `reqc-fix-390-full-{load,seek30}.png`, `reqc-fix-390-shots-{analysis,kpi-expanded}.png`, `reqc-v85-1440-fr1-analysis.png`
- Log: `reqc-*.log`, `chip390.log`, `motion-probe.log`
