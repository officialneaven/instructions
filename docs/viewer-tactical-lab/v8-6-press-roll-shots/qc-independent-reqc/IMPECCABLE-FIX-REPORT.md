# IMPECCABLE FIX REPORT — viewer v8.6 (vòng fix sau re-QC PASS chức năng)

- **Ngày:** 2026-11-07
- **File:** `~/workspace/your_files/tactical-lab-matchviewer-real-v8-6-press-roll.html` (sửa tại chỗ, cùng filename — theo tiền lệ fix F-R1)
- **md5 trước fix:** `70c36f8018eb1c7b073632ebc126e902` (12.305.106 byte) — bản đã qua re-QC độc lập PASS chức năng
- **md5 sau fix:** `037b205fdb0f8d89615691d9bc48cd78` (12.305.003 byte, delta −103 byte)
- **Backup trước fix (giữ nguyên):** `v8-6-press-roll-shots/backup-v86-reqc-70c36f80.html`, md5 `70c36f80…` đã kiểm chứng khớp
- **Các bản cũ không đổi:** v8.2 `b560dd0a…`, v8.3 `2a601c37…`, v8.4 `e04a099c…`, v8.5 `5aded884…` (md5 đo lại sau fix, khớp chuỗi)
- **Cổng:** Impeccable detect — chạy từ `~/workspace/design-skills`, `npx impeccable detect <target> --json`
- **Kết quả detect trước fix:** exit 2, 30 findings = 27 warning + 3 advisory, 0 error
  - evidence: `v8-6-press-roll-shots/qc-independent-reqc/impeccable-v86-detect.json`, md5 `bcd1e6d16f8ebc71a97642458e545f30`
- **Kết quả detect sau fix:** **exit 0, 0 finding non-advisory, chỉ còn 2 advisory**
  - evidence: `v8-6-press-roll-shots/qc-independent-reqc/impeccable-v86-fix-detect.json` (mảng JSON đúng 2 phần tử, cả hai đều `"severity":"advisory"`, `"advisory":true`)
- **Config rule:** KHÔNG tắt thêm rule nào. Config nhà vẫn chỉ tắt `dark-glow` + `radial-halo` (luật nhà thắng). Không có waiver nào được tự quyết.

## 0. Tóm tắt

| Hạng mục | Trước | Sau |
|---|---|---|
| Exit code Impeccable detect | 2 | **0** |
| Finding non-advisory (warning) | 27 | **0** |
| Advisory | 3 | 2 (1 đã sửa, 2 giữ có lý do) |
| Error | 0 | 0 |
| F-R1 (fix trước đó) | PASS re-QC | **vẫn PASS** (spot check lại, xem §3) |
| Hồi quy chức năng 390/900/1440 | PASS re-QC | **PASS** (script riêng, xem §3) |

## 1. Từng finding — trước / sau / cách sửa

### R1 — 22× undersized-ui-text (warning)

- **Trước:** 22 span `.sk-dot` trong `#stage-skeleton` (skeleton placeholder, tên cầu thủ cắt 4 ký tự: Lamm, Mazr, Ligt, Yoro, Shaw, Bale, Main, Fern, Rash, Amad, Šešk, Raya, Timb, Sali, Gabr, Cala, Zubi, Rice, Eze, Tzol, Saka, Have) có `font-size:10px` — dưới floor 11px của Impeccable và floor nhà 12px.
- **Sau:** `font-size:var(--font-size-sm)` = **12px** (token thang chữ nhà, dòng 866). Không thu gọn thêm nội dung chip — 12px vừa strip, không cần truncate.
- **Số đo (computed style, cả 3 viewport):** `.sk-dot` font-size `12px`, count 22/22 visible; strip squad `scrollWidth − clientWidth = 0` (không tràn ngang) ở 390/900/1440.
- **Không đụng:** `.plabel3d` (nhãn 3D thật, JS-render) đã 11px, ở floor, không đổi.

### R2 — marquee `.noUi-connect::after` (warning)

- **Trước:** `animation:v65Shimmer … infinite` — shimmer vô hạn trên thanh seek.
- **Sau:** bỏ animation, **giữ gradient tĩnh** (sheen tĩnh trên thanh seek). Computed `animation-name: none`.
- Trạng thái loading/seek không bị xóa — thanh seek vẫn hoạt động (seek 30 → 21:41, xem §3).

### R3 — marquee `#stage-skeleton::after` (warning)

- **Trước:** `animation:v65Shimmer … infinite` — shimmer vô hạn trên skeleton.
- **Sau:** bỏ animation, **giữ nền sọc sân tĩnh + chữ "Đang tải…"**. Loading thật vẫn còn (yêu cầu v8.4 #19 không bị đụng). Computed `animation-name: none`. Comment trong code cập nhật ngày 2026-11-07 ghi shimmer đã bỏ.

### R4 — pulsing-dot `.phase-seg.active::after` (warning)

- **Trước:** dot 8×8px với `animation:v82StatusPulse … infinite`.
- **Sau:** bỏ animation, **giữ dot tĩnh 8px**. Dấu hiệu active còn đủ: viền + glow + fill + tên màu (rule Menus & Tabs yêu cầu ≥2 dấu hiệu — còn 4). Computed `animation-name: none`.
- **Không đụng:** keyframes `v82StatusPulse` GIỮ NGUYÊN — vẫn dùng cho `#v65-state.playing::before` (pill trạng thái D2, không bị flag).

### R5 — border-accent-on-rounded `.ft-summary` (warning)

- **Trước:** `border-top:3px solid var(--component-summary-accent)` trên phần tử `<section class="panel ft-summary">` có `border-radius:18px` từ `.panel`.
- **Sau (chọn bỏ border-top, giữ radius):** bỏ `border-top:3px`, thay bằng `box-shadow:var(--shadow-card-tinted),inset 0 3px 0 var(--component-summary-accent)` — giữ viền accent mint ở mép trên + giữ shadow card. `.ft-summary` đứng sau `.panel` trong stylesheet nên override đúng.
- **Số đo:** `borderTopWidth: 1px` (= border 1px của `.panel`, không còn 3px), `borderRadius: 18px`, `boxShadow` có `inset`. Mắt thấy trong ảnh 1440/900: viền mint trên panel FT summary liền mạch, trông như accent có chủ đích.

### R6 — all-caps-body (warning)

- **Trước:** span `.eyebrow` dài **119 ký tự** (dòng 896: "Computed from the 60s engine window only · No invented data · Energy/width from frames, distance from per-player totals") bị `text-transform:uppercase` toàn bộ.
- **Sau:** thêm class `eyebrow--sentence` + rule `.eyebrow--sentence{text-transform:none}` đặt ngay sau rule `.eyebrow` (cùng specificity, rule sau thắng). Các `.eyebrow` ngắn khác vẫn uppercase theo convention kicker — detector không flag.
- **Số đo:** `textTransform: none`.

### R7 — follow-up: wide-tracking (warning, PHÁT SINH SAU LẦN SỬA ĐẦU)

- Lần detect đầu sau fix còn exit 2 với **1 warning mới**: `wide-tracking` — `letter-spacing:0.08em` trên body text. Nguyên nhân: câu eyebrow sau khi bỏ uppercase vẫn giữ `letter-spacing:.08em` từ `.eyebrow`.
- **Sửa:** `.eyebrow--sentence` thêm `letter-spacing:normal`.
- **Số đo:** `letterSpacing: normal`. Detect chạy lại sau đó: exit 0.

### R8 — dọn keyframes `v65Shimmer`

- Sau khi R2 + R3 bỏ cả hai usage, xóa `@keyframes v65Shimmer` (dòng 412). Không còn reference nào (JS cũng không dùng — đã grep toàn file).

## 2. Advisory — đã xử lý ra sao

| Advisory | Quyết định | Lý do |
|---|---|---|
| low-contrast 4.2:1 — text `#7d828a` trên `#1f2123` (cần 4.5:1) | **ĐÃ SỬA** | Sửa 1 dòng, rẻ: `--color-dim:#7d828a` → `#8a9099` ở **cả 2 block `:root`** (dòng 1 và 406; block sau thắng nên phải đổi cả hai). Đo lại: #7d828a trên #1f2123 = 4,18:1 → **#8a9099 = 5,02:1** trên #1f2123, 5,58:1 trên #161718. Vẫn tách biệt với `--color-muted #9aa0a8` (6,13:1). Dùng ở `.blank`, `.kpi-note`, `.ft-scope`, `.kpi-expand-hint` (đều 12px). Computed: `rgb(138, 144, 153)` ở cả 3 viewport. |
| repeating-stripes-gradient | **GIỮ, không sửa** | Sọc nền skeleton là texture sân có chủ đích (vạch sân), không phải trang trí vô nghĩa. Advisory không chặn cổng. |
| em-dash-overuse — 31 em-dash trong body text | **GIỮ, không sửa** | Em-dash trong copy trận đấu là dấu câu hợp lệ; viết lại copy hàng loạt ngoài scope vòng fix. Advisory không chặn cổng. |

## 3. Verify không hồi quy (script riêng, KHÔNG dùng số builder hay re-QC)

Script: `v8-6-press-roll-shots/qc-independent-reqc/imp-fix-verify.mjs` (phần 1: 1440 + 900 + skeleton + reduced),
`imp-fix-verify390.mjs` (phần 2: 390 + corrected 1440, thêm flag `--disable-dev-shm-usage`),
`imp-fix-verify-squad390.mjs` (squad Tabulator 390), `imp-fix-verify-label900.mjs` (nhãn F4 ở 900).
Kết quả gộp: `v8-6-press-roll-shots/qc-independent-reqc/imp-fix-verify.json` (md5 trong file `037b205f…`).
Playwright từ `/home/hatch/tools/pw/node_modules/playwright`, file:// URL, 1 browser tại 1 thời điểm, freeze animation trước screenshot.

### 3.1 F-R1 spot check (fix vòng trước còn nguyên)

| Viewport | Card 1 | Card 2 | Card 4 (chuột thật) |
|---|---|---|---|
| 900 | "1/7", sel 0 | "2/7", sel 1 | "4/7", sel 3 ✓ |
| 1440 | "1/7", sel 0 | "2/7", sel 1 | "4/7", sel 3 ✓ |

Trước fix F-R1, card 4 drift sang "5/7" (sel 4). Sau fix Impeccable: vẫn đúng hết — không hồi quy.

### 3.2 Load (390 / 900 / 1440)

| Mục | 390 | 900 | 1440 |
|---|---|---|---|
| Hero lúc tải | 0 – 0 | 0 – 0 | 0 – 0 |
| FT summary | MU 1 – 0 ARS | MU 1 – 0 ARS | MU 1 – 0 ARS |
| Events MAIN | 3 | 3 | 3 |
| Events FULL (sau bấm "Xem đủ timeline (50)") | 50, caption "Đang hiện 50/50 sự kiện — toàn bộ timeline." | — (đo ở 390/1440) | 50, caption "Đang hiện 50/50 sự kiện — toàn bộ timeline." |
| Squad | 22 dòng Tabulator (11 MU + 11 ARS), "22 PLAYERS SHOWN", overflow panel 0 | "22 PLAYERS SHOWN" | "22 PLAYERS SHOWN" |
| GOL contrast | 4,83:1 | 4,83:1 | 4,83:1 |
| Tràn ngang (overflowX) | 0 | 0 | 0 |
| pageerror | 0 | 0 | 0 |

### 3.3 Seek 30 → 1–0 / 21:41 (cả 3 viewport)

| Viewport | Hero | Clock |
|---|---|---|
| 390 | 1 – 0 | 21:41 |
| 900 | 1 – 0 | 21:41 |
| 1440 | 1 – 0 | 21:41 |

### 3.4 Nhãn F4-NB1 "Tốc độ tối đa" (không còn cắt — đo đúng element `.metric-label-full` / `.metric-label-short`)

| Viewport | Nhãn hiện | scrollH | clientH | Kết luận |
|---|---|---|---|---|
| 390 | short | 32 | 32 | không cắt |
| 900 | full | 16 | 16 | không cắt |
| 1440 | short | 49 | 49 | không cắt |

(Lưu ý probe: lần đo đầu dùng tìm `*` theo text nên bắt nhầm ancestor — đã đo lại đúng element ở script phần 2 + label900.)

### 3.5 Computed-style Impeccable (cả 3 viewport, giống hệt nhau)

- `.sk-dot` font-size `12px`, 22/22
- `.ft-summary` borderTop `1px` (của `.panel`, không còn 3px), radius `18px`, shadow có `inset`
- `.phase-seg.active::after` animation `none`; `.noUi-connect::after` animation `none`; `#stage-skeleton::after` animation `none`
- `.eyebrow--sentence` textTransform `none`, letterSpacing `normal`
- `--color-dim` computed `rgb(138, 144, 153)` = `#8a9099`
- Squad strip overflow `0`

### 3.6 Reduced-motion

`body` có class `v83-no-motion`; phase-dot animation `none`; state-pill animation `none`; 0 pageerror.

## 4. Mắt thấy trong ảnh (tự mở ảnh desktop + mobile)

Ảnh: `v8-6-press-roll-shots/qc-independent-reqc/imp-*.png`.

- **Desktop 1440 (skeleton/load + seek30):** Scoreboard "MU 0 – 0 ARS", phase 3 card (301 frame · 50% / 250 · 42% / 50 · 8%), card active có viền mint + glow + **dot tĩnh màu mint ở góc phải trên** — dấu hiệu active vẫn đọc rõ dù không còn pulse. Sân 3D xanh, chip tên cầu thủ (Tzolis, Rashford, Mainoo, Rice, Zubimendi, Fernandes, Šeško, Amad, Calafiori) rõ ràng, không chồng nhau ở khung này. Rail phải: "5.21 m/s — Tốc độ tối đa · TB 1.34 · σ 1.45" đọc đủ (nhãn wrap 3 dòng, không cắt, không ellipsis). Event log: "3 EVENTS · MAIN", nút "Xem đủ timeline (50)", chips nhóm sự kiện đầy đủ. Ảnh seek30 (tab Analysis): **FT summary có viền mint liền mạch ở mép trên** (inset shadow) — trông như accent có chủ đích, không giống border lỗi; "MU 1 – 0 ARS", "2 sút · 1 bàn · tốc độ tối đa 5.21 m/s (Jurriën Timber)" đọc đủ, không cắt. Footer: câu ghi chú dài nay ở **sentence case** (không còn UPPERCASE): "Cửa sổ 60 s quanh bàn thắng (seed 42, 50 sự kiện). Tỉ số là tỉ số cuối của sổ 60 s (sau bàn 21:41), tính từ event bàn thắng trong DATA; không có số bịa — trường nào không có dữ liệu ghi BLANK." — dễ đọc hơn hẳn.
- **900 (load + seek30):** tab Analysis, counter Maps "2/7", card "Ball path" chọn, FT summary giống 1440, không tràn, không cắt. Thanh seek dưới: "21:41", nút "Next goal →".
- **Mobile 390 (load + seek30 + Squads):** topbar xếp chồng gọn (logo / 50 ANALYST LENSES / Replay motion / Motion: Bật), tab Match active, scoreboard "MU 1 – 0 ARS 21:42", phase card active có dot mint tĩnh, sân 3D + chip tên đọc được, legend "MU · 11 cầu thủ, ARS · 11 cầu thủ, Ball". Tab Squads: chip lọc "All 22 / MU 11 / ARS 11", "All lines 22 / GK 2 / Defence 8 / Midfield 6 / Attack 6" — gọn, không tràn. Bảng MU: tên cắt ellipsis theo luật card-fit ("Lam…", "Maz…", "Ligt…"), số liệu còn đọc được.

## 5. Ghi chú — không phải hồi quy của vòng fix này

- **Clock lúc tải đọc 21:12 thay vì 21:11** (cả 3 viewport, cả trước và sau fix): autoplay bắt đầu chạy ngay khi script chạy, mà file 12MB + parse GLB dưới SwiftShader mất ~1 phút wall-time trước lần đo đầu tiên nên đồng hồ sim đã tiến ~1 phút. **Không phải lỗi fix** (fix không đụng code playback); bằng chứng ánh xạ thời gian vẫn đúng: seek 30 → đúng 21:41 ở cả 3 viewport. Re-QC đo 21:11 vì máy lúc đó tải nhanh hơn.
- **Chồng nhãn cầu thủ trên sân 3D (Saka/Fernandes ở 390, Havertz/Eze):** có từ trước (re-QC ghi F-NB5 không chặn), không phải do fix này gây ra — fix không đổi vị trí/vùng nhãn 3D.
- **Bảng squad 390: tiêu đề cột bị ép ("P…", "D…", "M…") và hậu tố " m" của DIST bị cắt ở vài dòng** ("19.0…"): Tabulator `fitColumns` ép 7 cột vào ~358px — có từ trước (fix không đụng Tabulator hay width; thay đổi duy nhất ảnh hưởng toàn cục là màu `--color-dim`, chỉ đổi màu chữ). Ghi lại cho vòng sau, không chặn vòng này.
- **Skeleton strip là transient** (chỉ hiện lúc tải đầu): không có ảnh tĩnh riêng của strip ở 12px; bằng chứng là computed style 22/22 dot ở 12px + overflow 0 ở cả 3 viewport.

## 6. Gap phủ sóng của detector đã biết (deferred, KHÔNG giấu)

Impeccable detect là static engine (parse HTML/CSS tĩnh, không thấy nội dung JS-render) nên **không flag** 3 chỗ cũng 10px:
- `.event-marker` (10px, JS-render)
- `#v65-state` (10px, text JS-set)
- `.noUi-value-sub` (10px, vendor noUiSlider, không render)

Đây là gap phủ sóng đã biết của cổng, ghi lại để vòng sau có QC riêng đo bằng computed style. Không mở rộng scope vòng này, không waive.

## 7. Waiver candidate

**KHÔNG CÓ.** Cả 27 finding non-advisory đều sửa được mà không phá design; không tắt thêm rule nào; không có finding nào cần ba/Architect quyết waive.

## 8. Môi trường / sự cố trong vòng verify (để QC sau khỏi vấp lại)

- RAM VM ~8GB, free có lúc 595MB; nhiều agent chạy Chromium song song. Lần chạy verify phần 1 crash 1 lần: `page.goto` timeout 60s ở viewport 900 sau khi 1440 đã xong. Sửa script thành resumable (skip viewport đã xong, goto timeout 120s + retry 1, try/catch từng viewport) và thêm `--disable-dev-shm-usage` ở phần 2 — 390 sau đó goto thành công ngay lần 1. Lần chạy phần 1: 390 goto timeout 120s ×2 (ghi vào `errors` của JSON, không phải lỗi trang — chạy lại sau đó OK).
- `page.screenshot` 1440 lúc tải timeout 120s ở "waiting for fonts to load" — lỗi Playwright dưới tải, không phải lỗi trang (ảnh seek30 1440 chụp OK sau đó).
- Lỗi probe của con (đã sửa): (1) đếm squad bằng `.player` = 0 — squad là **Tabulator**, hàng là `.tabulator-row` (22 = 11 + 11), đếm sau khi mở tab Squads; (2) nút FULL có text "Xem đủ timeline (50)" / "Thu gọn: MAIN (3)", không phải chữ "FULL"; (3) đo nhãn F4 bằng tìm `*` theo text bắt nhầm ancestor — đo thẳng `.metric-label-full` / `.metric-label-short`; (4) `wcag()` là hàm Node, không gọi được trong `page.evaluate` — trả màu về Node rồi tính.

## 9. Kết luận vòng fix

- Impeccable detect sau fix: **exit 0, 0 finding non-advisory** (chỉ còn 2 advisory đã ghi lý do giữ).
- Verify không hồi quy: **PASS** — F-R1, load, seek, reduced-motion, squad 22, FULL 50, GOL 4,83:1, không tràn ngang, 0 pageerror, cả 3 viewport; mắt thấy ảnh desktop + mobile (strip squad 12px không vỡ, FT summary inset shadow đọc tốt, eyebrow sentence case).
- **Chưa tuyên bố Done / green_bug_free** — cần QC độc lập sau fix xác nhận rồi mới đóng vòng v8.6 (theo luật nhà: người build không tự approve).
