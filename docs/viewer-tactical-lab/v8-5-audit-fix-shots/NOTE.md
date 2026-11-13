# NOTE vòng v8.5 — sửa theo audit bộ chuẩn UI/UX (David Mraz mẻ 2, R-UIUX-50→68)

> Lệnh ba 2026-11-06 22:25 ("Ok" sau đề xuất sửa thành v8.5). File mới, QC độc lập,
> KHÔNG đụng v8.4. Trạng thái: ☐ Not done (chưa QC độc lập, chưa green_bug_free).
>
> Base: `tactical-lab-matchviewer-real-v8-4-lessons.html`, md5
> `e04a099cf3bd9a83f9fc5ed639b6398b` (verify lại trước build; đổi thì dừng).
> Bộ chuẩn: `~/workspace/instruction/docs/execute/FEAgent/skills/KY-NANG-UI-UX-20-VIDEO.md`
> (DRAFT, ☐ Not done — các fix là khuyến nghị theo draft, 0 chặn).
> Audit: `~/workspace/your_files/v8-4-lessons-shots/AUDIT-UI-UX-STANDARD.md`
> (9 vi phạm: 7 nên sửa + 2 gợi ý, 1 pass R-UIUX-63, 9 không áp).
> Builder: `~/workspace/build_v85.py` (chạy lại cho cùng kết quả).
> Tokens: registry `~/workspace/SoccerAnalystAI/viewer-tokens/tokens-v7.json` — KHÔNG sửa
> (v8.5 không thêm giá trị visual mới, chỉ dùng lại `var()` có sẵn).
> Dữ liệu: `~/workspace/SoccerAnalystAI/soccertrack-data/engine-window-v3.json` — KHÔNG đổi,
> KHÔNG đụng engine, KHÔNG bịa số (mọi lớp thông tin thêm đều tính từ DATA lúc chạy).

## §0. Sơ đồ vùng màn hình chính — VẼ TRƯỚC KHI VIẾT CODE (R-UIUX-50 + R-UIUX-55)

Màn hình chính = tab Match (`#tab-match`) + summary luôn hiện dưới tab (`.ft-summary`).
Các vùng (theo audit §5, ưu tiên 6):

```
DESKTOP >1100px — 1 grid duy nhất (#tab-match), 3 cột: minmax(0,1fr) 205px 240px
┌───────────────────────────────────┬──────────┬──────────┐
│ hero  (hero-score: tỉ số + giờ +  │          │          │
│        người ghi bàn)             │          │          │
├───────────────────────────────────┴──────────┴──────────┤
│ phase (phase-bar: 3 phase)                              │
├───────────────────────────────────┬──────────┬──────────┤
│ stage (sân 3D #stage)             │ insight  │ rail     │
│                                   │ (phase   │ (event   │
│                                   │  title,  │  log 50  │
│                                   │  metric, │  events) │
│                                   │  alert,  │          │
├───────────────────────────────────┤ overlays)│          │
│ transport (play/seek/speed)       │          │          │
├───────────────────────────────────┴──────────┴──────────┤
│ veo (Veo timeline bar, JS chèn sau .transport)          │
└─────────────────────────────────────────────────────────┘
+ .workspace (1 cột): "match" / "summary" — summary = .ft-summary

grid-template-areas (desktop):
  "hero hero hero" "phase phase phase" "stage insight rail"
  "transport transport rail" "veo veo veo"
```

```
MOBILE ≤1100px — cùng 1 grid, 1 cột, xếp dọc theo thứ tự đọc:
  "hero" "phase" "stage" "insight" "transport" "rail" "veo"
  (đúng thứ tự v8.4 đã có: sân → insight → transport → rail; main = stage,
  vùng lớn nhất; không sidebar nên không cần đủ 6 vùng — đúng ngoại lệ R-50)
```

Quyết định cấu trúc (ghi rõ để QC đối chiếu):
- **Flatten thật, không grid lồng nhau:** v8.4 có 2 wrapper trung gian (`.engine-row` >
  `.engine.panel` > stage/insight/transport + `#match-rail-slot` > rail). v8.5 bỏ cả 2
  wrapper khỏi HTML (CSS cũ của chúng thành dead code, builder XÓA luôn 4 rule đó);
  stage/insight/transport/`#match-rail-slot` thành con trực tiếp của `#tab-match`.
  JS không tham chiếu `.engine`/`.engine-row`/`#engine-y` (đã grep: 0) nên không vỡ JS;
  `showTab` vẫn di chuyển `#eventRail` giữa `#match-rail-slot` và `#events-tab-slot`.
- **Giữ nguyên hình học desktop v8.4:** stage+insight dính nhau không khe (column-gap:0
  giữa 2 cột đầu, insight giữ border-left làm vách ngăn); rail cách 16px nhờ
  `margin-left` trên `#match-rail-slot` (không dùng column-gap chung vì sẽ tách
  stage/insight ra); transport chỉ rộng bằng stage+insight (span 2 cột đầu),
  rail span 2 hàng. Panel `.engine` cũ được tái tạo bằng border+radius trên 3 ô
  (stage: radius trên-trái; insight: radius trên-phải; transport: radius dưới).
- **Veo bar:** JS chèn sau `.transport` nên sau flatten nó thành con trực tiếp của
  `#tab-match` → gán `grid-area:veo` bằng CSS (`#veoBar{grid-area:veo}`).
- **Không đặt `display` lên `#tab-match`:** `.tab-panel[hidden]{display:none}` phải
  thắng để tab ẩn thật — v85 chỉ đặt areas/columns/gap (display:grid đã có từ
  `.tab-panel`); specificity ID sẽ phá `[hidden]` nếu ghi `display:grid` vào rule ID.
- **1 điểm gãy chính: 1100px** (rail rớt xuống 1 cột). Các mốc khác GIỮ LẠI với lý do
  nội dung thật (audit cho phép):
  - `480px`: stage-top (tag + select camera) tràn ở ≤480 → ẩn `#camera-label`,
    thu stage 430→340px; lý do nội dung: hàng điều khiển sân không đủ chỗ.
  - `560px`: v82 mobile simplification (phase-bar chỉ hiện seg active, ẩn ring);
    lý do nội dung: 3 seg phase ở ~110px/seg thì tên bị cắt, chỉ seg active mới đọc được.
  - Các `@media(max-width:1100px)` còn lại đều là cùng 1 điểm gãy chính, không tính là
    mốc riêng.

## §1. Bảng pattern cuộn — 1 app, 1 bảng (R-UIUX-62 + R-UIUX-58)

Mô tả bằng 4 thuộc tính (snap-type + hướng + align + item đều/không). Ghi cả vào
comment đầu `<style id="v85-audit-fix">` để QC đối chiếu code.

| # | Vùng | Pattern (tên đúng) | Chế độ | Ghi chú |
|---|---|---|---|---|
| S1 | `.tabbar-inner` | `x free scroll, align none, items uneven` | free | 5 tab, bề rộng không đều (nhãn dài ngắn khác nhau); scrollbar ẩn; thêm fade mép phải (V7) |
| S2 | `#events` | `y free list, no snap, items uneven` | free | List dọc 3/50 dòng, `max-height` + `overflow-y:auto`; snap từng dòng sẽ chặn đọc |
| S3 | `.matrix-scroll` | `x free scroll, align none, table` | free | Bảng matrix `min-width:560px`; cuộn tự do để so sánh cột |
| S4 | `.map-scroll` | `x mandatory, align start, items even` | **snap** | DUY NHẤT vùng snap: 7 `.mapcard` 260px đều nhau; `scroll-snap-type:x mandatory` + `scroll-snap-align:start` (đã đúng từ v8.4, giữ nguyên) |
| S5 | `.modal .modal-backdrop` | `y free scroll, no snap` | free | `.modal{overflow:auto}` dọc; không snap |
| S6 | `#seekSlider` / `.veo-slider-wrap` | không phải vùng cuộn (slider kéo) | — | Không có trong bảng pattern cuộn; ghi để khỏi nhầm |

- **Snap mode vs free mode (R-58):** chỉ S4 là snap mode (carousel, mỗi vuốt 1 item);
  S1/S2/S3/S5 là free mode. Mọi snap trong app dùng chung timing/easing: chỉ có 1 vùng
  snap nên dùng chung timing native của trình duyệt + `scroll-behavior:smooth` cho nhảy
  có lập trình; không có easing riêng từng chỗ (không còn chỗ snap thứ hai để lệch).
- **Indicator (R-56):** theo snap event thật (`IntersectionObserver`, threshold 0.6,
  root = `#maps`), KHÔNG đoán bằng scroll offset thô; hiển thị `x / 7` ngay trong vùng
  Maps (cạnh "Swipe to explore →"); vuốt cũng cập nhật, không chỉ khi bấm.
  Best tính bằng đo tỉ lệ hiển thị thật của mỗi card (`getBoundingClientRect`
  trong callback IO — đo trực tiếp trên màn hình, không phải scrollLeft) để
  tránh split-delivery ở lần giao đầu (xem §4, mục IO-fix).

## §2. Danh sách fix theo ưu tiên (audit §5) — trạng thái sau build

| # | Rule | Fix | Đo bằng gì | Trạng thái |
|---|---|---|---|---|
| 1 | R-51 List & Detail | Tab Squads: `.squad-layout` 2 pane (list trái + `#squad-detail` phải 360px, sticky) ở ≥1100px; bấm dòng → detail đổi tại chỗ, list giữ scroll; <1100px giữ modal; bấm cầu thủ trên sân 3D vẫn modal | Probe: bấm 3 dòng liên tiếp ở 1440, detail đổi + `scrollTop` list không đổi + modal không mở; ở 390 modal mở, pane ẩn | ✅ HẾT — 1440: detail Lammens → Mazraoui → de Ligt, pane có Locate + Close; 390: modal mở, pane ẩn, `#teams` hash không đổi |
| 2 | R-52 Container Queries | `container-type:inline-size` lên `.kpi-card`, `.metric`, `.player-stat`, `.ft-summary`; `@container` 3 mốc MINI <240 / STANDARD 240–389 / EXPANDED >389 (đúng tên rule); metric rail 205px tự gọn (nhãn ngắn, không cắt "…") | Probe: nhãn metric rail 1440 không còn "…"; kpi-card trong container hẹp tổng hợp → MINI (note ẩn); 900px → EXPANDED; grep `@container` > 0 | ✅ HẾT — 1440: short label "Tốc độ tối đa · TB 1.34" hiện, full ẩn, không cắt; synthetic MINI 200px → note/hint ẩn, value 20px; EXPANDED 420px → note/hint hiện, value 28px; 900 rail full-width → EXPANDED, không cắt; KPI thật 900 = 205px → MINI (note ẩn) |
| 3 | R-56 Scroll Snap indicator | Counter `x / 7` trong vùng Maps + `IntersectionObserver` threshold 0.6; giữ `mandatory` + `align:start` + reduced-motion tắt smooth | Probe: vuốt/scroll tới card 4 → counter "4 / 7" + `.selected` theo; bấm card → counter đổi | ✅ HẾT — 1440: ban đầu "1 / 7", tới card 4 → "4 / 7" (selected 3), tới max → "4 / 7" (đúng: max scroll hiện card 3–6); 900: "4 / 7" → max "5 / 7"; 390: "4 / 7" → cuối "7 / 7" (selected 6). Xem thêm mục IO-fix ở §4 (fix split-delivery, md5 mới `09b58b43…`) |
| 4 | R-54 Expanding Bento | 4 `.kpi-card` bấm được (role=button, aria-expanded); mở rộng `span 2` trong grid + thêm 1 lớp thông tin tính từ DATA (2 cú sút + xG từng cú; chuyền MU/ARS; top 3 quãng đường); bấm lại thu về; mobile 1 cột: mở rộng + cuộn tới card | Probe: bấm card xG → mở rộng tại chỗ, lớp thêm hiện, bấm lại thu; reduced-motion tắt motion | ✅ HẾT — 1440: card xG `span 2`, thêm 3 dòng (Bruno 21:30 xG 0.06; Šeško 21:41 xG 0.15; Tổng xG 0.21), hint "－ Thu lại", bấm lại thu; 390: mở rộng + `span 2` trong grid 1 cột, thu về được; reduced-motion: extra animation none |
| 5 | R-62 + R-58 | Bảng pattern §1 (note + comment CSS); fade mép phải `.tabbar-inner` ở 390 (overlay gradient + JS ẩn khi hết tab/không tràn) | Screenshot 390 thấy fade + vuốt tới được tab Analysis; bảng đủ 5 vùng + chế độ | ✅ HẾT — 390: tabbar scroll được (scrollW 484 > clientW 390), fade ON opacity 1; vuốt tới cuối (scrollLeft 94) → Analysis hiện đủ (right 374 ≤ 390), fade tắt; 1440/900: không tràn, fade tắt, Analysis hiện đủ (right 1344 / 884) |
| 6 | R-50 + R-55 | Sơ đồ vùng §0 (vẽ TRƯỚC code) + 1 grid `#tab-match` với `grid-template-areas` có tên; `.workspace` areas `"match" "summary"`; 1 điểm gãy 1100px; 480/560 giữ có lý do (§0) | grep `grid-template-areas` > 0; screenshot dưới/trên 1100px đúng thứ tự, main lớn nhất | ✅ HẾT — grep: 5 `grid-template-areas`; 1440: areas đúng, gridCols 771px 205px 240px; 900/390: 1 cột `"hero" "phase" "stage" "insight" "transport" "rail" "veo"`, gridCols 868px / 358px; mắt thấy 1440: hero/phase/3 cột stage-insight-rail đúng |
| 7 | R-53 Bento Skyline (gợi ý) | **KHÔNG ÁP — đo rồi, không cải thiện thật.** Xem §3 | Đo lề 1440 (§3) | Không áp, có lý do |
| 8 | R-58 (gộp ưu tiên 5) | Ghi rõ trong bảng §1: S4 = snap mode, còn lại = free mode; 1 timing/easing chung | Bảng §1 + code | ✅ HẾT — bảng §1 đủ 6 dòng (S1–S6, gồm S6 ghi rõ không phải vùng cuộn); chỉ S4 snap, còn lại free; 1 timing native + `scroll-behavior:smooth` |

Không đụng: R-63 (đã pass — modal cầu thủ giữ nguyên thứ tự đọc, chỉ tái dùng HTML
của nó cho pane detail); 9 rule không áp (R-57/59/60/61/64/65/66/67/68 — lý do như audit §4).

## §3. R-53: quyết định KHÔNG áp Ultra — đo thật ở 1440

- Container khóa `--layout-container-max:1280px` → ở viewport 1440, lề mỗi bên
  (1440−1280)/2 = **80px** (~5,6% mỗi bên). Ngưỡng fail của rule là "khoảng trắng lớn"
  / hero méo — 80px không tới mức đó (so: lề 80px ≈ 1 cột insight 205px chia 2,5).
- Màn lớn nhất thật của ba là laptop 1440 + Find N5 390 (STATE.md: desktop 1440 là
  sân khấu chính); không có màn Ultra (>1600) trong thực tế dùng.
- Thêm breakpoint Ultra + khối skyline lúc này chỉ lấp 80px lề bằng 1 khối dọc mới —
  khối đó không có trục dọc đáng neo sẵn (timeline 60s đã có dạng ngang ở Veo bar;
  tháp số liệu phase chỉ có 3 phase, không đủ cao làm trục) → vi phạm chính Conditions
  của rule ("không thêm khối dọc chỉ để lấp chỗ trống").
- Kết luận: giữ cap 1280, KHÔNG thêm `@media(min-width:...)`, KHÔNG thêm khối skyline.
  (Số đo lề xác nhận lại bằng probe ở §4.)

## §4. Số đo verify

Probe: `verify-v85.mjs` (Playwright, `~/tools/pw`), chạy tách theo viewport
(trang 12 MB + SwiftShader, mỗi viewport ~4–5 phút). Mỗi số dưới đây ghi kèm
md5 file v8.5 lúc đo — số đo theo md5, không gộp chung.

### 4.1. Probe đầy đủ 390/900/1440 — md5 `107f6b67e2c3ce34760ffc50f0dfac8e`

| Hạng mục | 1440 | 900 | 390 |
|---|---|---|---|
| pageerror / console error | 0 / 0 | 0 / 0 | 0 / 0 |
| Tràn ngang / topbar full-bleed | không / đủ 1440 | không / đủ 900 | không / đủ 390 |
| MAIN / FULL | 3 / 50 | 3 / 50 | 3 / 50 |
| Squad | 22 | 22 | 22 |
| FT lúc tải / sau seek 30 | MU 1 – 0 ARS / MU 1 – 0 ARS | như 1440 | MU 1 – 0 ARS / MU 1 – 0 ARS |
| Hero lúc tải | 0–0 / 21:11 | 0–0 / 21:11 | 0–0 / 21:11 |
| Seek 30 → hero | 1–0 / 21:41, progress 3/3 | 1–0 / 21:41, progress 3/3 | 1–0 / 21:41, progress 3/3 |
| GOL contrast | 4.83 (≥4.5) | 4.83 | 4.83 |
| Nhãn 3D cắt (topSafe 64) | 0 | 0 | 0 |
| Grid `#tab-match` | 771px 205px 240px, areas đúng | 1 cột 868px | 1 cột 358px |
| xG | 0.21 · "0.06 + 0.15 · 2 sút (MU 2 · ARS 0) · TB 0.105/sút" | như 1440 | như 1440 |
| Map counter ban đầu / tới card 4 / tới max | 1 / 7 · 4 / 7 (selected 3) · 4 / 7 (đúng: max scroll hiện card 3–6) | 1 / 7 · 4 / 7 · 5 / 7 (selected 4) | 1 / 7 · 4 / 7 · 7 / 7 (selected 6) |
| KPI xG mở rộng | span 2, thêm 3 dòng, thu về được | — | span 2, thu về được |
| Container queries | — | KPI thật 205px → MINI (note ẩn); metric rail → EXPANDED, không cắt | MINI 200px → note/hint ẩn, value 20px; EXPANDED 420px → note/hint hiện, value 28px; FT dl 2 cột |
| Motion | toggle Bật mặc định (body không `.v83-no-motion`) | — | reduced-motion 1440: map scroll-behavior auto, goal-glow animation none, KPI extra animation none |

### 4.2. Re-verify tabbar sau fix `min-width:max-content` — md5 `edb6b8ea9093f51521216884f7413248`

1440: canScroll false, fade tắt, Analysis hiện đủ (right 1344). 900: như 1440
(right 884). 390: canScroll true (scrollW 484 > clientW 390), fade ON opacity 1;
vuốt tới cuối (scrollLeft 94) → Analysis hiện đủ (right 374 ≤ 390), fade tắt.
0 pageerror cả 3 viewport.

### 4.3. Probe đầy đủ 390 trên file cuối (trước IO-fix) — md5 `edb6b8ea…`

File `verify-v85-390-final.json`: 0 error, không tràn ngang, topbar 390,
grid 1 cột 358px, MAIN 3 / FULL 50, squad 22, FT MU 1 – 0 ARS lúc tải + sau
seek, hero 0–0/21:11 → seek 30 = 1–0/21:41 progress 3/3, GOL 4.83, 0 nhãn cắt,
metric short "Tốc độ tối đa · TB 1.34" hiện không cắt, map "1 / 7" → card 4
"4 / 7" → cuối "7 / 7", KPI xG mở rộng/thu về, MINI/EXPANDED đúng, tabFade
canScroll true + fade ON → cuối fade OFF.

### 4.4. Stripe sân (hồi quy v8.3/v8.4) — ảnh pitch sạch, script `stripe-v85.py`

`v85_stripe.json`: 1440 min ratio **2.46**, 900 min **2.47**, 390 min **2.65** —
tất cả các hàng ≥1.5 (v8.4: 1,62–2,14). Xanh chiếm ưu thế mọi hàng (min G−R:
1440 = 27.9, 900 = 41.5, 390 = 15.1 ở hàng 0.15 — hàng này cắt vùng tối trên
cùng của stage). Hàng 0.85 ở 390 invalid (vùng legend tối, script bỏ qua như
QC84). Sân xanh tươi, stripe đọc được.

### 4.5. IO-fix — counter "x / 7" lúc tải (split-delivery)

- **Phát hiện:** ảnh sạch tab Analysis 1440 (lượt chạy `v85_cleanshots.mjs`,
  md5 `edb6b8ea…`) cho counter **"2 / 7"** (card Ball path được chọn), trong
  khi probe đầy đủ đo "1 / 7" ở cả 3 viewport. Lần giao đầu của IO có thể
  tách thành nhiều callback → map tỉ lệ thiếu card 0 khi callback đầu chỉ
  chứa card 1 (race, không tái hiện ổn định — test race 3 lượt bị timeout
  300s do tải trang chậm, không kết luận được).
- **Fix (builder, md5 mới `09b58b43fe8e4e2549df571b9f00b45d`):** IO vẫn là
  trigger (snap event); khi tính best thì đo lại tỉ lệ hiển thị thật của mỗi
  card bằng `getBoundingClientRect` trong callback (đo trực tiếp trên màn
  hình, không đoán từ scrollLeft) → chọn đúng card trái nhất hiện đủ, không
  phụ thuộc thứ tự giao entries. Khi tab ẩn, rect = 0 → không cập nhật sai.
- **Verify fix:** script `/tmp/v85_iofix.mjs` — 3 lượt tải 1440 + 1 lượt 390,
  lấy mẫu counter 5 lần sau khi bấm tab Analysis + scroll tới card 4 + tới
  max. Kết quả (md5 `09b58b43…`, 0 pageerror cả 4 lượt):
  - 1440-run1: ban đầu "1 / 7" ×5 · card 4 → "4 / 7" · max → "4 / 7" · selected 3
  - 1440-run2: ban đầu "1 / 7" ×5 · card 4 → "4 / 7" · max → "4 / 7" · selected 3
  - 1440-run3: ban đầu "1 / 7" ×5 · card 4 → "3 / 7" (*) · max → "4 / 7" · selected 3
  - 390-run1: ban đầu "1 / 7" ×5 · card 4 → "4 / 7" · cuối → "7 / 7" · selected 6
  - (*) run3 đọc "3 / 7" ở mốc 400ms giữa animation smooth-scroll tới card 4
    (counter bám vị trí cuộn thật trong lúc trượt) — trạng thái settled sau đó
    đúng ("4 / 7" ở max, selected 3). Probe đầy đủ trước đó (chờ settle) đo
    "4 / 7" ở 1440 sau khi cuộn tới card 4. Không phải lỗi.
  - **Kết luận:** counter lúc tải ổn định "1 / 7" 15/15 mẫu trên 4 lượt tải
    (trước fix: 1 lần "2 / 7" trong ảnh sạch). Fix ĐÓNG.

### 4.6. Mắt mình thấy (ảnh sạch, md5 `edb6b8ea…` — trước IO-fix, IO-fix chỉ đổi logic counter, không đổi layout)

- **1440 Analysis:** Maps gọn trong khung 1280, 4 card rưỡi hiện (card 5 cắt
  nửa ở mép phải — đúng carousel), header + select MU + "Swipe to explore →"
  + counter hiện rõ. ⚠️ Counter trong ảnh này là "2 / 7" — chính là phát
  hiện §4.5 (đã fix ở md5 mới `09b58b43…`, verify lại 15/15 mẫu "1 / 7" —
  xem §4.5).
- **1440 Squads detail:** list 22 cầu thủ trái, pane phải hiện đúng
  Benjamin Šeško (row 11 vừa bấm, hàng highlight), avatar + stats 123.6 m /
  2.13 m/s / 4.31 m/s / 0.0 m/s + energy bars 71/41/83 + "VAI TRÒ & GIỚI HẠN".
- **390 viewport:** topbar wrap 2 hàng (v82 mobile rule), tabbar hiện 4 tab
  (Analysis tràn phải — đúng thiết kế: vuốt + fade), hero MU 0–0 ARS 21:11,
  pitch labels Mainoo/Calafiori/Rashford/Zubimendi/Fernandes/Amad/Šeško/Timber
  không nhãn nào cắt.
- **390 Analysis:** Maps gọn, counter "1 / 7", chips wrap 2 hàng, card 1 hiện
  đủ, card 2 "Ball pa…" cắt ở mép phải (đúng carousel). ⚠️ Tab active là
  Analysis nhưng tabbar không tự cuộn tới tab active — tab active nằm ngoài
  khung phải (hành vi có từ v8.4, audit không liệt kê — ghi nhận, không sửa
  vòng này).
- **900 Analysis:** Maps gọn, 3 card hiện đủ + card 4 "Pas…" cắt mép phải,
  counter "1 / 7", FT "MU 1 – 0 ARS", đủ 5 tab trên tabbar.

## §5. Kết quả QC độc lập

(Chờ parent spawn QC riêng — subagent build ở depth 2 không spawn được subagent QC.
Brief QC: script đo riêng trong `v8-5-audit-fix-shots/qc-indep/`, đối chiếu lại 9 vi
phạm audit bằng đo thật, không dùng số của builder.)

## §6. Hồi quy v8.3/v8.4

- 0 nhãn 3D cắt (topSafe 64, 3 viewport); motion C7 vẫn fire đúng (goal glow +
  count-up hero + fade chuyển phase; toggle Motion Bật mặc định); reduced-motion
  vẫn tắt mặc định (1440: map scroll-behavior auto, goal-glow animation none,
  KPI extra animation none).
- Sân xanh tươi + stripe đọc được: luminance 2 dải trên ảnh thật ≥1,5 ở cả 3
  viewport (1440 min 2.46, 900 min 2.47, 390 min 2.65 — xem §4.4).
- MAIN 3 / FULL 50; seek 30 → 21:41 + 1:0; squad 22; GOL 4.83 (≥4.5:1);
  FT 1:0 lúc tải và sau seek; topbar full-bleed; không tràn ngang (docW =
  innerW ở cả 3 viewport).
- **Bug tự bắt được trong vòng này (đã sửa, ghi để QC đối chiếu):**
  1. Tab-panel max-content overflow (có từ v8.4): `.tab-panel` thiếu
     `grid-template-columns` → `.maps-section` rộng 1873px trong workspace
     1280px ở 1440, card 6–7 bị cắt, `.map-scroll` không cuộn được
     (clientWidth == scrollWidth 1868). Fix: `.tab-panel{
     grid-template-columns:minmax(0,1fr)}` — sau fix section 1229px, scroller
     cuộn được (clientW 1214 < scrollW 1868).
  2. IO tie-break: callback chỉ nhận entries thay đổi, hòa tỉ lệ 1.0 chọn
     card tùy ý → giữ map tỉ lệ mọi card, hòa lấy chỉ số thấp nhất.
  3. Tabbar squeeze ở 390: tab `flex:1 1 0` bóp còn 68px, "Analysis" tràn
     tới mép viewport nhưng `scrollWidth == clientWidth` nên không cuộn được,
     fade không bao giờ hiện. Fix: `.tabbar button{min-width:max-content}`.
  4. IO split-delivery (§4.5): counter lúc tải "2 / 7" 1 lần ở 1440. Fix:
     đo tỉ lệ hiển thị thật bằng `getBoundingClientRect` trong callback IO
     (md5 mới `09b58b43…`, đang verify lại).
- **Có sẵn từ trước, không phải hồi quy (ghi để khỏi nhầm):** cảnh báo
  Tabulator console ("Table Not Initialized…", "Find Error - No matching row
  found: 0..10" ×6 — mức warning, không phải error; đã A/B trực tiếp v8.4
  vs v8.5, cả hai đều có, số lần thay đổi theo từng lượt tải); nit thẩm mỹ
  "90NĂNG LƯỢNG V3 · FULL" thiếu khoảng trắng trong template modal/pane của
  v8.4 (không sửa vòng này).
- **Quan sát thêm (không chặn, không trong audit):** tabbar 390 không tự cuộn
  tới tab đang active (xem §4.6).

## §7. Fix sau QC độc lập FAIL — F-B1 (chặn) + NB-1 + NB-2 (vòng sửa 2026-11-07)

QC độc lập: `QC-INDEPENDENT.md` (verdict FAIL, 2026-11-06 tối → 2026-11-07 sáng).
Sửa trong `~/workspace/build_v85.py` rồi rebuild ra CÙNG file v8.5 (không tạo v8.6).
**md5 mới: `cc720c0c14f9456aabb8679635cc75b7`** (12,293,675 bytes; trước vòng sửa
`09b58b43fe8e4e2549df571b9f00b45d`). v8.4 giữ nguyên `e04a099c…` (verify trước mỗi
lần rebuild); v8.1–v8.3 giữ nguyên md5. Tokens chỉ đọc, không sửa; không đổi dữ
liệu/engine, không bịa số. Không deploy, không push, không tự QC.

### Đính chính 2 claim sai ở §2 (builder chỉ đo card mở rộng / card được bấm,
không đo các card còn lại — QC bắt đúng)
- §2 hàng 4 (R-54) "✅ HẾT — 390: mở rộng + span 2 trong grid 1 cột" là **SAI**:
  `span 2` trên grid 1 cột sinh cột ẩn, bóp card khác. Đã sửa, xem F-B1 dưới.
- §2 hàng 3 (R-56) "bấm card → counter đổi" là **SAI**: bấm chỉ đổi `.selected`,
  counter giữ "1 / 7". Đã sửa, xem NB-1 dưới.

### F-B1 (CHẶN) — R-54 mở rộng KPI vỡ layout ở 390px (grid 1 cột)
- Nguyên nhân thật (QC xác định, builder xác nhận): `grid-column:span 2` trên
  grid 1 cột `repeat(auto-fit,minmax(180px,1fr))` + `grid-auto-flow:dense` →
  cột implicit co về min-content ~34px. QC đo: bấm xG ở 390 → grid sinh thêm
  cột `308px 34px`, "Chuyền thành công" 34×364px, "Sút" 148→364px.
- Sửa (builder): `.kpi-grid` thêm `container-type:inline-size`; container query
  `@container (max-width:375px){.kpi-card.v85-expanded{grid-column:span 1}}`
  (1 cột ⇔ grid < 2×180+16 = 376px, nên ≤375px bao mọi rộng 1 cột) + fallback
  class `.kpi-grid.v85-onecol .kpi-card.v85-expanded{grid-column:span 1}`; JS
  `toggle85()` thu hết card đang mở TRƯỚC, rồi đếm cột thật bằng
  `getComputedStyle(grid).gridTemplateColumns` ở trạng thái đã thu (không đếm
  nhầm cột implicit), gắn `.v85-onecol` khi ≤1 cột, cuộn tới card khi 1 cột
  (đúng ngoại lệ mobile của rule).
- Đo lại trên md5 cuối `cc720c0c…` (script `fix85_final_v3.mjs` mode=fB1 +
  `fix85_final_v2.mjs` 390; đo MỌI card trước/sau mở rộng/sau thu, 0 pageerror):
  - 360 (grid 328px): mở xG 328×252, Sút 328×209, Chuyền 328×230, Quãng đường
    328×284; các card còn lại giữ đúng kích thước trước (328×148/169/179); thu
    về khôi phục đúng từng px. Không card nào <100px.
  - 375 (grid 343px): cùng mẫu (mở 209/231/230/284; còn lại nguyên; thu về đúng).
  - 390 (grid 358px): mở xG 358×231 (bằng đúng kích thước card mở rộng QC đo
    trước fix), Sút 358×209, Chuyền 358×230, Quãng đường 358×253; các card còn
    lại nguyên vẹn (không còn 34×364, không còn 148→364); thu về đúng.
  - 900/1440 (đo ở md5 trước đó, cơ chế F-B1 không đổi sau đó): 4 cột, mở rộng
    span 2 đúng, các card còn lại giữ chiều rộng, thu về đúng.
- Mắt thấy (ảnh `fix85_final_390_kpi_xg_expanded.png`): tab Stats 390, 1 cột;
  card "SÚT" nguyên vẹn full-width; card xG mở full-width với 3 dòng thêm
  (Bruno 21:30 xG 0.06; Šeško 21:41 xG 0.15; Tổng xG 0.21) + "－ Thu lại";
  "CHUYỀN THÀNH CÔNG" full-width bên dưới, không bóp/kéo. → **F-B1 HẾT.**

### NB-1 — bấm card map đổi `.selected` nhưng counter giữ "1 / 7"
- Nguyên nhân thật (đo 2026-11-07, 5 probe): không phải 1 lỗi mà 3 lỗi xếp tầng,
  cả 3 đều nằm ở "giao ở bước render" dưới headless/SwiftShader:
  1. `scrollIntoView({behavior:'smooth'})` không đáng tin trong chuỗi bấm liên
     tiếp: scroll chết giữa chừng (0→260 rồi dừng, cách đích 268 chỉ 8px), các
     lần gọi sau 0 scroll event dù hàm đã gọi đúng; không có lệnh cuộn cạnh
     tranh, không thay đổi DOM.
  2. `scrollTo({behavior:'smooth'})` trực tiếp cũng chết y như vậy sau 2 lần
     cuộn. Và `behavior:'auto'` CŨNG không đủ: `#maps` có CSS
     `scroll-behavior:smooth` nên `'auto'` = smooth theo CSS (bằng chứng: bấm
     card 4 chỉ đi 536→534 rồi dừng, IO kéo `.selected` về lại card 3). Các
     probe trước tưởng `'auto'` thắng vì probe đã set inline
     `scrollBehavior='auto'`.
  3. Chỉ cuộn thôi CHƯA ĐỦ: IO chỉ giao ở bước render; sau vài lần cuộn frame
     dừng hẳn (đếm rAF: 41→79→116→119→119 — 0 frame mới trong cửa sổ card 5),
     cả IO của trang lẫn IO probe giữ bằng `window` đều im, counter kẹt ở giá
     trị cũ dù `scrollLeft` đã đúng đích (chuỗi instant-scroll: cuộn đúng
     0/268/536/804/1072/1340/1544 nhưng counter kẹt "3 / 7" từ card 4).
- Sửa (builder, 3 lớp): (a) `activate()` cuộn bằng `maps.scrollTo({left:target,
  behavior:'instant'})` — `'instant'` bỏ qua CSS smooth, cuộn ngay lập tức;
  đích tính từ `getBoundingClientRect`, clamp `[0, maxScroll]`;
  (b) thêm `window.__syncMapCounter85()` (cạnh `setMap85` trong script v85):
  tính card hiện nhiều nhất trực tiếp từ rect (cùng công thức IO) và đặt
  counter + `.selected` ngay sau `scrollTo`, không chờ IO (IO sau đó — nếu
  giao — gọi lại cùng giá trị, idempotent nhờ `cur85`); (c) vuốt tay (touch)
  vẫn qua IO như cũ.
- Đo lại trên md5 cuối (script `fix85_nb1_final1.mjs`, không wrapper, 0 pageerror):
  - 390: bấm 1→7 → left 0/268/536/804/1072/1340/1544, counter "1/7"→"7/7",
    selected 0→6; Enter trên card 3 → left 536, "3/7", selected 2.
  - 1440: bấm 1→7 → left 0/268/536/654/654/654/654, counter 1/2/3/4/4/4/4
    (đúng contract max-scroll QC đã xác minh: max scroll hiện card 3–6, card
    hiện nhiều nhất là card 4), selected theo đúng counter.
  → **NB-1 HẾT** (cả click lẫn bàn phím, cả 390 lẫn 1440).

### NB-2 — chip avatar/tên modal cắt nửa ở mép trên trong 1 ảnh 390 ("ammens")
- Điều tra (không tái hiện được triệu chứng mô tả): probe lean 2 lượt tải × 2
  dòng ở 390 — modal y=51, shirt y=68 h=56, tên y=154 trong mọi lần đo đã ổn
  định (0.8s và 2.5s); `activeElement` = nút đóng modal (focus không cuộn);
  `scrollY=0`. Một mẫu giữa animation (y=89) là `v65ModalIn` (translateY 16px)
  chạy muộn dưới SwiftShader — animation đẩy modal XUỐNG, không thể gây cắt
  ở mép trên. Phân tích pixel ảnh của QC và ảnh baseline của builder: modal
  top y≈52 ở cả hai; chữ "Lammens" đủ x=17..108 y=96–100. Cách đọc "ammens"
  là do chữ "L" mỏng (thân 3px ở x≈17) gần như vô hình ở preview nhỏ + dải
  backdrop tối 51px phía trên modal.
- Lỗi thật tìm được thay vào đó (đã sửa): `.player-shirt` cố định 56×56, font
  20px, nhưng họ dài tràn hộp — "Lammens" ~91px (tràn 16–19px mỗi bên),
  "Calafiori" ~108px — chính phần tràn này làm tên trông như bị cắt. Fix:
  `.player-shirt{width:auto;min-width:56px;padding:0 var(--spacing-2);
  white-space:nowrap;flex-shrink:0}` — chip ôm sát chữ (chỉ dùng token có sẵn).
- Đo lại trên md5 cuối (`fix85_final_v3.mjs` nb2, 390, 0 pageerror): Lammens
  chip w=114 (scrollWidth=clientWidth=114, không tràn), tên "Senne Lammens"
  y=154 đủ; Calafiori chip w=101 (sw=cw, không tràn), tên "Riccardo Calafiori"
  y=154 đủ; modal y=0 (overlay full-screen 390×844), shirt y=68.
  Ảnh `fix85_final_390_modal_calafiori.png` mắt thấy: chip "Calafiori" ôm chữ,
  đủ viền, nút × đủ, không cắt. → **NB-2 HẾT theo đo headless; vẫn cần kiểm
  tra trên Find N5 thật** (headless không chứng minh được notch/safe-area).

### Hồi quy trên md5 cuối `cc720c0c…` (không vỡ)
- Baseline 390 + 1440: 0 pageerror; docW=innerW (390/1440), topbar full-bleed;
  MAIN 3 / FULL 50 (đo 390); FT "MU 1 – 0 ARS" lúc tải và sau seek; seek 30 →
  hero "MU 1 – 0 ARS 21:41 VÀO! Benjamin Šeško — đánh đầu từ phạt góc · 21:41";
  squad 22 (Tabulator rows); GOL 4.83:1 (trắng trên rgb(220,38,38)); reduced-motion
  tắt mặc định.
- R-51 (1440): bấm dòng squad → pane `display:block` chứa "Lammens", modal
  `display:none`, `aria-hidden=true` (đúng: desktop pane, không modal).
- R-52: `@container` = 10 trong file; `grid-template-areas` = 5 (grep trên file;
  probe cũ đếm nhầm vì chỉ đọc `<style>` đầu tiên).
- R-56 vuốt (đo ở vòng trước, cơ chế không đổi): vuốt touch 200px đổi counter.
- R-62 fade tabbar (đo lại, xem ghi chú dưới): logic class ĐÚNG — lúc tải
  canScroll (484>390), fade class ON, opacity 1; cuộn tới cuối (scrollLeft 94,
  Analysis right 374 ≤ 390) → class OFF; cuộn về đầu → class ON lại.
- Motion C7: seek 5→30 đổi hero/time sang 1-0/21:41 (trạng thái motion tiến);
  bóng vẽ trong canvas WebGL nên không có rect DOM để đo (ghi rõ, không bịa).
- Stripe sân: không đo lại bằng pixel vòng này (code pitch/stripe không đụng;
  số QC vòng trước: ≥1,5 ở cả 3 viewport); mắt thấy trên ảnh 1440: dải sọc sân
  rõ, nhãn 3D Tzolis/Rashford/Mainoo/Havertz/Eze/Šeško/Rice/Fernandes/Amad/Saka
  đọc được, không cắt ở mép trên sân.
- Mắt thấy: ảnh 1440 Match (`fix85_final_1440_match_goal.png`) — hero 1-0/21:41,
  3 phase card, sân 3D + nhãn đủ, rail phải đủ, không tràn ngang; ảnh 1440
  Squads (`fix85_final_1440_match.png`) — 2 pane, chip "Lammens" ôm chữ.
- **Ghi chú R-62 (mâu thuẫn V2a vs QC — đã giải thích, không giấu):** V2a đo
  "fade vẫn ON opacity 1 ở cuối" còn QC đo "fade OFF ở cuối". Đo lại vòng này:
  CLASS `.on` tắt/mở đúng theo rule ở cả 3 trạng thái, nhưng opacity tính
  được (computed) chậm một nhịp: ở cuối class OFF nhưng opacity vẫn 1 sau
  1500ms; về đầu class ON nhưng opacity đọc 0. Nguyên nhân là cùng gốc rễ
  NB-1: frame dừng dưới headless (rAF chết) nên CSS transition không tiến —
  opacity chỉ đổi khi có frame render. Trên máy thật (frame chạy) opacity theo
  class trong 1 nhịp transition. Re-QC nên đối chiếu CLASS (`.on`) thay vì
  chỉ đọc opacity, hoặc đọc opacity sau khi có frame; cần mắt thấy trên Find N5.
- **Môi trường đo (ghi để QC khỏi nhầm thành lỗi sản phẩm):** Playwright +
  Chromium headless SwiftShader; RAM ~1,3GB trống; chạy tuần tự từng viewport.
  Frame dừng (rAF chết sau vài lần cuộn), screenshot treo/timeout (2 lần ở tab
  Match 1440 — chụp lại với `animations:'disabled'` thì được), script chết giữa
  chừng do renderer wedge (2 lần) — đều là giới hạn headless, không phải lỗi
  file. 2 probe NB-1 ban đầu tưởng "counter kẹt" là lỗi logic, thực ra là
  frame dừng — đã tách rõ bằng đếm rAF + IO probe.
- **Có sẵn từ trước, không phải hồi quy:** nit "96NĂNG LƯỢNG V3 · FULL" thiếu
  khoảng trắng (đã ghi §6, từ v8.4); tên cầu thủ trong bảng squad cắt "…" (do
  Tabulator, có từ trước); sân còn xanh nhạt (gap v8.4 đã biết, ngoài vòng này).

### File đo vòng này (trong `v8-5-audit-fix-shots/`, md5 cuối `cc720c0c…`)
- `fix85_nb1_final_390.json`, `fix85_nb1_final_1440.json` — NB-1 cuối (click 1→7 + Enter).
- `fix85_final_v3_fB1_360.json`, `fix85_final_v3_fB1_375.json`, `fix85_final_v2_390.json` — F-B1.
- `fix85_final_v3_nb2_390.json` — seek + GOL + NB-2 + squad 22.
- `fix85_r62_final.json` — R-62 (class/opacity ở 3 trạng thái).
- `fix85_final_v2b_1440.json` — hồi quy 1440 (baseline/R-51/motion).
- `fix85_io_gc.json`, `fix85_io_resume.json`, `fix85_nb1_seq_auto.json`, `fix85_nb1_ab.json` — bằng chứng chẩn đoán NB-1 (IO + rAF + smooth stall).
- `fix85_final_390_kpi_xg_expanded.png`, `fix85_final_390_modal_calafiori.png`, `fix85_final_1440_match.png`, `fix85_final_1440_match_goal.png` — ảnh mắt thấy.
- Scripts: `fix85_nb1_final1.mjs`, `fix85_final_v2.mjs`, `fix85_final_v3.mjs`, `fix85_final_v2b.mjs`, `fix85_r62_final.mjs`, `fix85_shot_kpi.mjs`, `fix85_shot_1440match.mjs` (+ các probe chẩn đoán `fix85_io_*.mjs`, `fix85_nb1_seq_auto.mjs`).
- Trạng thái: ☐ Not done — chờ re-QC độc lập (parent spawn). Không deploy, không push.

## §8. Fix NB-1 vòng 4 (lan 4) + verify lại toàn bộ — md5 `5aded884…` (2026-11-07)

### Chuỗi md5 (ghi rõ vì brief ban đầu ghi `0a17b364…`, file đã rebuild trong phiên sửa)
- QC FAIL đo trên `107f6b67…` → fix F-B1/NB-1 lan 2+3/NB-2 → `0a17b364…` (mtime 02:59 +07, theo brief) → rebuild trong phiên sửa (mtime 04:51 +07) → `cc720c0c…` (bản §7 đo trên đó; đã kiểm chứng chứa đủ F-B1 + NB-1 lan 2/3 + NB-2: `v85-onecol` ×4, chip `min-width:56px`, `__syncMapCounter85`, `behavior:'instant'`) → **lan 4 rebuild → `5aded884715be38b7f8faab1c9ce49a4`** (bản hiện tại).
- Rebuild lại từ `build_v85.py` cho cùng md5 `5aded884…` 2 lần (byte-identical, reproducible). Các bản cũ không đổi: v8.1 `6bc9fc94…`, v8.2 `b560dd0a…`, v8.3 `2a601c37…`, v8.4 `e04a099c…`, v8 rebuild `ade98061…`.
- Lan 4 chỉ đổi code map counter (3 điểm trong `build_v85.py`: `activate()` ghi khóa click, `__syncMapCounter85()` tôn trọng khóa, IO callback tôn trọng khóa); không đụng layout/hero/event/KPI/stripe/tokens.

### NB-1 lan 4 — card cuối không chọn được ở 900/1440 (phát hiện thêm khi re-verify, không phải finding QC cũ)
- Triệu chứng (rerun trên `cc720c0c…`, đo thật): 390 thì 7/7 card đúng; **900: bấm card 6–7 thì selected/counter bị kéo về card 5 ("5 / 7", left kẹt 1034 = max scroll); 1440: bấm card 5–7 thì kéo về card 4 ("4 / 7", left kẹt 654 = max scroll)**. Nguyên nhân: scrollTo bị clamp ở max scroll → card cuối không snap được về đầu → `__syncMapCounter85()` + IO tính "card hiện nhiều nhất" (5 ở 900, 4 ở 1440) và ghi đè lựa chọn của người bấm.
- Fix: khóa click neo theo scrollLeft — `activate()` ghi `window.__mapClickIdx85 = state.map` + `window.__mapClickLeft85 = scrollLeft thật sau scrollTo` (đã clamp); sync và IO tôn trọng khóa MIỄN LÀ scrollLeft chưa đổi (không dùng timer — IO dưới frame đóng băng có thể giao trễ hơn 1200ms). Cuộn tay (wheel/touch) đổi scrollLeft → khóa tự nhả, hình học lại thắng. Vuốt tay không có khóa, vẫn theo IO như cũ.
- Verify trên `5aded884…` (`verify-fix85-lan4b.json` + `verify-fix85-lan4c.json`, bấm bằng JS `.click()` như rerun, tab Analysis mở trước):
  - **390:** click 1→7: counter 1/7→7/7, selected 0→6, left 0/268/536/804/1072/1340/1544 (max 1544); sau chờ 2,5s vẫn "7 / 7". rAF trước mỗi lần bấm: 35/2/1/1/1/28/1 (frame gần như đóng băng mà fix vẫn đúng vì đồng bộ, không chờ frame).
  - **900:** click 1→7: counter 1/7→7/7, selected 0→6, left 0/268/536/804/1034/1034/1034 (max 1034); sau chờ 2,5s vẫn "7 / 7". **Card 6–7 đã hết snap-back.**
  - **1440:** click 1→6: counter 1/7→6/7, selected 0→5, left 0/268/536/654/654/654 (max 654); click 7 (lan4c, bấm trực tiếp): "7 / 7", selected 6, left 654, lockIdx 6/lockLeft 654; sau chờ 2,5s vẫn "7 / 7". **Card 5–7 đã hết snap-back.**
  - **Nhả khóa khi cuộn tay (1440, lan4c):** `scrollTo({left:0, behavior:'instant'})` → left 0, counter "1 / 7", selected 0 ngay sau 300ms (IO tự giao); gọi trực tiếp `__syncMapCounter85()` sau cuộn cũng trả "1 / 7" (guard trả hình học khi scrollLeft ≠ lockLeft); sau chờ thêm 3s vẫn "1 / 7", không bật lại 7. → **Khóa nhả đúng.**
  - Lưu ý: thử nhả khóa bằng gán trực tiếp `scrollLeft = 0` ở lan4b KHÔNG cuộn được (left 1544→1542 sau 1200ms) vì CSS `scroll-behavior:smooth` biến gán trực tiếp thành animation smooth, mà animation smooth stall dưới frame đóng băng — cùng artifact đã biết, không phải lỗi sản phẩm. Re-QC muốn thử cuộn tay thì dùng `behavior:'instant'` hoặc đo trên máy thật.
  - Sự cố: viewport 1440 của lan4b chết giữa chừng sau click 6 (`Target page, context or browser has been closed`, không pageerror) — browser chết, không phải lỗi file; click 7 + nhả khóa 1440 đã đo bù đủ ở lan4c trên browser mới.

### F-B1 — verify lại trên md5 mới `5aded884…` (không chỉ bản cũ)
- **390** (`verify-fix85-lan4.json`, kpi390): mở xG → xG 148→231h, 3 card còn lại giữ 358w; thu về khôi phục đúng. **HẾT.**
- **360** (`verify-fix85-edge.json`): trước 1 cột 328w; mở xG → 169→252h, còn lại giữ 328w; thu về đúng. 0 pageerror. **HẾT.**
- **375** (`verify-fix85-edge3.json`): trước 1 cột 343w; mở xG → 148→231h, còn lại giữ 343w; thu về đúng. 0 pageerror. **HẾT.**
- Mắt thấy: `v85fix-360-kpi-expanded.png` + `v85fix-375-kpi-expanded.png` — card xG mở full-width, liệt kê 2 cú sút + tổng xG 0.21, card còn lại nguyên vẹn, không card 34px, không méo. **F-B1 HẾT ở cả 3 rộng 1 cột (360/375/390), đo đủ mọi card + mắt thấy.**

### NB-2 — kết luận: KHÔNG tái hiện trên bản này (8/8 đo sạch + 4 ảnh sạch)
- Hình học (`verify-fix85-edge4.json` + `verify-fix85-edge5.json`, 390, 4 cầu thủ × 2 thời điểm 250ms + 1250ms): chip `.player-shirt` scrollWidth == clientWidth, clipped false ở cả 8 lần đo — Lammens w 113/114, Calafiori w 101, Šeško w 75, de Ligt w 56/55; tên đầy đủ ("Senne Lammens", "Riccardo Calafiori", "Benjamin Šeško", "Matthijs de Ligt"), clipped false; modalTop 0, display flex. 0 pageerror.
- Mắt thấy 4 ảnh modal 390 (`v85fix-390-modal-{Lammens,Calafiori,deLigt,eko}.png`): chip "Lammens"/"Calafiori"/"Ligt"/"Šeško" ôm chữ, đủ viền, không cắt nửa ở mép trên; nút × đủ. Chip "Lammens" rộng hơn "Calafiori" (113 vs 101px) — đúng fix ôm theo chữ.
- Giả thuyết khả dĩ nhất cho ảnh QC cũ ("ammens" cắt nửa, 1 ảnh trong khi ảnh khác "Ligt" đủ): ảnh chụp giữa animation mở modal — đo được chip dịch ~5–9px lúc mở (y sớm 73–77 → settled 68). Không chứng minh được chắc chắn; **vẫn cần ba xác nhận trên Find N5 thật** (notch/safe-area headless không chứng minh được).
- Nit có sẵn (không phải NB-2, từ v8.4): "100NĂNG LƯỢNG V3 · FULL" thiếu khoảng trắng sau số — thấy trong cả 4 ảnh modal (100/96/90/83).

### Stripe sân — đo lại trên clip mới (md5 mới)
- Script `stripe-lan4.py` (bản sao `stripe-v85.py`, chỉ đổi tên file ra `v85_stripe_lan4.json`; cùng phương pháp QC: 6 hàng × 17 cửa sổ, tỉ lệ = mean lum sáng / mean lum tối): **390 min 2,44; 900 min 2,58; 1440 min 2,45 — mọi hàng ≥1,5 ở cả 3 viewport**; G-R tối thiểu 21,2/37,8/48,2; green dominant 14–17/17 (trừ hàng 0,85 ở 390: 2/17, vùng tối dưới cùng, tỉ lệ vẫn 38,95). **Stripe ≥1,5 PASS cả 3 viewport.** Clip: `fix85_lan4b_{390,900}_stage-clip.png`, `fix85_lan4c_1440_stage-clip.png` (rect đo lúc tab Match đang hiện: 390 {19,514,353×337}, 900 {23,385,855×376}, 1440 {102,390,759×806}).

### Reduced-motion + seek (md5 mới, `verify-fix85-edge2.json`)
- Context `reducedMotion: 'reduce'` 1440: lúc tải toggle "Motion: Tắt", `aria-pressed=false`, body có `v83-no-motion`, matchMedia reduce true. Seek 5→30: hero "1 – 0", clock "21:41" (seek vẫn đổi số đúng), **glowOn false, heroAnim "none"** — motion C7 không fire khi reduced-motion. 0 pageerror. **PASS.** (Ảnh thường hiện "Motion: Bật" là mặc định khi không có yêu cầu reduced-motion — không mâu thuẫn.)

### Không tràn ngang 360/375/390 (md5 mới, edge3 + edge4)
- `documentElement.scrollWidth == innerWidth` ở cả 3 rộng; nút "Next goal →" nằm trong 12px lề phải (right 348/360, 363/375, 378/390). **Không tràn ngang.** (Mắt thấy ở 360 tưởng nút bị cắt — đo chứng minh không cắt; nút chỉ thu nhỏ còn 91px.)

### Hồi quy — phân rõ đo trên md5 mới vs mang từ bản trước (để re-QC đo lại)
- **Đo trên `5aded884…`:** 0 pageerror ở mọi viewport chạy (390/900/1440 lan4b+lan4c, 360/375 edge, reduced 1440, NB-2 390); F-B1 (360/375/390); NB-1 maps (390/900/1440); NB-2 modal; stripe; reduced-motion; không tràn ngang; seek 30 → hero "1 – 0"/21:41 (edge2 reduced).
- **Chưa đo lại trên `5aded884…`, mang từ `cc720c0c…` (§7) — lan 4 không đụng các code path này nhưng re-QC PHẢI đo lại:** MAIN 3 / FULL 50, squad 22, GOL 4,83:1, FT "MU 1 – 0 ARS" lúc tải, topbar full-bleed 390/900/1440, 0 nhãn 3D cắt, motion C7 fire đủ (glow + count-up) ở chế độ thường, đối chiếu 9 vi phạm audit (R-51, R-52, R-54, R-56, R-62/R-58, R-50/R-55, R-53).
- Mắt thấy (md5 mới): `fix85_lan4b_390_viewport.png` — hero 0–0/21:25 (trước bàn), scorer Šeško 21:41, phase "Tấn công có tổ chức", sân + nhãn đủ, transport đủ; `fix85_lan4c_1440_viewport.png` — hero 0–0/21:18, 3 phase card, sân sọc rõ, rail phải đủ (50.4m/59.8m/5.21 m/s/0–21:41), event log 3 MAIN + chips; `fix85_lan4b_390_stage-clip.png` — sọc sân rõ, nhãn Rashford/Timber/Gabriel/Šeško/Saliba/Calafiori đọc được, không cắt mép trên.
- Nit có sẵn (không chặn, từ v8.4, không phải hồi quy): tab "Analysis" ở 390 không tự cuộn vào khung khi active; R-62 opacity chậm một nhịp dưới frame đóng băng (class `.on` đúng — xem §7).

### Bài học probe vòng này (để re-QC khỏi lặp lại)
1. **Maps nằm ở tab Analysis, không phải Match** — đo maps khi chưa mở tab Analysis thì `#maps` ẩn: max scroll 0, click không ăn, lock null. Cả lần chạy lan4 đầu tiên VOID vì lỗi này (`verify-fix85-lan4.json` maps toàn 0 — bỏ, dùng lan4b/lan4c). Bấm card phải bằng JS `.click()` trong evaluate (Playwright click thật timeout trên phần tử ẩn/kẹt snap, lại bị `.catch()` nuốt mất).
2. **waitForSelector mặc định chờ visible** — `.kpi-card` (tab Stats ẩn) và `#tab-squads` (tab Squads ẩn) resolve ra phần tử nhưng không bao giờ visible → timeout 180s. Chờ selector hiện lúc tải (`#hero-score`) rồi mới bấm tab (edge2 mất 2 section vì lỗi này).
3. **`page.goto` với `waitUntil: 'load'` timeout 180s** 2 lần (edge 375, edge3 nb2) và `domcontentloaded` timeout 120s 3 lần (edge3 overflow 360/375 + nb2) — file 12MB + SwiftShader, tải lại nhiều lần trong cùng 1 browser process thì flake. Cách làm: browser mới cho mỗi section + retry 1 lần (edge4 làm vậy thì overflow 360/375 qua ngay).
4. **Screenshot treo/timeout dưới SwiftShader** ("waiting for fonts to load", 30s) — 2 lần liên tiếp ở ảnh modal Šeško (edge4); đo xong phải SAVE trước khi chụp, chụp bọc try/catch (edge5 làm vậy thì đủ dữ liệu).
5. **Gán trực tiếp `scrollLeft = 0` không cuộn được** khi `#maps` có CSS `scroll-behavior:smooth` + frame đóng băng (lan4b: 1544→1542 sau 1200ms) — muốn thử nhả khóa thì dùng `scrollTo({left:0, behavior:'instant'})`.
6. **Một browser chết giữa chừng không pageerror** (lan4b 1440 sau click 6: `Target page, context or browser has been closed`) — lưu incremental sau mỗi viewport/section, đừng đợi cuối mới ghi JSON (lan4b suýt mất hết 1440; chỉ cứu được vì log in ra console).

### File đo vòng này (trong `v8-5-audit-fix-shots/`, md5 mới `5aded884…`)
- `verify-fix85-lan4b.json` + `verify-fix85-lan4c.json` (+ scripts `.mjs`) — NB-1 lan 4 (390/900/1440, giữ khóa, nhả khóa).
- `verify-fix85-lan4.json` + `verify-fix85-lan4b.log` — VOID (maps đo trên tab ẩn) + F-B1 390 trong đó vẫn dùng được (kpi390).
- `verify-fix85-edge.json` (360 F-B1), `verify-fix85-edge2.json` (reduced-motion), `verify-fix85-edge3.json` (375 F-B1 + overflow 390), `verify-fix85-edge4.json` (overflow 360/375 + NB-2 3 cầu thủ), `verify-fix85-edge5.json` (NB-2 de Ligt + Šeško) + scripts `verify-fix85-edge{,2,3,4,5}.mjs`.
- `v85_stripe_lan4.json` + `stripe-lan4.py` — stripe 3 clip (file cũ `v85_stripe.json` giữ nguyên, không ghi đè).
- Ảnh: `fix85_lan4b_{390,900}_viewport.png`, `fix85_lan4b_{390,900}_stage-clip.png`, `fix85_lan4c_1440_viewport.png`, `fix85_lan4c_1440_stage-clip.png`, `v85fix-360-kpi-expanded.png`, `v85fix-375-kpi-expanded.png`, `v85fix-390-modal-{Lammens,Calafiori,deLigt,eko}.png`.
- Builder: `~/workspace/build_v85.py` (đã thêm NB-1 lan 4 + ghi chú FIX ROUND); file v8.5 `~/workspace/your_files/tactical-lab-matchviewer-real-v8-5-audit-fix.html` md5 `5aded884715be38b7f8faab1c9ce49a4`.
- Trạng thái: ☐ Not done — chờ re-QC độc lập (parent spawn). Không deploy, không push, không đụng engine.
