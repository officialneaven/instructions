# QC-REQ2 — QC ĐỘC LẬP sau fix Impeccable, viewer v8.6 (vòng 4)

- **Verdict: ✅ PASS** — không có finding chặn. F-R1 đã hết, cổng Impeccable tự chạy lại exit 0, hồi quy PASS cả 3 viewport.
- **Ngày:** 2026-11-07 (buổi trưa, giờ VN). QC độc lập, verify-only, KHÔNG sửa file.
- **File QC:** `~/workspace/your_files/tactical-lab-matchviewer-real-v8-6-press-roll.html`
- **md5 trước đo:** `037b205fdb0f8d89615691d9bc48cd78` (12.305.003 byte)
- **md5 sau mọi thao tác:** `037b205fdb0f8d89615691d9bc48cd78` (12.305.003 byte) — **không đổi**.
- **File đối chiếu:** backup trước fix Impeccable `v8-6-press-roll-shots/backup-v86-reqc-70c36f80.html` md5 `70c36f8018eb1c7b073632ebc126e902` (không đổi); v8.5 `tactical-lab-matchviewer-real-v8-5-audit-fix.html` md5 `5aded884715be38b7f8faab1c9ce49a4` (không đổi).
- **Không tuyên bố Done / green_bug_free** — parent đóng vòng sau verdict này.

## 1. Cổng Impeccable — tự chạy lại

Lệnh: `cd ~/workspace/design-skills && npx impeccable detect <file> --json` trên đúng md5 `037b205f…`.

- **Exit code: 0. Findings: 0 non-advisory, 2 advisory.**
- 2 advisory còn lại (không tính vào exit code, giữ có lý do như fixReport):
  1. `repeating-stripes-gradient` — sọc sân là texture có chủ đích.
  2. `em-dash-overuse` — 31 em-dash, dấu câu hợp lệ; viết lại copy ngoài scope.
- Evidence: `impeccable-req2-detect.json` (1.174 byte).
- Lưu ý: lần chạy đầu exit 1 chỉ vì thư mục đích chưa tồn tại làm redirect lỗi — không phải lỗi impeccable; chạy lại sau khi tạo thư mục thì exit 0. Không tin evidence của bên fix; số trên là tự chạy.

## 2. F-R1 tái hiện — HẾT (trọng tâm)

Chuỗi bấm card Maps như re-QC (chuột thật card 4 → JS-click card 1 → 2 → 3, ghi counter/selected/scrollLeft/lock ở +0ms/+100ms/settled +1500ms; card cuối idx6; chuột thật ±1). Script tự viết từ đầu (`reqc2-run.mjs`), không dùng script/JSON của bên build/sửa.

| Viewport | Vòng | Kết quả settled |
|---|---|---|
| 1440 | 2 | card4→4/7 sel 3, card1→1/7 sel 0, card2→2/7 sel 1, card3→3/7 sel 2, cuối→7/7 sel 6; pm1→2/7 sel 1, pm2→3/7 sel 2 — cả 2 vòng |
| 900 | 2 | như 1440, cả 2 vòng |
| 390 | 1 | card4→4/7 sel 3, card1→1/7 sel 0, card2→2/7 sel 1, card3→3/7 sel 2, cuối→7/7 sel 6; pm1→2/7 sel 1, pm2→3/7 sel 2 |

**Tổng: 69/69 checkpoint đúng** (mọi mốc t+0ms / t+100ms / settled +1500ms của counter + selected, cả 3 viewport — đếm bằng script từ `req2-fix-*.json`, kỳ vọng: card4=4/7·sel3, card1=1/7·sel0, card2=2/7·sel1, card3=3/7·sel2, cuối=7/7·sel6, pm1=2/7·sel1, pm2=3/7·sel2). Không còn drift +1 ở 900/1440 (lỗi gốc của F-R1).

Ghi chú số đo:
- scrollLeft settled có dư 2px thoáng qua do overshoot (vd 1440: card1 settled scroll 2, lock (0,2); 900: card4 lock (3,806) vs scroll 804) — trong dung sai <6 của fix, counter/selected không chạy theo. Đây là hành vi đã biết, không phải drift.
- Round 2 init mang trạng thái round 1 (vd init 3/7 sel 2) — đúng theo thiết kế (state persists), không phải lỗi.

### So sánh v8.5 cùng phương pháp (baseline)

- v8.5 ở 1440 (script riêng `v85base.mjs`, JS-click): init 1/7 sel 0 → card4 4/7 sel 3 → card1 1/7 sel 0 → card2 2/7 sel 1 → card3 3/7 sel 2 → card7 7/7 sel 6; pm1 2/7 sel 1, pm2 3/7 sel 2 — **9/9 đúng, lặp lại 2 lần giống hệt**. Load v8.5: hero 0–0, FT 1–0, clock 21:12, overflowX 0, 0 pageerror.
- v8.5 ở 900: **không đo lại được trong vòng này** — `page.goto` timeout 180s hai lần liên tiếp (xem §6 Giới hạn). Không kết luận v8.5 hỏng ở 900: vòng re-QC trước đã đo v8.5 đúng 18/18 mốc ở 900/1440 bằng chuột thật; fix ở 900 đo đúng 2 vòng. Ghi rõ là thiếu sót đo, không phải finding sản phẩm.
- Kết luận baseline: v8.5 không drift → F-R1 là lỗi riêng của v8.6 pre-fix, fix đã hết, không phải lỗi tiềm ẩn.

## 3. Hồi quy đầy đủ (fix file, md5 037b205f…)

0 pageerror / 0 console error trong cả 3 lần chạy chính (`req2-fix-*.json`).

| Mục | 1440 | 900 | 390 |
|---|---|---|---|
| Load: hero 0–0 lúc tải | ✓ | ✓ | ✓ |
| Load: FT "MU 1 – 0 ARS" | ✓ | ✓ | ✓ |
| Load: clock | 21:12 | 21:12 | 21:12 |
| Không tràn ngang (overflowX) | 0 | 0 | 0 |
| Events MAIN (`.event` visible) | 3/3 | 3/3 | 3/3 |
| Events FULL sau bấm "Xem đủ timeline (50)" | 50/50 + caption "Đang hiện 50/50 sự kiện — toàn bộ timeline." | 50/50 + caption | 50/50 + caption |
| Squads: "22 PLAYERS SHOWN" | ✓ (22 rows) | ✓ (22 rows) | ✓ (caption 22; xem chú thích) |
| Seek 30 → hero 1–0 / clock 21:41 | ✓ | ✓ | ✓ |
| F4-NB1 nhãn tốc độ tối đa không cắt | short 49/49, 68/68 | full 16/16, 399/399 | short 32/32, 144/144 |
| Press 0.97 (chip) | ✓ 0.97 (filter chip "Tất cả 50") | ✓ 0.97 (toggle chip) | ✓ 0.97 (toggle chip) |
| Press 0.97 (mapcard) | ✓ 0.97 @150ms + @900ms | ✓ 0.97 @150ms + @900ms | ✓ 0.97 @150ms + @900ms |
| R-73 bước 1 (✓ + shape) | ✓ | ✓ | ✓ |
| R-73 bước 2 (roll count) | ✓ roll-up +0/+80ms | ✓ | ✓ |
| R-73 bước 4 (overlay fw 700/400) | ✓ | ✓ | ✓ |
| Motion C7 (goal glow) | ✓ v83GoalGlow, visible sau seek | ✓ | ✓ |
| Reduced-motion | ✓ PASS (xem §3.1) | — (chỉ đo 1440) | — |
| GOL contrast | 4,83:1 (trắng trên #dc2626) | 4,83:1 | 4,83:1 |

Chú thích:
- **Clock lúc tải 21:12** (thay vì 21:11): autoplay chạy trong lúc file 12MB parse dưới SwiftShader (~1 phút wall-time). Đã biết từ fixReport, không phải lỗi fix; seek 30 → đúng 21:41 ở cả 3 viewport chứng minh ánh xạ thời gian đúng.
- **Squads 390 "rows 27":** selector đếm `.tabulator-row, [class*=sq-row], tbody tr` đếm thừa 5 dòng ở mobile (header/nhóm). Số liệu chuẩn là caption "22 PLAYERS SHOWN" — đúng 22. Đây là lỗi probe, không phải lỗi sản phẩm.
- **F4 ở 390/900 nằm dưới fold** (nhãn short/full ở y≈1090 @390, y≈980 @900 — phải cuộn mới thấy) nhưng scrollH=clientH, scrollW=clientW: không cắt. Ghi làm finding không chặn F-NB-R2-4.
- **R-73 bước 5/6:** không đo lại trong vòng này (re-QC đã verify vắng mặt là đúng). Ghi rõ là khoảng trống đo, không phải finding.

### 3.1 Reduced-motion (1440, context `reducedMotion: 'reduce'`)

`req2-reduced-1440.json`, ảnh `req2-fix-1440-reduced.png`. **PASS:**
- body class `v65-enter v83-no-motion`; toggle đọc "Motion: Tắt".
- phase-dot `::after` animation `none`; goal-glow animation `none`; skeleton `::after` animation `none`.
- 0 pageerror.
- (pillAnim không locate được selector — không tính là fail; các animation chính đều `none`.)

### 3.2 R-73 chi tiết (đo độc lập, `probe3.mjs` / `probe5.mjs`)

- Bước 1 — trạng thái đọc được bằng màu + HÌNH DẠNG: `.mapcard.selected .cardhead::before` content `"✓"`, màu `rgb(0, 230, 138)`, font-weight 700 — cả 3 viewport. (Lưu ý probe: lần đầu đo nhầm `::before` của chính article `.mapcard.selected` → "none"; ✓ nằm trên `.cardhead::before`, đúng như re-QC mô tả.)
- Bước 2 — roll count: đổi +1 (1/7→2/7) class `v86-roll-up` tại +0ms và +80ms, hết ở settled — cả 3 viewport.
- Bước 4 — overlay: `.overlaylist button.active` font-weight 700 (Team shape 3D / Ball trail 3D / Labels), inactive 400 (Follow ball) — cả 3 viewport.
- Press: chip 0.97 giữ ở 150ms và 900ms; mapcard 0.97 giữ ở 150ms và 900ms. Ở 900, lần đo đầu đọc transform identity vì animation entrance `v65Rise` đang chạy đè lên press scale — đo lại sau khi animation xong thì 0.97. Đây là hành vi đo, không phải lỗi sản phẩm (re-QC cũng ghi chú `v65Rise` 0.985 khi release).

## 4. Kiểm riêng các chỗ fix Impeccable đã đụng

| Chỗ sửa | Cách đo độc lập | Kết quả |
|---|---|---|
| Strip squad chữ 10px→12px | computed style 22/22 `.sk-dot` = 12px; strip overflow 0; bắt skeleton lúc tải (1,5s sau commit): 8 dot đầu visible, 12px | ✓ PASS. Tên vẫn cắt 4 ký tự (Lamm/Mazr/Ligt/Yoro…) — là thiết kế strip, fix không đổi truncation, chỉ đổi cỡ chữ. |
| Skeleton loading | `#stage-skeleton::after` animation `none`, content `""`, nền gradient sọc tĩnh; chuỗi "Đang tải…" có trong file (3 lần: "Đang tải mô hình 3D…" ×2, "Đang tải…" ×1); skeleton display block lúc tải, display none sau tải | ✓ PASS — trạng thái loading còn nguyên, chỉ mất shimmer vô hạn. |
| Dot active tĩnh | `.phase-seg.active::after` animation `none`, background mint; active còn viền + glow + fill + tên màu | ✓ PASS — đọc rõ trong ảnh load cả 3 viewport. |
| FT summary (inset shadow thay border-top) | computed: borderTop 1px, radius 18px, boxShadow có `inset`; mắt thấy ảnh analysis 1440: mép trên card FT có viền mint liền mạch, trông như accent có chủ đích | ✓ PASS. |
| Eyebrow sentence case | `.eyebrow--sentence` textTransform `none`, letterSpacing `normal`; mắt thấy ảnh analysis 1440: đoạn "Cửa sổ 60 s quanh bàn thắng…" sentence case, dễ đọc | ✓ PASS. |
| `--color-dim` #7d828a→#8a9099 | computed `#8a9099` ở cả 2 block `:root`; contrast 5,02:1 (tính lại từ màu) | ✓ PASS. |

## 5. Mắt thấy (tự mở ảnh desktop + mobile)

Ảnh đã mở: `req2-fix-1440-load.png`, `req2-fix-1440-analysis.png`, `req2-probe3-1440-seek30.png`, `req2-fix-900-load.png`, `req2-probe3-900-seek30.png`, `req2-fix-390-load.png`, `req2-probe3-390-analysis.png`, `req2-probe3-390-seek30.png`, `req2-vis-390-seek30b.png`, `req2-vis-1440-skeleton.png`, `req2-fix-1440-reduced.png`.

- **Desktop 1440 load:** scoreboard "MU 0 – 0 ARS 21:13"; phase card active có viền mint + glow + dot tĩnh góc phải trên; sân xanh, stripe đọc được; chip tên cầu thủ rõ (Tzolis, Rashford, Mainoo, Rice, Zubimendi, Fernandes, Šeško, Amad), không chồng nhau ở khung này; rail phải "5.21 m/s — Tốc độ tối đa · TB 1.34 · σ 1.45" đọc đủ 3 dòng, không cắt; event log "3 EVENTS · MAIN" + nút "Xem đủ timeline (50)" + filter chips đầy đủ.
- **Desktop 1440 analysis:** counter "3 / 7"; FT summary "MU 1 – 0 ARS", "Bàn thắng duy nhất: Benjamin Šeško · 21:41 · đánh đầu từ phạt góc"; metric xG 0.21, Rashford 174.4 m, "2 sút · 1 bàn · tốc độ tối đa 5.21 m/s (Jurriën Timber)", "MU 801.1 m · ARS 907.3 m"; footer sentence case đọc dễ. Không tràn, không cắt.
- **Desktop 1440 seek30:** hero "MU 1 – 0 ARS 21:42"; event log chuyển "50 EVENTS · FULL", nút "Thu gọn: MAIN (3)", caption "Đang hiện 50/50 sự kiện"; phase detail "Chuyển trạng thái tấn công … 301/601 frame"; card "BÀN THẮNG — Šeško". Nhãn cầu thủ sau bàn thắng chồng nhau (Šeško/Mainoo/Fernandes/Havertz sát nhau) — có từ trước, xem F-NB-R2-3.
- **900 load/seek30:** như 1440 thu nhỏ; sân + chip rõ; seek30 hero 1–0, chip đọc được (Ligt, Mazraoui, Baleba, Rashford, Eze, Rice, Tzolis, Šeško, Mainoo, Fernandes, Havertz, Saka, Amad, Timber, Zubimendi).
- **Mobile 390 load:** scoreboard 0–0, phase card mint, sân + chip rõ (Tzolis, Mainoo, Rice, Rashford, Zubimendi, Šeško, Fernandes, Amad); seek bar + "Next goal →" đầy đủ. Tab "Analysis" không thấy trong tab bar (phải vuốt ngang) — xem F-NB-R2-2.
- **Mobile 390 analysis:** counter "2 / 7", card "Ball path" được chọn có **✓ mint ở góc trái trên** (mắt thấy rõ), toast "Ball path · Bóng engine 601 frame" khớp counter + selected — triệu chứng F-R1 (toast lệch selected) đã hết.
- **Mobile 390 seek30:** hero "MU 1 – 0 ARS 21:45", phase card mint. Ảnh chụp đầu (`req2-probe3-390-seek30.png`) có vùng sân 3D đen trống; chụp lại không freeze (`req2-vis-390-seek30b.png`) thì sân render bình thường, cầu thủ rõ — kết luận là artifact chụp transient, xem §6.
- **Skeleton lúc tải (1440):** bắt được skeleton đang hiển thị (display block, 757×805); trang đã load xong phía sau. Strip dot 12px đo bằng computed style (không locate được bằng mắt trong ảnh vì dot nằm sau canvas/khỏi khung — ghi rõ giới hạn).

## 6. Findings

### Chặn: KHÔNG CÓ.

### Không chặn

- **F-NB-R2-1 — Nút `.analyst-launch` không có press scale.** Bằng chứng: giữ chuột 150ms và 900ms ở 1440, transform `matrix(1, 0, 0, 1, 0, 0)` cả hai mốc, animation `none` (`req2-probe5-1440.json`). Trong khi chip filter "Tất cả 50" cùng viewport giữ 0.97 cả hai mốc. Phạm vi press của v8.6 theo NOTE.md §Press + bảng re-QC chỉ đo chip/KPI/mapcard; nút này ngoài phạm vi đã đo, không có claim nào bao nó. Không phải regression (v8.5 không có press). Parent/ba quyết có đưa vào scope v8.7 hay không. Tái hiện: mở file 1440 → tab Events → giữ chuột lên "◎ 50 ANALYST LENSES" → đọc computed transform.
- **F-NB-R2-2 — Tab "Analysis" không thấy trong tab bar ở 390** (chỉ thấy Match/Events/Squads/Stats; Analysis nằm ngoài mép phải, phải vuốt ngang). Bằng chứng: `req2-fix-390-load.png`. Có từ trước (re-QC v8.5 ghi nit tương tự ở 360 cho tab Stats). Tab bar cuộn ngang được nên vẫn tới được. Không chặn.
- **F-NB-R2-3 — Chồng nhãn 3D sau bàn thắng (có từ trước).** Bằng chứng: `req2-probe3-1440-seek30.png` — Šeško/Mainoo/Fernandes/Havertz chồng nhau quanh vòng tròn giữa sân; Saka/Amad nửa bị cắt ở mép dưới khung 1440. Re-QC đã ghi. Fix Impeccable không đụng.
- **F-NB-R2-4 — Nhãn F4 nằm dưới fold ở 390/900** (y≈1090 @390, y≈980 @900) — phải cuộn mới thấy, nhưng không cắt (scrollH=clientH, scrollW=clientW). Không chặn.
- **F-NB-R2-5 — Deferred (đã biết từ fixReport, không đo lại):** `.event-marker`, `#v65-state`, `.noUi-value-sub` vẫn 10px nhưng static engine không flag (JS-render/vendor). Ghi lại làm deferred cho vòng sau, không phải finding mới của vòng này.

### Giới hạn đo (headless + môi trường) — phải đọc cùng verdict

- **Renderer wedged sau seek:** ở cả 3 viewport, click "21:41" làm renderer process treo (CPU ~120–135%) trong 2–4 phút; screenshot và evaluate sau đó timeout. Khắc phục bằng poll 3s/lần tới 150s + freeze lúc chụp + retry — seek30 đo được đầy đủ cả 3 viewport (hero 1–0, clock 21:41). Đây là hành vi SwiftShader + RAM thấp, không phải lỗi sản phẩm đã chứng minh được (re-QC đo seek30 bình thường; fix file load/seek đều xong). Nhưng nếu ba mở trên Find N5 mà seek tới bàn thắng bị đơ thì đây là dấu hiệu cần xem lại — QC headless không chứng minh được trên thiết bị thật.
- **Một khung sân đen transient ở 390** (`req2-probe3-390-seek30.png`): vùng 3D đen trống trong 1 lần chụp có freeze. Chụp lại không freeze (`req2-vis-390-seek30b.png`) render bình thường; 900/1440 seek30 cũng bình thường. Kết luận: artifact chụp lúc RAM cạn, không tái hiện → không phải finding. Nếu tái hiện trên máy thật thì mở lại.
- **Chạy 390 full bị kill sau mục F4** (nghi OOM, không log lỗi): dữ liệu FR1 đã ghi tăng dần nên không mất; phần full regression 390 hoàn tất bằng probe2/3/4 (`req2-probe3-390.json`, `req2-probe4-390.json`).
- **v85-900 không đo lại được** (goto timeout 180s ×2). v85-1440 đo lại đúng 9/9 (×2 lần). Re-QC vòng trước đã đo v8.5 đúng 18/18 ở 900/1440.
- **Safe-area = 0** (headless không có notch); click JS-dispatched ≠ chuột thật ở các bước JS-click (chỉ bước card 4 + ±1 dùng chuột thật); số đo nhãn là snapshot theo camera đang chạy; frame đóng băng làm IO không giao nếu gặp (đã xử lý bằng poll + đọc trực tiếp).
- **Đồng hồ lúc tải 21:12–21:13** thay vì 21:11 (autoplay trong lúc parse 12MB dưới SwiftShader) — đã biết, không phải lỗi.
- **R-73 bước 5/6** không đo lại (re-QC đã verify vắng mặt là đúng).
- VM 2 CPU / 7,7GB RAM; free RAM có lúc chỉ ~130–170MB khi nhiều agent chạy browser — là nguyên nhân chính của các timeout/treo trong vòng này, không phải lỗi sản phẩm.

## 7. Phương pháp (độc lập)

- Script tự viết từ đầu trong thư mục này, không dùng script/JSON/số đo của bên build/sửa (chỉ dùng fixReport + re-QC làm gợi ý cần kiểm chứng — và đã bắt được 2 chỗ gợi ý sai: selector `.ev` (đúng là `.event`) và `::before` của article (đúng là `.cardhead::before`); selector `.ev-log` trong runner đầu cũng sai, đã sửa bằng recon DOM).
- Runner chính `reqc2-run.mjs` (1 viewport/lần chạy, ghi JSON tăng dần sau FR1 và sau full, log timestamp từng section, timeout 60s + retry khi chụp, freeze animation chỉ lúc chụp). Probe bổ sung: `probe2.mjs` (FULL toggle/press/R-73/skeleton/seek), `probe3.mjs` (recon + đo lại đã sửa selector), `probe4.mjs` (cây DOM events/chip/F4), `probe5.mjs` (press chip 1440), `v85base.mjs` (baseline v8.5), `rm.mjs` (reduced-motion), `vis.mjs` + `skel.mjs` (visual cuối + skeleton lúc tải).
- Playwright tại `/home/hatch/tools/pw/node_modules/playwright`, headless-shell chromium-1243, `--disable-gpu --disable-dev-shm-usage --no-sandbox`, file:// URL.
- Trong vòng này đã kill đúng PID nhiều lần khi renderer wedged (không dùng `pkill -f`).

## 8. Evidence (cùng thư mục `qc-independent-reqc2/`)

- Báo cáo này: `QC-REQ2-INDEPENDENT.md`
- Impeccable tự chạy: `impeccable-req2-detect.json` (exit 0, 2 advisory)
- Runner chính: `reqc2-run.mjs`, JSON `req2-fix-1440.json`, `req2-fix-900.json`, `req2-fix-390.json` (+ `.err` log từng lần chạy)
- Probes: `probe2.mjs`, `probe3.mjs`, `probe4.mjs`, `probe5.mjs`, `v85base.mjs`, `rm.mjs`, `vis.mjs`, `skel.mjs`, `recon2.mjs`
- JSON probe: `req2-probe-390.json`, `req2-probe3-390.json`, `req2-probe3-900.json`, `req2-probe3-1440.json`, `req2-probe4-390.json`, `req2-probe5-1440.json`, `req2-v85-baseline.json`, `req2-reduced-1440.json`, `req2-vis.json`
- Ảnh (18): `req2-fix-{1440,900,390}-{load,analysis}.png`, `req2-fix-1440-reduced.png`, `req2-probe3-{1440,900,390}-seek30.png`, `req2-probe3-{1440,900,390}-analysis.png`, `req2-probe-390-load.png`, `req2-v85-1440-load.png`, `req2-vis-390-seek30b.png`, `req2-vis-390-strip.png`, `req2-vis-1440-strip.png`, `req2-vis-1440-skeleton.png`
- Script monolithic cũ `reqc2.mjs` đã bỏ (treo ở full regression 1440, không dùng kết quả của nó).
