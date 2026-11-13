# DENOISE-NOTE.md — v8.2: state progress của Denoise áp vào viewer

- Repo: `officialneaven/ai-audio-denoiser` (TypeScript + Vite + Tailwind, private),
  branch `main`, commit `4d14cf39a3ce901b0f34304d403c135053527d89`.
  Đọc bằng GitHub CLI (`call-read-tool get_file_contents`); bản trích lưu ở
  `denoise-src/` cùng thư mục này (`.txt` là source đã trích, `.json` là
  response thô của tool). Số dòng dưới đây là số dòng trong file `.txt` đã trích
  (= số dòng source gốc).
- Viewer đích: v8.2 `tactical-lab-matchviewer-real-v8-2-denoise.html`,
  md5 **`b560dd0a37210375072676410f46b3da`** (build lại lần 3 sau fix goal tick
  theo QC — xem §8; md5 lần build đầu `79cbc0ff2ecb3d3738bd8e45c3f47b00`,
  lần 2 `e34861ed09f2f7f4ae574dd12726c3e0`).
  Nguồn v8.1 giữ nguyên md5 `6bc9fc948e6be57c8b583e91c8f8cb3f`.
- Builder: `~/workspace/build_v82.py`. Registry sống `tokens-v7.json` 8.1.0 → 8.2.0
  (+`color.state-emerald` #10b981, +`motion.duration-state-pulse` 2s).
  `tokens-v8.json` (8.0.0) là snapshot đóng băng của vòng v8, không sửa.
- Trạng thái: ☐ Not done — QC độc lập lần 1 FAIL (1 finding chặn, §8); đã sửa,
  đang chờ re-QC hẹp. Chưa `green_bug_free`.

## 0. Bối cảnh ba bổ sung (2026-11-06) — quyết định cách áp

Denoise là phần mềm chạy **local trên laptop ở hiện trường**: ưu tiên mật độ
thông tin cao, đọc nhanh trên màn laptop, chạy offline/local — **không phải kiểu
mobile-first bóng bẩy**. Vì vậy khi áp vào viewer:

- **Sân khấu chính của pattern này là layout desktop/laptop 1440.** Giữ mật độ
  và độ đọc nhanh kiểu đó: ring quanh nút play, phase bar đủ 3 đoạn kèm số
  frame + %, nhãn staged một dòng đầy đủ, pill có dot + tint.
- **Mobile 390 vẫn có nhưng đơn giản hoá, không ép pattern laptop vào khung
  điện thoại:** ring ẩn hẳn (thanh dưới mobile đã có scrubber), phase bar chỉ
  hiện đoạn đang xem, nhãn staged giữ một dòng ngắn.
- Không lấy palette cyan của Denoise (viewer giữ StatsHub-dark + mint #00e68a);
  chỉ lấy **cơ chế** (ring, pill theo state, staged label, reveal đã/chưa xem)
  và hai giá trị đã có sẵn ý nghĩa trong hệ Denoise: emerald #10b981
  (hoàn thành) và amber #f59e0b (đang chạy).

## 1. State progress của Denoise thực chất là gì

Denoise không có một "thanh tiến trình" duy nhất. Nó có **5 cơ chế** khác nhau,
mỗi cơ chế phục vụ một chỗ khác nhau. Cả 5 đều đã đọc source, không đoán.

### D1. ProgressRing trên SplashScreen — vòng tròn tiến độ

- File: `frontend/src/components/SplashScreen.tsx`, L42–80 (`ProgressRing`),
  dùng ở L238, phase `complete` ở L177/L252–253, L310/L321–334.
- Trông ra sao: SVG 180–192px, viền track mờ `rgba(51,65,85,0.3)`, vòng tiến
  độ stroke 3px, `strokeLinecap="round"`, `strokeDasharray = circumference`,
  `strokeDashoffset = circumference - (progress/100) * circumference`,
  `transition-all duration-500 ease-out`, xoay -90° (bắt đầu từ đỉnh).
  Gradient `linearGradient` cyan #06b6d4 → emerald #10b981 (L73–76).
  Giữa vòng là % lớn (mono) + nhãn giai đoạn bằng chữ thường ("Đang tải…",
  "Đang khởi động…"); khi `phase === 'complete'` thì icon đổi thành
  `CheckCircle2` emerald + toàn bộ palette lật sang emerald (L252–253, L310,
  L321–334). Có cả `SoundWave` (L17): 5 vạch, vạch đang active dùng gradient
  cyan→emerald, vạch chưa active `bg-slate-700`.
- Trạng thái: `phase: 'enter' | 'loading' | 'complete' | 'exit'` (L84) — một
  pipeline 4 bước, mỗi bước có nhãn chữ + % thật (tiến độ tải model).

### D2. Status pill theo state — SessionsPage / SessionDetailPage

- File: `frontend/src/pages/SessionsPage.tsx`, `getStatusInfo` L605–612;
  render pill L930–932. Bản chi tiết: `SessionDetailPage.tsx`, L397–404
  (cùng map), render L465; lặp lại ở từng file L632/L668/L734–738.
- Trạng thái một session/file đi qua: `pending → processing → completed |
  failed` (kèm `cancelled` ở một số chỗ).
- Trông ra sao: pill `inline-flex items-center gap-1.5 px-2.5 py-1 rounded
  text-xs font-medium`, gồm **icon + nhãn tiếng Việt + nền tint theo state**:
  - pending: `bg-slate-500/20`, chữ slate, icon `Clock`, "Chờ xử lý".
  - processing: `bg-amber-500/20`, chữ amber, icon `Loader2`, "Đang xử lý".
  - completed: `bg-emerald-500/20`, chữ emerald, icon `CheckCircle`,
    "Hoàn thành" (L609).
  - failed: `bg-red-500/20`, chữ đỏ, icon `XCircle`, "Lỗi".
- Điểm làm nó đẹp và **chỉ spinner khi đang chạy**: icon chỉ quay khi
  `status === 'processing'` (`animate-spin` có điều kiện, L931, L465) — các
  state khác icon đứng yên. Không có state nào vừa spinner vừa đứng yên.
  Trong lúc processing, SessionDetail còn hiện thêm card lớn với
  `Loader2 w-8 h-8 animate-spin text-cyan-500` (L417) và ở từng file
  (L621, L678).

### D3. Status card nhuộm viền theo state — TrainingPage

- File: `frontend/src/pages/TrainingPage.tsx`, card trạng thái L225–269.
- Trông ra sao: card có **viền nhuộm theo state** — `training` →
  `border-amber-500/50`, `completed` → `border-emerald-500/50`, `failed` →
  `border-red-500/50` (L228–230); icon lớn theo state (L234–247); **số % lớn
  kiểu mono** — accuracy `(accuracy * 100).toFixed(1)%` (L266–269) — kèm
  sub-label; dưới nữa là progress bar của epoch khi đang training (L276+).
- Cái hay: state không chỉ đổi màu chữ mà đổi cả **khung chứa** + **con số
  anh hùng** — nhìn lướt qua là biết đang ở đâu.

### D4. Waveform reveal đã/chưa xem — AudioStreamline

- File: `frontend/src/components/session/AudioStreamline.tsx`,
  L371 (`const isPast = barProgress <= progress`), L384–385, L398.
- Trông ra sao: mỗi vạch sóng có 2 trạng thái — **đã qua**: màu đầy
  (`playedColor`, opacity 1); **chưa qua**: màu xám (`unplayedColor`,
  opacity 0.6; hover 0.8). Dưới sóng có wash gradient mờ của màu đã phát
  (L398). Playhead là vạch trắng. Không có con số % nào ở đây — tiến độ đọc
  bằng **mật độ màu**, không bằng chữ.

### D5. Motion — tailwind.config.js

- File: `frontend/tailwind.config.js` (bản `.txt` L38–42, L82, L152–155).
- `theme.extend.colors.tactical`: cyan #06b6d4, blue #3b82f6,
  emerald #10b981, amber #f59e0b, red #ef4444 (L38–42).
- `animation['status-online'] = 'statusPulse 2s ease-in-out infinite'` (L82);
  keyframe `statusPulse`: `0%,100% { scale(1), opacity 1 }`,
  `50% { scale(1.5), opacity 0.5 }` (L152–155). Dùng cho dot trạng thái
  online. Wave stagger: `wave-1…wave-5` lệch 0,1s (L75–79).
- Font: `Be Vietnam Pro` + mono `JetBrains Mono` (viewer giữ Noto Sans theo
  lệnh ba, không đổi font).

## 2. Đã mượn cái gì (và mượn như thế nào)

**Không copy code Denoise nguyên văn.** Tất cả đều re-implement bằng hệ token
của viewer (`<style id="v82-state">` cuối cascade + `<script id="v82-state">`
nối sau `window.sync` của v65). Token mới duy nhất: `color.state-emerald`
#10b981 (emerald của Denoise) và `motion.duration-state-pulse` 2s (chu kỳ
`statusPulse` của Denoise). Amber dùng token `color.amber` #f59e0b đã có.

| # | Pattern Denoise | Áp vào viewer v8.2 |
|---|---|---|
| D1 | ProgressRing (SVG, dashoffset, gradient, 500ms ease-out) | **Vòng tiến độ quanh nút play** ở `.transport` (desktop/laptop). Track `--color-line`, vòng tiến gradient mint `--color-accent` → `--color-state-emerald`, stroke 3px, round cap, xoay -90°, `transition stroke-dashoffset var(--motion-duration-slow) ease-out`. Tiến độ = `t/60` cửa sổ (không phải % tải model). Chấm đỏ `--color-red` tại vị trí bàn thắng (goal_rel 30/60 = 50%, đáy vòng). Kích thước đo từ nút play thật (`offsetWidth/Height + 8`, tính lại khi resize). |
| D2 | Status pill: icon + nhãn + nền tint theo state; spinner chỉ khi đang chạy | **Pill `#v65-state` thêm dot trạng thái + nền tint theo state.** PLAYING: chữ mint, viền mint, nền mint 12%, dot mint pulse 2s (`v82StatusPulse` = `statusPulse` của Denoise: scale 1→1,5, opacity 1→0,5). PAUSED: chữ muted, viền line, nền muted 10%, dot muted đứng yên. SEEKING: chữ amber, viền amber, nền amber 14%, dot là spinner viền amber xoay 0,8s (tương đương `Loader2 animate-spin` chỉ khi đang seek). GOAL: giữ style v65, dot trắng đứng yên. Cần sửa code v65: `setPill('SEEKING','')` → `'seeking'`, `setPill('PAUSED','')` → `'paused'` (trước đây 2 state này không có class nên không nhuộm được). |
| D3 | Status card: viền nhuộm theo state + số anh hùng mono + sub-label | **Phase bar sống + nhãn staged.** `.phase-seg.active` trước đây là CSS chết — không code nào set nó (app chỉ set `.active` cho chip; phase bar không có). V8.2 set `.active` live từ `frameAt(t)` trong wrapper `sync`, kèm dot pulse ở góc trên-phải đoạn đang xem (kiểu dot status của Denoise). Nhãn `#phaseStepLabel` trên phase bar: `ĐANG XEM · <b>{tên phase}</b> · {pct}% cửa sổ · {số frame}` — tên giai đoạn + % + số lượng, tất cả từ DATA (phase_counts 301/250/50, không bịa). |
| D4 | Waveform reveal: đã qua đầy màu, chưa qua mờ | **Veo markers đã/chưa xem.** `.veo-marker` chưa tới: opacity 0,4; đã qua (`t_rel <= t`): opacity 1; marker bàn luôn 1. Cập nhật theo bucket 0,1s trong `sync`. |
| D5 | `statusPulse` 2s, wave stagger | `v82StatusPulse` (scale 1→1,5, opacity 1→0,5, 2s, token `motion.duration-state-pulse`) cho dot PLAYING + dot phase đang xem; `v82Spin` 0,8s cho dot SEEKING. `prefers-reduced-motion` tắt hết. |

## 3. Cố tình KHÔNG lấy cái gì

- **Pipeline 4 bước của SplashScreen (`enter → loading → complete → exit`).**
  Viewer không có pipeline tải — không bịa 4 bước giả cho playback.
- **Trạng thái `completed`/`failed` của session.** Viewer không có "xem xong"
  hay "xem lỗi" — không gán check emerald hay X đỏ cho cuối cửa sổ.
  GOAL là một event trong dữ liệu, không phải trạng thái hoàn thành.
- **Palette cyan của Denoise** (`primary` cyan #06b6d4, dark slate).
  Viewer giữ StatsHub-dark + mint theo lệnh ba; gradient vòng dùng mint →
  emerald thay vì cyan → emerald.
- **SoundWave 5 vạch** (SplashScreen L17) và **wave stagger** — viewer đã có
  motion v6.5; không thêm sóng trang trí.
- **Card accuracy % của TrainingPage** — không có accuracy trong render data;
  không bịa số %.
- **Font Be Vietnam Pro / JetBrains Mono** — viewer giữ Noto Sans theo lệnh ba.
- **Dashboard heartbeat / WorkersPage GPU cards** — không liên quan playback.
- **Nút "50 ANALYST LENSES" / chip / commentary** — không đổi.

## 4. Map state machine: Denoise ↔ viewer

| Denoise | Viewer v8.2 | Nguồn dữ kiện |
|---|---|---|
| `pending` (Clock, slate, đứng yên) | — không có tương đương (viewer luôn có dữ liệu sẵn) | — |
| `processing` (Loader2 spin, amber) | **SEEKING** — pill amber + dot spinner, chỉ trong 400ms sau input seek | `seeking` flag của v65 (`markSeeking` trên input `#seek` + noUiSlider) |
| (trạng thái chạy thường) | **PLAYING** — pill mint + dot pulse 2s | `state.playing` (v65 wrapper) |
| (trạng thái dừng) | **PAUSED** — pill muted + dot tĩnh | `!state.playing` (v65 wrapper) |
| `completed` (CheckCircle, emerald) | — không map (xem §3); **GOAL** là event, không phải trạng thái hoàn thành | event `goal` t_rel 30,0 trong DATA |
| `failed` (XCircle, đỏ) | — không có tương đương | — |
| ProgressRing % tải model | **Ring quanh nút play** — % cửa sổ `t/60`, chấm đỏ tại 50% (bàn 21:41) | `state.t`, `DATA.window.goal_rel` |
| Status card: border tint + số anh hùng | **Phase bar + nhãn staged** — đoạn đang xem viền accent + dot pulse; nhãn `ĐANG XEM · {tên phase} · {pct}% · {n} frame` | `frameAt(t)` + `DATA.phase_counts` |
| Waveform `isPast` | **Veo markers** — đã qua opacity 1, chưa qua 0,4 | `DATA.events[].t_rel` so với `state.t` |

### Trung thực về phase — KHÔNG bịa bước "đã xong"

Phase trong cửa sổ **xen kẽ nhau, không phải pipeline**: 14 đoạn chạy
(attacking_transition 301 frame, organised_attack 250, progression 50).
Vì vậy phase bar là **thanh tỉ trọng (share bar), không phải thanh bước**.
V8.2 **không bao giờ** đánh dấu một phase là "done"/✓ — một phase đã qua
vẫn quay lại sau phase khác. Chỉ có **phase đang xem** được highlight live
(+ dot pulse), còn lại giữ nguyên tỉ trọng. Nhãn staged nêu tên phase hiện
tại + % cửa sổ + số frame — không đánh số bước 1/2/3 giả.

## 5. Bug tự bắt khi verify (đã sửa, rebuild)

Lần build đầu (md5 `79cbc0ff…`) nhãn staged trống và phase không đổi sau seek.
Nguyên nhân gốc: `DATA.frames` là **mảng compact**
`[t_rel, phase_code, ball_x, ball_y, ball_z, players]` — không có thuộc tính
`.phase`. Code v8.2 lần đầu đọc `fr.phase` nên luôn `undefined`.
Đã sửa: map code theo đúng map của app (phase-seg click handler):
`0 = attacking_transition, 1 = organised_attack, 2 = progression`;
số frame lấy từ `DATA.phase_counts` thay vì filter. Build lại → md5
`e34861ed09f2f7f4ae574dd12726c3e0`. Lỗi này không chạm tới v8.1 hay engine.

## 6. Verify của bên build (Playwright, file `probe-v82.json`)

Chạy ở 390 / 900 / 1440, `reducedMotion: reduce` cho ảnh ổn định:

| Mục | 390 | 900 | 1440 |
|---|---|---|---|
| pageerror | 0 | 0 | 0 |
| MAIN / FULL | 3 / 50 | 3 / 50 | 3 / 50 |
| seek 30 → clock / score | 21:41 / 1:0 | 21:41 / 1:0 | 21:41 / 1:0 |
| Squad | 22 PLAYERS SHOWN | 22 | 22 |
| Marker gap | 12px (đo ở event rows) | 12px | 12px |
| *Lưu ý N4 của QC:* claim "marker gap 12px" **không tái hiện được** ở strip Veo (marker đặt tuyệt đối theo %) — xem §8. Số 12px của bên build đo ở event rows, giữ nguyên đây nhưng xem là chưa được QC xác nhận. |
| GOL pill | trắng trên đỏ (4,83:1, như v8.1) | như 390 | như 390 |
| FT score lúc tải / sau seek | 1:0 / 1:0 | 1:0 / 1:0 | 1:0 / 1:0 |
| Topbar | full-bleed 390 | 900 | 1440 |
| Ring quanh nút play | **ẩn** (mobile đơn giản hoá) | hiện, 52px, dash 149→75 sau seek 30 | hiện, 52px, dash 149→75 |
| Phase bar | chỉ hiện đoạn đang xem | đủ 3 đoạn | đủ 3 đoạn |
| Nhãn staged lúc tải | `ĐANG XEM · Triển khai lên bóng · 1% cửa sổ · 50 frame` | như 390 | như 390 |
| Nhãn staged sau seek 30 | `ĐANG XEM · Tấn công có tổ chức · 50% cửa sổ · 250 frame` | như 390 | như 390 |
| Phase active lúc tải / sau seek | progression / organised_attack | như 390 | như 390 |
| Markers đã qua lúc tải / sau seek | 1 / 28 | 1 / 28 | 1 / 28 |
| Pill PLAYING | mint `rgb(0,230,138)`, class `playing` | — | — |
| Pill SEEKING | amber `rgb(245,158,11)`, nền amber 14%, class `seeking`, clock 21:56 sau seek 45 | — | — |
| Pill GOAL (t=30) | class `goal`, chữ GOAL | — | — |

Mắt thấy (skill check-visual, đã tự mở ảnh):
- `v82-1440-viewport.png`: nhãn staged đọc rõ dưới hero; phase bar đoạn
  "Tấn công có tổ chức" viền accent + dot xanh góc phải + fill xanh, 2 đoạn
  còn lại thường; hero 1:0 21:41; log FULL 50.
- `v82-1440-phasebar.png` (crop): đoạn active nổi rõ, dot pulse ở góc.
- `v82-1440-transport.png` (sau seek 30): **ring mint→emerald quanh nút play
  phủ đúng ~50%**, track tối còn lại, chấm đỏ ở đáy vòng (vị trí bàn 50%);
  pill GOAL xanh mint chữ tối + dot trắng đọc rõ; slider fill 50%; FT summary
  MU 1 – 0 ARS.
- `v82-390-viewport.png`: phase bar chỉ còn 1 đoạn đang xem; nhãn staged
  2 dòng (đã chống vỡ token "250 frame" bằng nbsp ở build lại); hero 1:0;
  thanh dưới Play + scrub + Next goal nguyên vẹn.
- Điểm chưa đẹp ghi thẳng: nhãn staged mobile vẫn 2 dòng (chấp nhận được,
  không ép 1 dòng); nhãn 3D Tzolis/Rashford vẫn cắt nửa ở mép trên sân mobile
  lúc mở đầu (có từ trước, ngoài vòng này).

## 7. Giới hạn và việc còn lại

- QC độc lập lần 1 **FAIL** (xem §8) — đang chờ re-QC hẹp sau fix.
- Click/seek trong probe là JS-dispatched (click chuột thật hay timeout trên
  SwiftShader, có từ trước); safe-area/khoảng đen máy thật không chứng minh
  được headless — vẫn cần ba kiểm trên Oppo Find N5.
- SEEKING chỉ hiện khi có tick `sync()` trong 400ms sau input seek (cơ chế
  v65 có từ trước); lúc pause kéo slider, pill đổi ở tick tiếp theo.
- Sân 3D chính còn xanh nhạt (render Three.js kế thừa), token hoá JS còn dở
  (64 màu) — ngoài vòng này, như v8.1 đã ghi.

## 8. QC độc lập lần 1: FAIL — goal tick sai vị trí (đã sửa)

- Báo cáo: `QC-INDEPENDENT.md` cùng thư mục; raw JSON + script + 12 ảnh ở
  `qc-indep/`. Verdict QC: **FAIL, 1 finding chặn (F1)**.
- **F1 chặn — goal tick ở 3 giờ thay vì đáy vòng.** QC đo 2 cách độc lập
  (client rect + phân tích pixel ảnh zoom): tâm vòng (183, 1370.5), tâm dot
  (207, 1370.5), offset (+24, 0), góc 0° — tức dot ở hướng đông (~25% vòng)
  thay vì đáy (50%). Nguyên nhân gốc: dot nằm trong SVG bị CSS `rotate(-90deg)`
  nhưng góc tính theo hệ SVG chưa xoay (`goalCy = 50` = đáy SVG → xoay thành
  đông). Ring thì đúng hết (52px ở 900/1440, ẩn ở 390; gradient mint→emerald;
  dashoffset = t/60 chính xác, t=30 → 75,40 = circ/2).
- **Mọi thứ khác PASS theo số đo của QC** (không phải số builder): pill 4
  state đúng lúc (SEEKING bắt 6/6); phase bar đúng 1 `.active`, nhãn sau seek
  30 khớp từng ký tự; markers 28 past ở t=30; hồi quy 0 pageerror, MAIN 3 /
  FULL 50, seek 30 → 21:41 / 1:0, squad 22, GOL 4,83:1, FT 1:0, topbar
  full-bleed, phase counts 301/250/50 khớp 3 nguồn; không phase nào "done".
- Non-blocking N1–N5 (xem báo cáo QC): N1 dot pill chậm theo class ≤0,9s dưới
  reduced-motion; N2 3 box phase rộng bằng nhau dù nhãn 50/42/8 (kế thừa v8.1);
  N3 strip `#veoMarkers` co width 0 ở desktop 1440 (marker chồng nhau), 390
  trải đúng — có từ v8.1; **N4: "marker gap 12px" không tái hiện được ở cả 2
  version** (marker strip đặt tuyệt đối theo %, gap thay đổi theo mật độ;
  12px có lẽ là rộng marker goal) — parity giữ nên không phải regression,
  nhưng claim 12px của bên build xem như **chưa được QC xác nhận**, ghi lại
  đây cho trung thực; N5 lỗi cũ ngoài vòng.
- **Fix (build lại lần 3, md5 `b560dd0a37210375072676410f46b3da`):** 1 dòng
  trong `build_v82.py`: `ang = -Math.PI / 2 + gr * 2 * Math.PI` →
  `ang = gr * 2 * Math.PI` (SVG đã xoay -90° nên không cộng -π/2 nữa;
  gr=0 → đông SVG → xoay thành đỉnh; gr=0,5 → tây SVG → xoay thành đáy,
  khớp đúng điểm 50% của dashoffset). Đo lại của bên build: tâm vòng
  (183, 1371), tâm dot (183, 1395), offset (0, +24), góc 90° = đáy;
  dash 75,40 = circ/2 ở t=30. Ảnh `v82-1440-transport-fix.png` (tự mở xem:
  ring phủ ~50% phía trên, chấm đỏ ở đáy vòng). Đang chờ re-QC hẹp.
