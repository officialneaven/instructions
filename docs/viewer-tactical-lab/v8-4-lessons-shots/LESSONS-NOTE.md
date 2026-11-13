# LESSONS NOTE — vòng 2 (v8.4) · 2026-11-06 ~21:18 +07

- **Lệnh:** ba 2026-11-06 20:35 — "Cải thiện tiếp. Mới đạt 25%".
- **File:** `~/workspace/your_files/tactical-lab-matchviewer-real-v8-4-lessons.html`
- **md5 (cuối):** `e04a099cf3bd9a83f9fc5ed639b6398b` (12.269.076 byte). Hai lần build trước cùng nội dung trừ dòng z-index loading: `0f0f3262…` (build đầu), `8a5a8fd5…` (z-index 4) — chỉ bản cuối được giữ; xem §8 bug #1 vì sao phải build lại 2 lần.
- **Nguồn:** v8.3 md5 `2a601c3772a770d58f8b58f4965872b4` (không đổi). Builder `~/workspace/build_v84.py` (chạy lại cho cùng kết quả; lần chạy cuối báo "tokens already at 8.4.0, registry untouched").
- **Tokens:** `~/workspace/SoccerAnalystAI/viewer-tokens/tokens-v7.json` 8.3.0 → **8.4.0** (stripes `#43a047` / `#1b5e20`, hull-fill-opacity `0.1`, pitch-dark `#0e2a13`). `tokens-v8.json` không đụng.
- **Dữ liệu:** chỉ `~/workspace/SoccerAnalystAI/soccertrack-data/engine-window-v3.json` — không đổi dữ liệu, không đụng engine, không bịa tọa độ/tên/tỉ số/xG. Mọi số mới đều tính thật từ DATA (xem §4–§5–§7).
- **QC độc lập:** CHƯA làm — do agent khác làm sau. Note này là tự verify của builder, không phải QC.

## §0. Đính chính chẩn đoán vòng 1 (đọc trước khi tin các số cũ)

Chẩn đoán trong note v8.3 và trong bản nháp đầu của `build_v84.py` có 2 điểm sai, đã sửa bằng đo thật trên ảnh v8.3 (`diag-v83-*-hull-on/off.png`, `diag-analysis.txt`, `analyse_diag.py` — median theo từng kênh màu):

1. **"Token ratio 1,25" là sai — tỉ lệ thật của cặp v8.3 là 1,19** (`#3a8a3e/#2e7d32`). Tỉ lệ đo trên ảnh thật: 1,12–1,21 (1440) ở cả 3 hàng trên sân.
2. **Hull và stripe là hai nguyên nhân khác nhau, không phải một:**
   - **Olive (màu) là do hull:** hàng biên xa, 1440: hull BẬT mean RGB (98,117,38), G-R=19 (olive) vs hull TẮT (46,109,44), G-R=63 (xanh). Hull cộng +52 đỏ. Ở 390 tương tự (G-R 21 vs 68). Hàng giữa sân (50%) giống hệt nhau khi bật/tắt hull — vì dải gần đường biên (z>22) nằm ngoài cả hai hull.
   - **Stripe không đọc được (tỉ lệ) là do cặp stripe quá gần nhau, không phải do hull:** tỉ lệ đo được 1,12–1,21 ngay cả khi hull TẮT — lớp phủ chỉ dịch cả hai dải cùng chiều nên hầu như không đổi tỉ lệ.
   - **Fog không phải nguyên nhân:** `scene.fog = Fog(0x87a6c4, 220, 520)` nhưng camera cách mọi điểm sân <100 đơn vị nên fog không chạm được sân. Đèn hemisphere + sun đều trên mặt phẳng Lambert phẳng nên không làm mờ dải.
   - **Nợ (a) STATE.md "phía biên xa tối hơn phía gần" được đính chính:** theo độ sáng thì phía xa KHÔNG tối hơn (far lum 0,168 vs mid 0,136–0,146 khi hull bật); vấn đề phía xa là **màu olive do hull**, không phải độ sáng. Sau vòng này far-row G-R lên 44 (xem §1).
3. **Quan sát ngoài scope, ghi lại cho vòng 3:** hộp `.stage` cao 859px ở 1440 nhưng canvas sân chỉ 620px — giữa đáy sân và legend còn một dải đen + gradient tối (~240px). Stage giãn theo chiều cao aside; canvas không giãn theo. Ở 390 stage = 340px = đúng canvas nên không có dải này. Không sửa trong vòng này (không thuộc 7 mục).

## §1. Scope 1 — N-1 QC v8.3: sân olive, stripe không đọc được (ưu tiên 1)

**Nguyên tắc:** N-1 QC (finding từ vòng trước) + C3 màu. **Issue:** sân đọc là olive/nâu-xanh, dải stripe không phân biệt được. **How to Fix:** sửa đúng nguyên nhân đã đo (§0): (1) nới khoảng cách hai dải stripe, (2) giảm một nửa hull fill. **Conditions:** tỉ lệ luminance 2 dải ≥1,5 đo trên ảnh chụp thật; nhãn giữ contrast ≥4,5:1; hull line giữ 0,9 để shape đội vẫn rõ.

| Hạng mục | Trước (v8.3) | Sau (v8.4) |
|---|---|---|
| Stripe A / B | `#3a8a3e` / `#2e7d32` (tỉ lệ 1,19) | `#43a047` / `#1b5e20` (tỉ lệ 2,38) |
| Hull fill | 0,2 (đỏ `#dc2626` / hổ phách `#f59e0b`) | **0,1**; line giữ 0,9; token mới `pitch.hull-fill-opacity: 0.1` |
| Hemisphere ground | `0x2e7d32` | `0x1b5e20` (giữ bất biến vòng 1: stripe-b = màu ground hemi) |
| Pitch-dark (nền `#pitch3d`) | `#161718` | `#0e2a13` |
| Tỉ lệ dự đoán dưới hull 0,1 | 1,14–1,15 | 2,18–2,24 (tính sRGB alpha-mix) |

**Đo bằng gì:** pixel trên ảnh chụp thật, clip đúng rect canvas (không phải rect stage — stage chứa dải đen dưới sân, xem §0.3). Script `~/workspace/analyse_v84.py` (median từng kênh màu, 17 cửa sổ/hàng; đã sửa lỗi median tuple lexicographic của script chẩn đoán v8.3). Ảnh: `v84-{1440,900,390}-pitch.png`, hull BẬT (mặc định), t=0.

| Viewport | Far (15%) | Mid (40%) | Near (75%) | G-R far | Kết luận |
|---|---|---|---|---|---|
| 1440 (785×620) | **1,90** | **1,79** | **1,91** | 44 (v8.3: 19) | ≥1,5 ✓, xanh ✓ |
| 900 (866×380) | **1,98** | **1,79** | **1,93** | 45 | ≥1,5 ✓ |
| 390 (356×340) | **1,62** | **2,14** | **2,06** | 34 | ≥1,5 ✓ (thấp nhất 1,62) |

Tất cả 9 hàng đều ≥1,5 (v8.3: 1,06–1,21). 17/17 cửa sổ/hàng là xanh chiếm ưu thế (G>R+5 và G>B+5), trừ 2 hàng 16/17. Contrast nhãn: scrim pill `rgba(0,0,0,0.65)` trên nền dải mới cho trắng-trên-scrim 12,86–17,17:1 (cả khi dưới hull 0,1) — vượt xa 4,5:1; GOL đo live 4,83:1 (xem §9).

**Mắt thấy (§10):** sân xanh lá tươi, dải stripe xen kẽ đọc rõ như vệt cắt cỏ thật; màu olive biến mất; hull chỉ còn là đường viền mảnh đỏ/hổ phách.

## §2. Scope 2 — uxpeak #7: đơn giản, bỏ element thừa

**Nguyên tắc #7** (nguồn Maisha Ep 3, đã đính chính kênh): "Simplify — less is more". **Issue:** màn hình chính trình bày trùng lặp — cùng một thông tin xuất hiện hai lần mà không thêm gì. **How to Fix:** chỉ bỏ element TRÌNH BÀY trùng lặp, không bỏ dữ liệu thật; mỗi thứ bỏ/giữ đều ghi lý do "bỏ cái này, ai nhớ?". **Conditions:** bỏ xong không được mất dữ liệu, không được phá JS (sync/mirror đọc topbar — xem bên dưới).

| Element | Quyết định | "Bỏ cái này, ai nhớ?" / lý do giữ |
|---|---|---|
| Topbar `#scoreboard` (MU 0:0 ARS + clock) | **BỎ** | Trùng 100% hero-score + hero-clock ngay bên dưới. Topbar KHÔNG sticky (chỉ tabbar sticky) nên không cho điểm số thường trực — bỏ đi không ai mất gì. |
| Topbar `.demo` ("ENGINE 3D · SAKURA 0.7.0 · SEED 42") | **BỎ** | Cùng chuỗi đã có ở footer + alert-desc + ft-scope. Không phải dữ liệu trận đấu, chỉ là meta build. |
| Hero-clock (21:11 trong hero) | **GIỮ** | Đây là đồng hồ chính của màn hình — P1. Bỏ nó thì không còn chỗ nào hiện giờ trận đấu trong hero. |
| Bottombar (`#v8-play/#v8-seek/#v8-time`) | **GIỮ** | Trùng hero-score/hero-clock về mặt số, nhưng là BẢN SAO CÓ CHỦ Ý trên mobile (thanh điều khiển dính đáy) — khác chức năng (điều khiển), không phải trùng trình bày. |
| `#ft-score` (MU 1 – 0 ARS, frozen cuối cửa sổ) | **GIỮ** | Không trùng hero-score: hero là tỉ số TẠI THỜI ĐIỂM XEM (đổi theo seek), ft-score là tỉ số CUỐI CỬA SỔ (luôn 1–0). Hai số khác nhau về ý nghĩa. |
| Seed/meta ở footer + ft-scope ("seed 42, 50 sự kiện", "Shot/goal anim = BLANK") | **GIỮ** | Đây là BẰNG CHỨNG dữ liệu, không phải trang trí: seed + số sự kiện + cảnh báo BLANK là thứ QC và ba dùng để kiểm chứng. Bỏ đi là mất dấu vết. |

**Cái giá kỹ thuật của việc bỏ topbar (đã xử lý, không để lại bug):** `sync()` ghi `#top-clock` KHÔNG có guard (bỏ đi sẽ throw), và hero-score/hero-clock/`#v8-time` chỉ được lái qua `mirror()` đọc từ `#scoreboard`/`#top-clock`. Đã sửa: (a) guard dòng top-clock trong sync; (b) script v84 tự lái hero-score/hero-clock/v8-time từ `state.t` + DATA (`driveHero84()`, chạy trong wrapper sync + 1 lần lúc nạp). **Ghi cho QC độc lập: `#scoreboard` và `#top-clock` không còn tồn tại là DO THIẾT KẾ, không phải regression** — hero vẫn đổi đúng theo seek (0–0 → 1–0 ở t=30, xem §9).

**Mắt thấy:** topbar giờ chỉ còn brand + 3 nút hành động (50 ANALYST LENSES / Replay motion / Motion: Bật); màn hình chính gọn hơn rõ ở cả 1440 và 390.

**Đảo lại:** hoàn tác = chạy lại builder trên v8.3 mà không có 2 transform xóa topbar + guard/driveHero84 (xem `build_v84.py` § "scope 2").

## §3. Scope 3 — uxpeak #1: màn hình là một câu hỏi

**Nguyên tắc #1:** mỗi màn hình trả lời một câu hỏi. Câu hỏi màn hình chính: **"MU dẫn 1-0 như thế nào?"** **Issue:** hero cũ nói "Bàn thắng trong cửa sổ · 21:41 · Benjamin Šeško — đánh đầu từ phạt góc. Shot/goal anim = BLANK trong render data." — đáp án có đủ nhưng bị chôn sau tiền tố hành chính + cảnh báo kỹ thuật. **How to Fix:** siết copy/hierarchy có sẵn, không thêm block hay số mới. **Conditions:** tỉ số + bàn thắng + thời điểm + cách ghi bàn phải đọc được trong một cái nhìn.

| Trước | Sau |
|---|---|
| `Bàn thắng trong cửa sổ · 21:41 · Benjamin Šeško — đánh đầu từ phạt góc. Shot/goal anim = BLANK trong render data.` | `VÀO! <b>Benjamin Šeško</b> — đánh đầu từ phạt góc · 21:41` |

Cảnh báo BLANK rời khỏi hero nhưng vẫn còn ở ft-scope + player modal + alert bàn thắng — không mất thông tin, chỉ dời khỏi chỗ cần đọc nhanh. Hero-score `0 – 0` + hero-clock `21:11` ở ngay trên cùng dòng trả lời nốt nửa còn lại của câu hỏi (đang 0–0 lúc 21:11, bàn thắng đến lúc 21:41). Đo: text hero-scorer đo live ở cả 3 viewport (xem §9).

## §4. Scope 4 — uxpeak #12: neo số trong ngữ cảnh

**Nguyên tắc #12:** con số không có ngữ cảnh thì vô nghĩa. **Issue:** xG 0,21 và tốc độ tối đa 5,21 m/s đứng trơ trọi, không biết 0,21 là nhiều hay ít, 5,21 là nhanh hay chậm. **How to Fix:** neo mỗi số bằng số khác TÍNH ĐƯỢC từ cùng DATA. **Conditions:** không lấy chuẩn ngoài đời thật làm thước (không so với tốc độ cầu thủ ngoài đời).

**xG (kpi-xg-delta):** `0.06 + 0.15 · 2 sút (MU 2 · ARS 0) · TB 0.105/sút`
- Công thức: xG tổng = Σ `expectation` của 2 cú sút trong DATA — Fernandes đá phạt t=18,4 expectation 0,06 + Šeško đánh đầu từ phạt góc t=30,0 expectation 0,15 = **0,21**. Trung bình 0,105/sút. Phân đội: MU 0,21 · ARS 0,00 (ARS không sút lần nào).
- Trước: dòng này kết bằng "(không có cú sút trong cửa sổ)" — **sai sự thật** (MU có 2 sút). Đây là bug có sẵn của v8-app, sửa luôn trong vòng này (ghi vào fix, không đổ cho v8.3).
- Hiển thị: `#kpi-xg-value` = 0,21; `#ft-xg` = `0.21 (MU 0.21 · ARS 0.00) · xGoT BLANK`.

**Tốc độ tối đa (`#maxspeed` + label):** `5.21 m/s` — label `Tốc độ tối đa cửa sổ · TB 1.34 m/s · độ lệch 1.45`
- Công thức: max trên tất cả frame của tất cả cầu thủ = 5,21 m/s (Jurriën Timber, `max_speed`). TB 1,34 m/s, độ lệch chuẩn 1,45, trung vị 0,94, n=12.782 player-frame — tính từ `frames` trong engine-window-v3.json, **loại 2 khoảng reset** (17,23–18,13 và 29,23–30,13, làm tròn theo lưới frame 0,1s → 17,2–18,1 và 29,2–30,1) vì frame slide trong đó chạy 29–59 m/s (tốc độ >6 chỉ xuất hiện ở đúng 2 khoảng này, 180 player-frame). Trung bình `mean_speed` từng cầu thủ = 1,339 — khớp chéo.
- Hiển thị thêm ở FT summary: `2 sút · 1 bàn · tốc độ tối đa 5.21 m/s (Jurriën Timber)`.

## §5. Scope 5 — uxpeak #13: đúng MỘT giá trị so sánh được

**Nguyên tắc #13:** một cặp so sánh cụ thể hơn mười con số rời. **Issue:** KPI grid đã so shots, passes, mean distance — thêm nữa là trùng. **How to Fix:** thêm ĐÚNG MỘT cặp chưa có: **tổng quãng đường cả đội**. **Conditions:** tính thật từ DATA, hiển thị gọn trong FT summary (không thêm block lớn).

- Công thức: tổng `p.dist` theo đội (mỗi `p.dist` = tổng quãng đường của 1 cầu thủ trong cửa sổ, đã trừ reset).
- Kết quả: **MU 801,1 m · ARS 907,3 m · ARS hơn 106,2 m** (MU TB 72,8 m/người; ARS TB 82,5 m/người). Hàng mới `#ft-dist-teams` trong FT summary: `Quãng đường cả đội (60 s)`.
- Vì sao không chọn số đường chuyền: chuyền đã có trong KPI grid (pass MU 6 / ARS 0; pass_failed MU 2 / ARS 3) — thêm nữa là trùng, vi phạm #7.
- Mắt thấy: hàng này hiện trong FT summary ở cả 1440 và 390 (xem `v84-1440-transport.png`).

## §6. Scope 6 — uxpeak #19: empty / loading / error states

**Nguyên tắc #19:** mọi trạng thái đều phải có giao diện — loading, empty, error — không để màn hình đen/trống.

### 6a. Loading — sân đang đen lúc tải Three.js

**Issue:** `#stage-skeleton` chỉ có 1 rule background, không có position/size → div co về 0×0 (đo thật: rect 0×0 ở cả 390 và 1440, kể cả sau khi hiện lại), nền stripe không bao giờ vẽ. Lúc tải chỉ thấy gradient tối + pill tên trôi + chữ nhỏ "Đang tải mô hình 3D…".
**How to Fix:** `#stage-skeleton{position:absolute;inset:0;z-index:3}` + `::after` shimmer tái dùng keyframes `v65Shimmer` + token `--motion-duration-shimmer` (2,2s, linear — không sinh duration mới), tắt bởi toggle motion v83 và `prefers-reduced-motion`. Nền `#pitch3d` `--color-pitch-dark` #161718 → `#0e2a13` để lần sơn đầu tiên cũng xanh, không đen.
**Đo:** skeleton rect sau fix = đúng kích thước stage (390: 356×340; 900: 866×380; 1440: 785×859 — stage 1440 cao hơn canvas vì giãn theo aside, xem §0.3). Shimmer: `animationName=v65Shimmer`, `duration=2.2s` (computed style). Ảnh: `v84-{1440,900,390}-loading.png` + `v84-1440-loading-fixed.png`.
**Mắt thấy:** lúc tải giờ là dải stripe xanh phủ kín stage + pill tên cầu thủ + shimmer + chữ "Đang tải mô hình 3D…" đọc rõ ở góc dưới-trái (sau fix §8 bug #1). Shimmer trắng 14% nên trên ảnh tĩnh rất mờ — chỉ chứng minh được bằng computed style, không bắt được bằng screenshot (ghi rõ, không nhận vơ).

### 6b. Empty — lọc ra 0 event

**Đo thật trước khi làm:** đếm event theo từng nhóm chip trong DATA — Áp sát 18, Chuyền 11, Giao bóng & đổi quyền 8, Dẫn bóng 5, Phạm lỗi & cố định 3, Sút & bàn 3, Tranh chấp bóng 2. **Không có chip nào bấm được mà ra 0.** Squad team×line mọi combo ≥1; map lens mỗi nhóm ≥1; MAIN/FULL 3/50. Số 0 thật chỉ tồn tại ở các nhóm **định nghĩa trong taxonomy `EV_GROUPS` nhưng 0 event trong cửa sổ 60 s này**: Cắt bóng (interception) 0, Ném biên 0, Cứu thua 0, Thẻ vàng/vàng 2/đỏ 0, Việt vị 0, Phát bóng 0, Phá bóng 0, Hết giờ 0.
**How to Fix:** bọc `window.renderEvents` — khi danh sách lọc rỗng thì thêm block `.v84-empty`: giải thích + số đếm thật `0/50` + nút reset bấm đúng chip `#eventChips .chip[data-ev="all"]`. Không bịa trường hợp: nhóm 0 lấy từ taxonomy thật của file, số đếm từ DATA thật.
**Đo:** lái đúng đường render thật (`state.eventFilter='Cắt bóng'; renderEvents()` — cùng hàm mà chip click gọi): 0 row, `.v84-empty` hiện, text "Không có sự kiện nào ở nhóm này trong cửa sổ 60 s. Nhóm "Cắt bóng" có 0/50 sự kiện trong DATA — …", caption (sau khi MutationObserver chạy) "Đang hiện 0/50 sự kiện — bấm "Xem đủ timeline" để xem hết."; bấm nút reset → về 3 row, empty biến mất. Ảnh: `v84-{1440,900,390}-empty.png`.
**Giới hạn ghi thật (không giấu):** `buildEventChips()` chỉ sinh chip cho nhóm CÓ event trong DATA, nên **không có chip bấm được nào dẫn tới empty state trong cửa sổ 60 s này** — empty state chỉ chạm được khi filter được đặt thành nhóm taxonomy 0-event (qua state). Đã thử click thật chip "Cắt bóng": chip không tồn tại (`probe_v84_chip.mjs` — chip: null). Đây là empty state phòng thủ cho đúng đường render, không phải case bịa — nhưng QC cần biết nó chưa chạm được bằng click trong window này. Ứng viên vòng 3: hiện chip 0-event ở dạng disabled (cân nhắc — thêm 10 chip 0 có thể làm rối filter bar, vi phạm #7).

## §7. Scope 7 — uxpeak #9: endowed progress "đã xem x/3 khoảnh khắc chính"

**Nguyên tắc #9:** endowed progress — cho người dùng cảm giác đã đi được một đoạn, đừng bắt đầu ở 0% giả tạo. **Issue:** chưa có chỉ báo tiến độ xem nào. **How to Fix:** pill `#v84-progress` trong `.transport`, text `Đã xem x/3 khoảnh khắc chính`. **Conditions:** tổng số phải THẬT (MAIN = 3: 2 sút + 1 bàn), x đếm theo seek/playback thật (event đã đi qua theo thời gian xem hiện tại), không bắt đầu ở 0% giả, không bịa tổng 5.

- MAIN (tính từ DATA): sút Fernandes t=18,4; sút Šeško t=30,0; bàn Šeško t=30,0. Tổng = `main84.length` = 3, tính lúc chạy — không hardcode số 3 vào text (chỉ hardcode chữ "khoảnh khắc chính").
- Đo live (cả 3 viewport, giống hệt nhau):

| Seek | Clock | x/3 | Ghi chú trung thực |
|---|---|---|---|
| t=0 | 21:11 | **0/3** | Chưa xem khoảnh khắc nào — 0 này là thật, không phải 0% giả tạo (progress bắt đầu ở 0 vì chưa xem gì, đúng nghĩa endowed: xem tới đâu đếm tới đó) |
| t=10 | 21:21 | **0/3** | Chưa tới sút đầu (18,4) |
| t=18,4 | 21:30 | **1/3** | Vừa qua sút Fernandes |
| t=30 | 21:41 | **3/3** | Sút + bàn Šeško cùng tick → nhảy 1→3, ghi rõ là thật (2 event cùng thời điểm) |

- Mắt thấy: pill nằm ngay sau các chip nhảy nhanh "21:15 Pass / 21:30 Free kick / 21:41 Goal" trong transport (`v84-{1440,390}-transport.png`), đọc rõ "Đã xem 3/3 khoảnh khắc chính" ở t=30. Pill là `aria-live="polite"`, title giải thích MAIN là gì. Vị trí: trong `.transport` (flex-wrap) — ở 390 nó xuống hàng dưới, vẫn trong transport, không bị bottombar che (đo rect: 390 y=1713 trong document cao 3928 — phải cuộn tới transport mới thấy; đây là vị trí tự nhiên của transport, không phải lỗi).

## §8. Bug tự bắt (3 bug + 1 false alarm)

**Bug #1 — skeleton fix che mất chữ "Đang tải…" (nặng nhất, phải build lại 2 lần).**
Sau khi cho skeleton `inset:0`, chữ `#glb-status` (z-index auto) bị chôn dưới nền stripe — lúc tải thật người dùng sẽ thấy stripe + pill tên nhưng KHÔNG thấy chữ đang tải. Phát hiện khi soi ảnh loading: không thấy text đâu, đo `elementFromPoint` tại tâm text → trả về skeleton. Fix lần 1: `#glb-status{z-index:4}` — vẫn chưa đủ: đo lại thì tâm text trả về SPAN của legend (`.stage-bottom` z-index 7, cùng góc dưới-trái; legend cao 63px ở 1440/900 nhưng 97px ở 390 nên không có một bottom offset nào né được ở mọi width). Fix lần 2 (bản cuối): `#glb-status{z-index:8}` — đo lại `topIsStatus: true`, text đọc rõ trên ảnh (`v84-1440-loading-fixed.png`). Trong vài giây tải, pill trạng thái đè lên pill đầu của legend (đọc được, hơi chồng — ghi rõ, không giấu). Bài học: sửa một lớp phủ thì phải đo lại toàn bộ stack z-index ở góc đó, không chỉ lớp mình sửa.

**Bug #2 — tỉ lệ token 1,25 trong note v8.3 là sai (đính chính, xem §0).**
Bắt khi đối chiếu lại phép tính trước khi build: cặp `#3a8a3e/#2e7d32` cho 1,19 chứ không phải 1,25. Kéo theo chẩn đoán "hull làm mờ stripe" cũng sai một nửa — hull làm olive (màu), cặp stripe làm mờ dải (tỉ lệ). Đã sửa cả docstring builder lẫn note này.

**Bug #3 — caption "Đang hiện 3/50" sau khi lọc 0-event (false alarm, KHÔNG phải bug sản phẩm).**
Probe đầu đọc caption ngay cùng tick với `renderEvents()` → vẫn "3/50" trong khi list đã 0 row. Nghi là caption không cập nhật — kiểm tra code: caption do `tagGoals()` cập nhật qua MutationObserver (chạy sau microtask), không phải đồng bộ. Đo lại sau 600ms: caption đúng "Đang hiện 0/50 sự kiện — …". Bài học: đọc DOM ngay sau mutate mà không chờ observer là đo sai, không phải lỗi code.

**Quan sát chưa phải bug (ghi lại):** dải đen dưới sân ở desktop (§0.3) — layout, ngoài scope, để vòng 3.

## §9. Bảng verify (probe `probe-v84.json`, Playwright headless Chromium, file://)

Full probe chạy trên bản build đầu (`0f0f3262…`); bản cuối (`e04a099c…`) chỉ khác 1 dòng z-index `#glb-status` (4→8) + comment — các gate dưới không bị ảnh hưởng; loading state đã verify lại riêng trên bản cuối (`probe_v84_glb3.mjs`: topIsStatus true, 0 pageerror).

| Kiểm tra | 390 | 900 | 1440 | Đạt? |
|---|---|---|---|---|
| pageerror | 0 | 0 | 0 | ✓ |
| Tràn ngang (docW = innerW) | 390=390 | 900=900 | 1440=1440 | ✓ |
| Topbar full-bleed | 390 | 900 | 1440 | ✓ |
| MAIN / FULL | 3 / 50 | 3 / 50 | 3 / 50 | ✓ |
| Squad | 22 | 22 | 22 | ✓ |
| GOL contrast (trắng trên #dc2626) | 4,83:1 | 4,83:1 | 4,83:1 | ✓ ≥4,5 |
| FT score lúc tải / sau seek 30 | MU 1 – 0 ARS / 1 – 0 ARS | như 390 | như 390 | ✓ |
| Seek 30 → clock 21:41 + hero 1 – 0 | ✓ | ✓ | ✓ | ✓ |
| Hero lúc tải 0 – 0 / 21:11 | ✓ | ✓ | ✓ | ✓ |
| Nhãn cắt / dưới topBar (topSafe 64px) | 0 (9 nhãn) | 0 (13 nhãn) | 0 (9 nhãn) | ✓ hồi quy v8.3 |
| Tap target play/motion/camera/seek | 44px ×4 | 44px ×4 | 44px ×4 | ✓ |
| Motion C7: goal glow `v83GoalGlow` + hero countup | ✓ (glow class on, anim v83GoalGlow) | ✓ | ✓ | ✓ |
| Motion-ON context riêng (reduced-motion: no-preference) | — | — | glow opacity 0,85; phase fade class có | ✓ |
| Reduced-motion mặc định | Motion: Bật (headless lần này không match reduce — khác probe v8.3; toggle vẫn hoạt động, `body.v83-no-motion` tắt khi bật reduce) | | | ghi nhận |
| Stripe ratio (ảnh thật, §1) | 1,62–2,14 | 1,79–1,98 | 1,79–1,91 | ✓ ≥1,5 |
| Progress x/3 (§7) | 0→1→3 | 0→1→3 | 0→1→3 | ✓ |
| Empty state (§6b) | 0 row + block + reset về 3 | như 390 | như 390 | ✓ |
| Skeleton rect / shimmer | 356×340 / v65Shimmer 2,2s | 866×380 | 785×859 | ✓ |
| `#scoreboard`/`#top-clock`/`.demo` còn không | không / không / không (do thiết kế, §2) | | | ✓ |

## §10. Mắt thấy (tự mở ảnh, không tin số suông)

- **1440 viewport (`v84-1440-viewport.png`, t=0):** topbar gọn (chỉ brand + 3 nút); hero "MU 0 – 0 ARS 21:11" + "VÀO! Benjamin Šeško — đánh đầu từ phạt góc · 21:41"; sân XANH TƯƠI, dải stripe xen kẽ đọc rõ; nhãn Rashford/Zubimendi/Calafiori/Fernandes/Amad/Šeško/Timber/Rice/Mainoo đều đọc được, không cắt. Panel phase hiện "5.21 m/s · Tốc độ tối đa cửa sổ · TB 1.34 m…".
- **1440 pitch (`v84-1440-pitch.png`):** dải stripe sáng/tối xen kẽ rõ như vệt cắt cỏ; biên xa xanh, không olive; đường viền hull mảnh đỏ/hổ phách còn thấy nhưng không nhuộm màu.
- **390 viewport + pitch:** như trên ở mobile; hero scorer xuống 2 dòng vẫn đọc tốt; transport dính đáy hiện play + 21:11 + slider + "Next goal →".
- **Goal t=30 (`v84-*-goal.png`):** cầu thủ dồn về vị trí bàn thắng (Amad, Šeško, Fernandes…), stripe vẫn rõ; rail hiện GOL "VÀO! Benjamin Šeško…".
- **Transport (`v84-{1440,390}-transport.png`):** pill "Đã xem 3/3 khoảnh khắc chính" nằm sau chip "21:41 Goal"; FT summary hiện đủ hàng mới "QUÃNG ĐƯỜNG CẢ ĐỘI (60 S): MU 801.1 m · ARS 907.3 m · ARS hơn 106.2 m" + "SÚT / BÀN THẮNG: 2 sút · 1 bàn · tốc độ tối đa 5.21 m/s (Jurriën Timber)".
- **Loading (`v84-1440-loading-fixed.png`):** stripe xanh phủ kín stage + pill tên + chữ "Đang tải mô hình 3D…" đọc rõ ở góc dưới-trái (đè nhẹ lên pill legend — xem §8 bug #1). Shimmer trên ảnh tĩnh gần như không thấy (trắng 14%, xem §6a).
- **Empty (`v84-1440-empty.png`):** rail hiện "0 EVENTS · MAIN", caption "Đang hiện 0/50 sự kiện…", block giải thích + nút "Hiện tất cả sự kiện" rõ ràng.
- **Còn xấu (ghi thật):** dải đen trống dưới sân ở desktop (1440/900) vẫn thấy rõ trong ảnh goal và transport — stage cao hơn canvas ~240px. Không sửa vòng này (xem §0.3, ứng viên vòng 3).

## §11. Cố tình chưa áp + ứng viên vòng 3

**File HOC mới sau watermark vòng 1 (2026-11-06 17:43) — đã kiểm tra mtime, KHÔNG ép vào scope cố định của vòng 2:**

| Nguồn mới | Nội dung | Vì sao chưa áp vòng này |
|---|---|---|
| `charles-liu/HOC-CHARLES-LIU-MOTION-RULES.md` (20:49) | 21 motion rules, C7: stagger 30ms/row, pulse khi goal confirm, entrance ease-out, exit ×0,8 | Áp được cho event list / goal motion — để vòng 3 (cần quyết có đổi motion v83 không) |
| `charles-liu/HOC-CHARLES-LIU-INSTAGRAM-ALGORITHM.md` | C12 thuật toán Instagram | Không áp cho viewer |
| Maisha Ep 7 (journey maps), Ep 10 (wireframes) | — | Chưa có điểm áp trực tiếp cho viewer |
| Maisha Ep 11 (color theory, C3) | Harmony, semantic colour, shade scale 50–900, "never colour alone" | Ứng viên vòng 3: rà lại màu semantic (đỏ/hổ phách hull, GOL/SHT) theo thang shade |
| Maisha Ep 15 (responsive/a11y, C10/C11) | Bài chính đầu tiên của C11 | Ứng viên vòng 3: audit a11y (focus, aria) của viewer |
| evondevKit (Trần Anh Tuấn) — **ĐÃ HỌC XONG tối 06/11** | 2 bài (phương pháp + chống AI Slop), 6 rules R-37→42; đối chiếu: luật nhà thắng ở I13 focus và glow (glow chỉ cho 1 điểm nhấn đã chọn) | Ứng viên vòng 3: probe --stress bổ sung cho QC nhà; tổng bài học tới tối 06/11: **53 bài** (48 video + 2 Charles Liu + 1 Ania Kubow + 2 evondevKit), skill draft 39 rules |
| David Mraz (@davidm_ai, Atheros) — nguồn thứ 6, ba quyết theo dõi dài hạn tối 06/11 | Trọng tâm giao diện/layout game — đang cần cho viewer; YouTube @davidm_ai crawl chưa hiện video, agent đang tìm | Chưa có bài học cụ thể → vòng sau |
| FC 27 vs Sakura (`~/workspace/your_files/fc27-engine-comparison/FC27-VS-SAKURA-MECHANISMS.md`, lệnh ba 20:37) | Top 5 cơ chế nên mượn (chạy chỗ né việt vị, việt vị deterministic, pressing positioning + trigger, ramp tăng tốc, game-state machine) + học ngược FC 27 → FIFA 17 → PES 2021 → eFootball đang nghiên cứu | Việc engine, không phải viewer UI — không thuộc vòng này |

**Nợ còn lại (từ STATE.md + vòng này):** (a) dải đen dưới sân ở desktop — stage 859 vs canvas 620 (§0.3); (b) hero 40px ngoài thang chữ 12/14/16/20 (nợ từ v8); (c) glow bàn thắng 1,2s không bắt được bằng screenshot tĩnh dưới SwiftShader (chỉ chứng minh bằng freeze-frame + DOM — trên máy thật sẽ thấy); (d) empty state chưa chạm được bằng click trong window này (§6b); (e) chip 0-event dạng disabled — cần quyết có hiện không (§6b); (f) loading text đè nhẹ lên pill legend trong vài giây tải (§8 bug #1).

## §12. File + bằng chứng

- Viewer: `~/workspace/your_files/tactical-lab-matchviewer-real-v8-4-lessons.html` — md5 `e04a099cf3bd9a83f9fc5ed639b6398b`
- Builder: `~/workspace/build_v84.py` (+ `~/workspace/probe_v84.mjs`, `~/workspace/analyse_v84.py`, `~/workspace/diag_v84_stripe.mjs`)
- Note này: `~/workspace/your_files/v8-4-lessons-shots/LESSONS-NOTE.md`
- Số đo: `probe-v84.json` (full probe 390/900/1440 + motion-on), `stripe-measurement.txt` (pixel stripe), `diag-v83-*.png` + `diag-v83-stripe.json` + `diag-analysis.txt` (chẩn đoán v8.3)
- Ảnh: `v84-{390,900,1440}-viewport.png`, `v84-{390,900,1440}-pitch.png`, `v84-{390,900,1440}-goal.png`, `v84-{390,900,1440}-empty.png`, `v84-{390,900,1440}-loading.png`, `v84-1440-loading-fixed.png`, `v84-{390,1440}-transport.png`, `v84-390-empty-chip.png`
- md5 bản cũ không đổi: v8.1 `6bc9fc94…`, v8.2 `b560dd0a…`, v8.3 `2a601c37…`, v8-rebuild `ade98061…`
- **Không deploy, không đăng công khai, không push repo nào.**

## §13. PHỤ LỤC — Verify độc lập của người hoàn thiện vòng (không dùng số của builder)

Builder vòng 2 bị interrupted sau khi build + probe xong; người hoàn thiện đã đo lại toàn bộ bằng script riêng (`verify-v84.mjs`, chạy tách từng viewport) + tính lại số DATA bằng Python + tự mở ảnh. Kết quả `verify-v84.json` (ghép từ 4 log chạy: 1440 ~149 s, 900 ~190 s, 390 ~133 s, motion ~25 s).

### §13.1 Xác nhận lại từng gate của §9 (số của người hoàn thiện)

| Kiểm tra | 390 | 900 | 1440 | Khớp §9? |
|---|---|---|---|---|
| pageerror / console-error | 0 / 0 | 0 / 0 | 0 / 0 | ✓ |
| Tràn ngang (docW = innerW) | 390=390 | 900=900 | 1440=1440 | ✓ |
| Topbar full-bleed; `#scoreboard`/`#top-clock`/`.demo` | 390; null/null/null | 900; null/null/null | 1440; null/null/null | ✓ |
| MAIN / FULL / về MAIN | 3 / 50 / 3 | 3 / 50 / 3 | 3 / 50 / 3 | ✓ |
| Squad | 22 | 22 | 22 | ✓ |
| GOL contrast | 4,83:1 | 4,83:1 | 4,83:1 | ✓ |
| FT lúc tải / sau seek 30 | MU 1 – 0 ARS / MU 1 – 0 ARS | như 390 | như 390 | ✓ |
| Hero lúc tải 0–0 / 21:11; seek 30 → 1–0 / 21:41 | ✓ | ✓ | ✓ | ✓ |
| Hero-scorer | `VÀO! Benjamin Šeško — đánh đầu từ phạt góc · 21:41` | như 390 | như 390 | ✓ |
| Nhãn cắt / dưới topBar (topSafe 64px) | 0 (8 nhãn thấy) | 0 (12 nhãn thấy) | 0 (9 nhãn thấy) | ✓ (số nhãn thấy dao động theo thời điểm/camera: §9 ghi 9/13/9 — đều 0 cắt) |
| Tiến độ x/3 | 0/3 → 1/3 (t=18,4) → 3/3 (t=30) | như 390 | như 390 | ✓ |
| xG delta | `0.06 + 0.15 · 2 sút (MU 2 · ARS 0) · TB 0.105/sút` | như 390 | như 390 | ✓ |
| Max speed + label | `5.21 m/s` + `Tốc độ tối đa cửa sổ · TB 1.34 m/s · độ lệch 1.45` | như 390 | như 390 | ✓ (xem N-1 §13.3 về cắt chữ ở 1440) |
| Team distance | `MU 801.1 m · ARS 907.3 m · ARS hơn 106.2 m` | như 390 | như 390 | ✓ |
| Empty state ('Cắt bóng') | 0 row + `.v84-empty` (0/50 thật) + reset → 3 row | như 390 | như 390 | ✓ |
| Skeleton rect / position / shimmer | 356×340 / absolute / v65Shimmer 2.2s | 866×380 | 785×859 | ✓ |
| Motion toggle mặc định (context no-preference) | `Motion: Bật`, pressed=true, body không `v83-no-motion` | như 390 | như 390 | ✓ |
| Motion-ON 1440 (reduced-motion: no-preference) | — | — | glow `v83-goal-glow-on`, anim `v83GoalGlow`, opacity 0.85, hero countup true, hero 1–0; phase fade 5→30 fire cả `#phase-desc` + `#phaseStepLabel` | ✓ |

### §13.2 Số DATA tính lại độc lập bằng Python (từ DATA nhúng trong HTML + `engine-window-v3.json`)

- xG: parts [0.06, 0.15] (từ `expectation=` trong note 2 cú sút), tổng 0.21, TB 0.105, cả 2 sút đều MU (MU_AMC1 Fernandes đá phạt t=18,4; MU_STC1 Šeško đánh đầu t=30,0) ✓.
- Tốc độ: n=12.782 player-frame (trừ 2 khoảng reset làm tròn lưới 0.1 s: 17.2–18.1 và 29.2–30.1), max 5.21, mean 1.34, std 1.45 ✓. (`_xG` và `_main` không có trong DATA tĩnh — được enrich lúc runtime từ note; đã kiểm chứng qua text hiển thị + note gốc.)
- Team distance: tổng `p.dist` MU 801.1 m, ARS 907.3 m, chênh 106.2 m ✓.
- Stripe (đo lại bằng PIL trên ảnh `verify-*-pitch.png`, phương pháp min/max của median 17 cửa sổ — khác phương pháp của builder nên số khác, cùng kết luận): 1440: 3.46/2.04/2.20; 900: 2.30/3.38/2.20; 390 (hàng sân): 3.42/4.06; kiểm tra lại 390 ở 25%/50%/85%: 4.12/2.54/3.66. Tất cả ≥1.5 ✓. G-R mỗi hàng 34–71 (xanh chiếm ưu thế).

### §13.3 Mắt thấy của người hoàn thiện (ảnh `verify-*.png`, tự mở)

- **1440 viewport:** topbar gọn (chỉ brand + 3 nút); hero + scorer 1 dòng; sân xanh lá, stripe dọc đọc được; nhãn Rashford/Zubimendi/Calafiori/Fernandes/Amad/Šeško/Timber/Rice/Mainoo nguyên vẹn, không cắt. Phase card "Chuyển trạng thái tấn công" active viền xanh.
- **390 viewport:** hero scorer xuống 2 dòng vẫn đọc tốt; tab "Analysis" hiện đủ ở mép phải (không cắt); sân xanh + stripe + nhãn đầy đủ; bottom bar Play + scrub + Next goal đủ.
- **Pitch cận (1440 + 390):** dải stripe sáng/tối xen kẽ rõ như vệt cắt cỏ; biên xa xanh, không olive; hull chỉ còn ánh đỏ/amber rất nhẹ quanh cụm cầu thủ.
- **Loading (`verify-1440-loading.png`):** skeleton vẽ stripe dọc xanh phủ kín stage + dot tên cầu thủ (Lamm, Mazr, Tzol, Rash, Timb…) trên nền xanh, không còn đen. Shimmer trên ảnh tĩnh gần như không thấy (đồng ý với §6a).
- **Empty (`verify-390-empty.png`):** ảnh này không thấy hộp empty (trang không scroll tới rail lúc chụp — xem N-3); đo DOM thì đúng. Ảnh cho thấy phase card + metric 5.21 với label đầy đủ ở 390.

### §13.4 Ghi chú không chặn — cho QC độc lập + vòng 3

- **N-1 (mắt thấy, người hoàn thiện):** label neo tốc độ tối đa bị cắt bằng "…" trong rail insight hẹp ở 1440 (`Tốc độ tối đa cửa sổ · TB 1.34 m…` — phần `· độ lệch 1.45` không thấy; DOM đủ chữ). Ở 390 card rộng hơn nên hiện đủ `TB 1.34 m/s · độ lệch 1.45`. Không phải lỗi dữ liệu, nhưng là nội dung mới của vòng này bị che một nửa ở desktop. Vòng 3 nên rút ngắn label hoặc nới card. QC kiểm tra lại bằng đo rect/clamp.
- **N-2:** `#glb-status` đo được `glbVisible=false` sau khi tải xong (text auto-hide sau load, pre-existing — code chỉ `getElementById` rồi xử lý ở script v8-app, không còn hiện sau load). Fix z-index 8 (§8 bug #1) chỉ kiểm chứng được trong lúc tải thật — QC nên verify bằng fresh load / network chậm, không chỉ re-show skeleton sau load.
- **N-3:** ảnh empty-state (`verify-*-empty.png` và cả `v84-*-empty.png` của builder) không thấy hộp empty vì trang không scroll tới rail lúc chụp — đo DOM thì đúng (0 rows + `.v84-empty` + reset hoạt động). QC chụp lại khi đã scroll tới rail.
- **N-4:** reduced-motion mặc định (`Motion: Tắt`) KHÔNG được verify lại trong v8.4 — các context của người hoàn thiện mặc định no-preference (`matchMedia('(prefers-reduced-motion: reduce)')` = false), toggle mặc định `Bật` là đúng trong context đó. Lần cuối xác minh là QC v8.3. QC v8.4 phải check context reduced-motion.
- **N-5 (đã ghi ở §0.3/§11, xác nhận lại):** stage box cao hơn canvas ở 1440 (stageH 859 vs canvas 620) — dải đen + gradient dưới đáy sân. Không sửa vòng này.
- **N-6:** hàng far-15% ở ảnh pitch 390 đo tỉ lệ 1.00 là do hàng đó rơi vào vùng overlay UI tối trên đỉnh sân (mean RGB 31,33,35), không phải sân. Đo lại ở hàng sân thật (25%/50%/85%) thì 4.12/2.54/3.66. Không phải lỗi sản phẩm — lỗi cách chọn hàng đo.

### §13.5 Bug quy trình của người hoàn thiện (không phải lỗi sản phẩm)

Lần chạy verify full (3 viewport + motion) vượt timeout shell 600 s, crash ở bước emptyReset của viewport 390, không lưu được JSON (chỉ còn ảnh). Khắc phục: chạy tách từng viewport (1440 ~149 s, 900 ~190 s, 390 ~133 s, motion ~25 s), ghi JSON dần sau mỗi viewport, ghép 4 log thành `verify-v84.json`. Không mất dữ liệu. Bài học: probe nặng (SwiftShader + file 12 MB) phải chia nhỏ, không chạy 1 lần 600 s.

### §13.6 Bàn giao builder cũ → người hoàn thiện

| Hạng mục | Builder vòng 2 đã làm xong | Người hoàn thiện làm nốt |
|---|---|---|
| File v8.4 + `build_v84.py` | Xong (md5 `e04a099c…`) | Không rebuild lại; chỉ verify |
| Tokens 8.4.0 | Xong | Xác nhận trên disk |
| Probe builder (`probe-v84.json`, `stripe-measurement.txt`, ảnh v84-*) | Xong | Dùng làm đối chiếu, không dùng làm bằng chứng chính |
| Diag N-1 (`diag-v83-*.json/png`, `diag-analysis.txt`) | Xong | Đọc lại, ghi vào note §0–§1 |
| LESSONS-NOTE.md (§0–§12) | **Đã có** (29K, 207 dòng, 21:20 +07) — task giao ban đầu ghi "CHƯA CÓ" là chưa cập nhật; không ghi đè, chỉ append §13 này | Append §13 (verify độc lập + mắt thấy + N-1→N-6 + bug quy trình) |
| Verify độc lập | Chưa có | `verify-v84.mjs` + `verify-v84.json` + số DATA tính lại bằng Python (§13.1–§13.2) |
| QC độc lập | Chưa có | Spawn QC riêng (xem `QC-INDEPENDENT.md`) |
| STATE.md | Vẫn v8.3, in-progress true | Cập nhật v8.4, in-progress false (xem `~/workspace/your_files/v8-loop/STATE.md`) |

- Viewer: `~/workspace/your_files/tactical-lab-matchviewer-real-v8-4-lessons.html` — md5 `e04a099cf3bd9a83f9fc5ed639b6398b`
- Builder: `~/workspace/build_v84.py` (+ `~/workspace/probe_v84.mjs`, `~/workspace/analyse_v84.py`, `~/workspace/diag_v84_stripe.mjs`)
- Note này: `~/workspace/your_files/v8-4-lessons-shots/LESSONS-NOTE.md`
- Số đo: `probe-v84.json` (full probe 390/900/1440 + motion-on), `stripe-measurement.txt` (pixel stripe), `diag-v83-*.png` + `diag-v83-stripe.json` + `diag-analysis.txt` (chẩn đoán v8.3)
- Ảnh: `v84-{390,900,1440}-viewport.png`, `v84-{390,900,1440}-pitch.png`, `v84-{390,900,1440}-goal.png`, `v84-{390,900,1440}-empty.png`, `v84-{390,900,1440}-loading.png`, `v84-1440-loading-fixed.png`, `v84-{390,1440}-transport.png`, `v84-390-empty-chip.png`
- md5 bản cũ không đổi: v8.1 `6bc9fc94…`, v8.2 `b560dd0a…`, v8.3 `2a601c37…`, v8-rebuild `ade98061…`
- **Không deploy, không đăng công khai, không push repo nào.**
