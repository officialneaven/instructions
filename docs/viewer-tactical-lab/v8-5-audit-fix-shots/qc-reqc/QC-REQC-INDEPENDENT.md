# RE-QC ĐỘC LẬP — viewer v8.5 sau vòng sửa QC FAIL

- **File QC:** `~/workspace/your_files/tactical-lab-matchviewer-real-v8-5-audit-fix.html`
- **md5:** `5aded884715be38b7f8faab1c9ce49a4` — kiểm tra **trước khi đo và cuối QC, không đổi**
- **Ngày QC:** 2026-11-07 (rạng sáng → sáng, +07)
- **QC:** agent độc lập (không phải người build/sửa). Không sửa file viewer, không deploy, không push repo, không đụng engine.
- **Trạng thái:** ☐ Not done (re-QC PASS ≠ green_bug_free; không ghi Done)

## VERDICT: PASS — 0 finding chặn, 0 finding không chặn

Cả 3 finding của QC trước đều đã hết theo đo lại của riêng tôi:

| Finding cũ | Kết quả re-QC |
|---|---|
| **F-B1 (chặn):** mở card xG ở 390 vỡ layout KPI (card "Chuyền thành công" bóp 34px) | **HẾT** — 360/375/390, mọi card giữ full-width khi mở rộng, grid giữ 1 cột, thu về khôi phục đúng; mắt thấy ảnh 360 + 390 |
| **NB-1:** bấm card map không đổi counter (selected và counter lệch) | **HẾT** — bấm 1→7, counter khớp ở cả 3 viewport, kể cả card 6–7 ở 900 và 5–7 ở 1440 (chỗ từng snap-back); sau 2,5s vẫn đúng; mắt thấy counter "7 / 7" + card 07 selected ở 1440 và 390 |
| **NB-2:** chip avatar/tên modal cắt nửa ở mép trên trong 1 ảnh 390 | **KHÔNG TÁI HIỆN** — 8/8 đo hình học sạch (4 cầu thủ × 2 thời điểm), 2 ảnh modal sạch (Lammens, Šeško chụp lại) |

Hồi quy đầy đủ PASS cả 3 viewport + reduced-motion 1440; đối chiếu 9 vi phạm audit gốc: **8 hết, 1 không áp với lý do đúng (R-53)**.

## Phương pháp (đo lại hoàn toàn, không dùng số builder/QC cũ)

- **Playwright headless Chromium** (`~/tools/pw/node_modules/playwright`, chromium-1243, SwiftShader), `file://`, chạy **tuần tự, 1 Chromium 1 lúc** (RAM ~8GB).
- Script re-QC tự viết (không copy probe/verify của builder hay QC cũ; NOTE.md §8 và QC-INDEPENDENT.md chỉ đọc để biết cần kiểm gì):
  - [reqc_fb1.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1.mjs) — F-B1 360/375/390 (mở xG + 1 card khác, thu về)
  - [reqc_fb1_xg.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1_xg.mjs) — F-B1 follow-up: mở đúng card xG theo label + chụp ảnh 360/390
  - [reqc_nb1.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1.mjs) — NB-1 bấm card 1→7 ở 390/900/1440, chờ 2,5s, cuộn về đầu bằng `scrollTo behavior:'instant'`
  - [reqc_nb1_release.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_release.mjs) — phân biệt khóa click: lấy mẫu counter mỗi 1s trong 10s + đếm rAF + gọi trực tiếp hàm sync
  - [reqc_nb2.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2.mjs) + [reqc_nb2_reshoot.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2_reshoot.mjs) — NB-2 modal 390, 4 cầu thủ × 2 thời điểm
  - [reqc_regr.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_regr.mjs) — hồi quy 390/900/1440 + reduced 1440 (lần đầu chết do timeout 900s của chính lệnh exec của tôi, xem § Sự cố)
  - [reqc_reduced.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_reduced.mjs) — reduced-motion 1440 chạy lại riêng, đủ
  - [reqc_stripe_clips.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe_clips.mjs) + [reqc_stripe.py](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe.py) + [reqc_stripe_1440.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe_1440.mjs) — stripe: chụp viewport rồi cắt theo rect `#stage` đo thật (element screenshot `#stage` treo dưới SwiftShader), đo luminance 6 hàng × 17 cửa sổ
  - [reqc_nb1_shots.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_shots.mjs) — chụp tab Analysis sau khi bấm card 7 (1440 + 390)
- Bấm card/tab/row bằng JS `.click()` trong `page.evaluate` (không nuốt lỗi bằng `.catch()` câm); seek qua `window._veoSlider.set(t)`; `goto` với `domcontentloaded` + `waitForSelector('#hero-score', attached)`; screenshot bọc try/catch timeout 25s; JSON lưu incremental sau mỗi bước/viewport.
- **md5 các bản cũ không đổi** (kiểm cuối QC): v8.1 `6bc9fc94…`, v8.2 `b560dd0a…`, v8.3 `2a601c37…`, v8.4 `e04a099c…`.

## A. F-B1 — HẾT (đo đủ 3 rộng 1 cột)

[reqc_fb1.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1.json) · [reqc_fb1_xg.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1_xg.json)

| | 360 | 375 | 390 |
|---|---|---|---|
| Trước mở: grid / 4 card | 1 cột 328px / đều 328px | 1 cột 343px / đều 343px | 1 cột 358px / đều 358px |
| Mở card **xG** (đúng card, theo label) | xG 328×251,8; 3 card còn lại giữ 328 | xG 343×230,8 (đo ở lần 1: Sút mở 343×208,8) | xG 358×230,8; 3 card còn lại giữ 358 |
| Mở thêm card "Chuyền thành công" | pass 328×229,8; các card khác giữ 328 | pass 343×229,8; các card khác giữ 343 | pass 358×229,8; các card khác giữ 358 |
| Thu về | đúng kích thước ban đầu (xG 328×168,8 / 343×147,8 / 358×147,8) | đúng | đúng |
| Tràn ngang | docW 360 = innerW | docW 375 = innerW | docW 390 = innerW |
| pageerror | 0 | 0 | 0 |

- Grid giữ **1 cột duy nhất** (`gridTemplateColumns: 328px / 343px / 358px`) trước, trong và sau khi mở rộng ở cả 3 rộng — không còn sinh cột implicit 34px như QC FAIL đo được. Card mở rộng hiện đúng nội dung thêm: "Bruno Fernandes · 21:30 xG 0.06; Benjamin Šeško · 21:41 xG 0.15; Tổng xG 2 cú sút 0.21".
- Chỉ 1 card mở tại 1 thời điểm (bấm card khác thì card cũ thu lại) — hành vi nhất quán ở cả 3 rộng.
- **Mắt thấy** [reqc_fb1_390_kpi_xg_expanded.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1_390_kpi_xg_expanded.png): card xG mở full-width, liệt kê 2 cú sút + tổng 0.21 + "－ Thu lại"; card "Sút", "Chuyền thành công", "Quãng đường TB" full-width nguyên vẹn, không card nào bóp/méo. Ảnh 360 tương tự ([reqc_fb1_360_kpi_xg_expanded.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1_360_kpi_xg_expanded.png)).
- Lưu ý đo: lần chạy đầu, hàm bấm theo substring 'xG' bấm nhầm card "Sút" (text của card Sút chứa 'xG') — đã chạy lại follow-up bấm đúng card xG theo `.kpi-label` bắt đầu bằng 'xG'; cả hai card mở rộng đều không vỡ layout.

## B. NB-1 — HẾT (counter khớp card được bấm ở cả 3 viewport)

[reqc_nb1.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1.json) · [reqc_nb1_release.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_release.json)

Bấm lần lượt card 1→7 bằng JS `.click()` (tab Analysis đã mở trước — đo khi tab ẩn thì `#maps` ẩn, số đo vô giá trị):

| Bấm card | 390: counter / selected / scrollLeft | 900 | 1440 |
|---|---|---|---|
| 1 | 1 / 7 · 0 · 0 | 1 / 7 · 0 · 0 | 1 / 7 · 0 · 0 |
| 2 | 2 / 7 · 1 · 268 | 2 / 7 · 1 · 268 | 2 / 7 · 1 · 268 |
| 3 | 3 / 7 · 2 · 536 | 3 / 7 · 2 · 536 | 3 / 7 · 2 · 536 |
| 4 | 4 / 7 · 3 · 804 | 4 / 7 · 3 · 804 | 4 / 7 · 3 · 654 (= max) |
| 5 | 5 / 7 · 4 · 1072 | 5 / 7 · 4 · 1034 (= max) | 5 / 7 · 4 · 654 (= max) |
| 6 | 6 / 7 · 5 · 1340 | 6 / 7 · 5 · 1034 (= max) | 6 / 7 · 5 · 654 (= max) |
| 7 | 7 / 7 · 6 · 1544 (= max) | 7 / 7 · 6 · 1034 (= max) | 7 / 7 · 6 · 654 (= max) |
| Sau chờ 2,5s | **7 / 7 · 6** | **7 / 7 · 6** | **7 / 7 · 6** |

- **Card cuối đã hết snap-back:** card 6–7 ở 900 và card 5–7 ở 1440 giữ đúng counter/selected dù `scrollLeft` kẹt ở max (1034 / 654) — đúng cơ chế khóa click builder mô tả (`__mapClickIdx85`/`__mapClickLeft85` ghi đúng sau mỗi lần bấm).
- **Mắt thấy:** [reqc_nb1_1440_analysis_card7.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_1440_analysis_card7.png) — counter "7 / 7" cạnh "Swipe to explore →", card 07 "Progressive passes" viền xanh selected, toast "Progressive passes · Không phân lớp progression"; [reqc_nb1_390_analysis_card7.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_390_analysis_card7.png) — tương tự ở 390, card 07 hiện trong khung, không tràn ngang.

### B.1. Nhả khóa khi cuộn tay về đầu — logic đúng, delivery bị frame đóng băng (artifact headless, KHÔNG phải finding)

Sau khi bấm card 7, `scrollTo({left:0, behavior:'instant'})`:

| | 390 | 900 | 1440 |
|---|---|---|---|
| 400ms sau cuộn | 7 / 7 · sel 6 · left 0 | 7 / 7 · sel 6 · left 0 | 7 / 7 · sel 6 · left 0 |
| 2s sau cuộn | 7 / 7 · sel 6 | **1 / 7 · sel 0** | 7 / 7 · sel 6 |
| 10s sau cuộn (lấy mẫu mỗi 1s) | 7 / 7 · sel 6 (10/10 mẫu) | — | 7 / 7 · sel 6 (10/10 mẫu) |

Phân biệt bằng đếm rAF (chạy riêng [reqc_nb1_release.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_release.mjs)):

- rAF baseline trước khi bấm: **65–70 tick / 2s** (~32–35fps) — frame chạy bình thường.
- rAF trong 10s sau `scrollTo` về đầu: **1 tick / 10s** ở cả 390 và 1440 — frame đóng băng hoàn toàn ngay sau lần cuộn đó. IntersectionObserver chỉ giao callback ở bước render; frame không chạy thì IO không giao, counter không thể cập nhật — đúng artifact headless đã biết (task brief cũng ghi "frame đóng băng dưới headless").
- **Chẩn đoán trực tiếp:** gọi `__syncMapCounter85()` ngay sau 10s chờ → counter về **"1 / 7", selected 0** ngay lập tức ở cả 390 và 1440 (lock vars không đổi: lockIdx 6 / lockLeft 1544·654) — guard logic tự nó đúng: khi sync chạy, hình học thắng và khóa nhả đúng. Ở 900, IO giao được trong 2s nên counter tự về "1 / 7" không cần gọi tay; cuộn tới card 4 sau đó cũng về "4 / 7" · sel 3.
- Kết luận: **không phải lỗi sản phẩm.** Trên máy thật (60fps) IO giao ngay sau cuộn, counter sẽ theo hình học. Ghi làm **điểm cần xác nhận trên Find N5 thật** (mục Chưa xác minh #1), không tính là finding — vì cơ chế đã chứng minh đúng, chỉ delivery bị môi trường đo bóp nghẹt.

## C. NB-2 — KHÔNG TÁI HIỆN (8/8 đo sạch + 2 ảnh modal sạch)

[reqc_nb2.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2.json) · [reqc_nb2_reshoot.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2_reshoot.json)

390, tab Squads, bấm từng cầu thủ (row Tabulator), đo chip `.player-shirt` + tên ở ~250ms (lúc mở) và ~1250ms (settled):

| Cầu thủ | Chip lúc mở → settled | Tên |
|---|---|---|
| Lammens | "Lammens" 107,2×52,6 y=104,9 → 114×56 y=67,6; scrollW=clientW=114; không tràn, không cắt, top ≥ 0 | "Senne Lammens" đầy đủ, không tràn |
| Calafiori | "Calafiori" 100,2 → 101×56 y=67,6; scrollW=clientW=101; không tràn/cắt | "Riccardo Calafiori" đầy đủ |
| Šeško | "Šeško" 70,5×52,6 y=104,9 → giữ nguyên; scrollW=clientW=75; không tràn/cắt | "Benjamin Šeško" đầy đủ |
| de Ligt | "Ligt" 52,6×52,6 y=104,9 → giữ nguyên; scrollW=clientW=56; không tràn/cắt | "Matthijs de Ligt" đầy đủ |

- Modal `display:flex`, `modalTop 0` ở cả 8 lần đo; đóng được bằng nút × (`afterClose: none`). Chip ôm theo chữ (Lammens 114 > Calafiori 101 > Šeško 75 > Ligt 56) — đúng fix.
- Chip **dịch ~5–37px lúc mở** (Lammens y 104,9→67,6, x 42,7→33) — khớp giả thuyết builder: ảnh QC cũ ("ammens" cắt nửa) chụp giữa animation mở modal. Đo ở cả 2 thời điểm đều sạch nên không còn lỗi thật.
- **Mắt thấy:** [reqc_nb2_390_modal_Lammens.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2_390_modal_Lammens.png) — chip "Lammens" đủ viền, tên "Senne Lammens" đầy đủ, nút × đủ; [reqc_nb2_390_modal_sesko2.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2_390_modal_sesko2.png) (chụp lại) — chip "Šeško" đủ viền, tên đầy đủ, nút × đủ.
- Dị thường 1 ảnh (ghi thật, không giấu): ảnh Šeško đầu tiên ([reqc_nb2_390_modal_eko.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2_390_modal_eko.png)) hiện **danh sách Squads thay vì modal**, dù đo hình học ngay trước đó ghi modal `display:flex`. Chụp lại riêng (trước và sau chụp đều `display:flex`, text "× Šeško MU / STC / PLAYER REPORTBenjamin Šeško") thì ảnh đúng modal. Không tái hiện được lần 2, không có bằng chứng nào khác cho thấy modal tự đóng — ghi là **artifact chụp ảnh đơn lẻ**, không tính finding. Số đo hình học 8/8 + 2 ảnh sạch là bằng chứng chính.

## D. Hồi quy đầy đủ — PASS cả 3 viewport + reduced 1440

[reqc_regr.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_regr.json) · [reqc_reduced.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_reduced.json) · [reqc_stripe.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe.json) · [reqc_stripe_clips.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe_clips.json)

| Kiểm tra | 390 | 900 | 1440 | 1440 reduced |
|---|---|---|---|---|
| pageerror / console-error | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Tràn ngang (docW = innerW) | 390 = 390 | 900 = 900 | 1440 = 1440 | 1440 = 1440 |
| Topbar full-bleed | ✓ (x=0, w=390) | ✓ (x=0, w=900) | ✓ (x=0, w=1440) | ✓ |
| MAIN / FULL / về MAIN | 3 / 50 / 3 | 3 / 50 / 3 | 3 / 50 / 3 | 3 / 50 / 3 |
| Squad | 22 hàng | 22 hàng | 22 hàng | 22 hàng |
| Seek 30 → hero + clock | 1 – 0 + 21:41 | 1 – 0 + 21:41 | 1 – 0 + 21:41 | 1 – 0 + 21:41 |
| FT lúc tải (`#ft-score`) | MU 1 – 0 ARS | MU 1 – 0 ARS | MU 1 – 0 ARS | MU 1 – 0 ARS |
| GOL contrast (trắng trên #dc2626, đo trên `.event-marker` thật) | 4,83:1 | 4,83:1 | 4,83:1 | 4,83:1 |
| Nhãn 3D trong sân / cắt / truncated / dưới topSafe 64px | 12 / 0 / 0 / 0 | 15 / 0 / 0 / 0 | 12 / 0 / 0 / 0 | — |
| Motion C7 (seek 5→30) | fire đủ | fire đủ | fire đủ | **KHÔNG fire** |
| Motion toggle mặc định | Bật | Bật | Bật | **Tắt, pressed=false, body `v83-no-motion`** |
| Stripe sân (ảnh thật, § D.1) | 2,36–8,99 | 2,53–3,45 | 1,57–3,39 | — |

Chi tiết:

- **Hero lúc tải là "0 – 0", clock 21:12** ở cả 3 viewport — đó là tỉ số trực tiếp tại t≈0 (trước bàn 21:41), không phải sai dữ liệu; tỉ số chung cuộc nằm ở `#ft-score` = **"MU 1 – 0 ARS"** + scorer "Bàn thắng duy nhất: Benjamin Šeško · 21:41 · đánh đầu từ phạt góc" (đo lúc tải ở cả 3 viewport + reduced). Clock 21:12 (khác 21:11 trong NOTE) là làm tròn phút + playback tự chạy, như QC85 đã ghi nhận.
- **GOL contrast:** đo trên `.event-marker` GOL thật: `color rgb(255,255,255)` trên `background rgb(220,38,38)` → **4,83:1** (tính WCAG từ RGB thật), ≥4,5:1 ở cả 3 viewport.
- **Motion C7 chế độ thường** (seek 5→30): glow class `v83-goal-glow-on` = true, hero animation `v83CountUp`, phase fade `v83PhaseFade`, hero 1 – 0, clock 21:41. **Reduced-motion:** matchMedia reduce = true, toggle mặc định "Motion: Tắt" + `aria-pressed=false` + body `v83-no-motion` + map `scroll-behavior: auto`; seek 5→30: glow **không xuất hiện**, hero animation **none**, phase fade **none**, skeleton shimmer **none** — nhưng số vẫn đổi đúng (hero 1 – 0, 21:41, FT giữ "MU 1 – 0 ARS").
- **Nhãn 3D:** 22 `div.plabel3d` tồn tại ở mọi viewport; nhãn trong rect sân: 12 (1440), 15 (900), 12 (390); 0 cắt, 0 truncated (`scrollWidth` không vượt `clientWidth`), 0 dưới topSafe 64px. (rAF lúc tải chỉ 2–3 tick/2s — frame đóng băng headless, xem § Ghi chú về môi trường.)

### D.1. Stripe sân (ảnh clip thật của `#stage`, tự chụp + tự tính)

Phương pháp riêng: cắt vùng `#stage` theo rect đo thật từ ảnh viewport (element screenshot `#stage` treo dưới SwiftShader nên không dùng được), mỗi ảnh 6 hàng (15/25/40/50/75/85% cao) × 17 cửa sổ 8×8 lấy median RGB, tỉ lệ = mean luminance nhóm sáng / nhóm tối.

| Hàng | 390 (358×342) | 900 (868×382) | 1440 cuộn (771×807) |
|---|---|---|---|
| 0,15 | 8,99 | 2,53 | 2,99 |
| 0,25 | 4,16 | 3,45 | 2,49 |
| 0,40 | 2,36 | 2,77 | 2,51 |
| 0,50 | 2,72 | 2,68 | 3,39 |
| 0,75 | 8,18 | 3,20 | 3,22 |
| 0,85 | null (dải đáy, không phải mặt sân — G−R 2,0, loại như QC84/QC85) | 3,22 | 1,57 |

- **Mọi hàng sân sạch ≥1,5 ở cả 3 viewport.** Hàng 0,15/0,75 ở 390 cao (8,99/8,18) do vạch trắng/cầu thủ trong cửa sổ — vẫn là sân thật, không loại.
- Clip 1440 không cuộn: hàng 0,75/0,85 rơi ngoài viewport chụp (stage cao 807, đáy 1177 > 900) nên PIL cắt ra đệm đen (G−R đúng 0,0) — **không phải sân tối**, đã đo lại bằng clip cuộn `scrollY=300` (đáy sân 877 ≤ 900, đủ 6 hàng, min 1,57).

## E. Đối chiếu 9 vi phạm audit gốc — 8 hết, 1 không áp

| # | Rule | Bằng chứng re-QC | Kết luận |
|---|---|---|---|
| E1 | R-51 List & Detail | 1440: pane `#squad-detail` hiện (block), bấm 3 dòng liên tiếp (Lammens → Mazraoui → de Ligt) pane đổi tại chỗ đúng từng người, modal `display:none`; 390/900: pane `display:none`, bấm dòng → modal `display:flex`, đóng được | **HẾT** |
| E2 | R-52 Container Queries | Grep file: `@container` = 10, `container-type` = 5 (`.kpi-card`, `.metric`, `.player-stat`, `.ft-summary`); nhãn metric đang hiện ở 1440 là short label "Tốc độ tối đa · TB 1.34" 68=68px, không cắt; ở 900 full label "Tốc độ tối đa cửa sổ · TB 1.34 m/s · độ lệch 1.45" 399=399px, không cắt | **HẾT** |
| E3 | R-56 Scroll Snap indicator | Counter "1 / 7" lúc tải; bấm 1→7 đổi đúng ở cả 3 viewport (§ B); cuộn về đầu ở 900 về "1 / 7" trong 2s; ở 390/1440 guard logic đúng khi sync chạy (§ B.1); `scroll-snap-type:x mandatory` + IO (grep `IntersectionObserver` = 4) còn nguyên | **HẾT** |
| E4 | R-54 Expanding Bento | § A — mở rộng full-width, thu về đúng, 360/375/390 | **HẾT** |
| E5 | R-62 + R-58 Scroll Patterns | Bảng pattern trong comment đầu CSS (dòng 605–610): S1 tabbar `x free scroll`, S2 events `y free list`, S3 matrix `x free scroll`, S4 map-scroll `x mandatory, align start` — SNAP duy nhất, S5 modal `y free scroll`; ghi rõ snap vs free. Fade tabbar 390: lúc tải class `on` + opacity 1, tabbar `scrollWidth 484 > clientWidth 390`; cuộn tới cuối (left 94 = max) → class `on` gỡ; opacity về **0 sau 5s** (lần đọc 1 ngay sau cuộn còn 1 do transition `opacity` bị frame đóng băng — CSS gốc `.v85-tabfade{opacity:0;transition:opacity …}`, `.on{opacity:1}`) | **HẾT** |
| E6 | R-50 + R-55 Grid + breakpoint | Grep: `grid-template-areas` = 5; đo thật: 1440 areas desktop 3 cột `771px 205px 240px`, stage là vùng lớn nhất; 900/390 areas mobile 1 cột (`868px` / `358px`), đúng thứ tự hero → phase → stage → insight → transport → rail → veo. Breakpoint: 9× `@media(max-width:1100px)` (1 điểm gãy chính) + 1× `1099px` (cặp squad min-width:1100px) + 480px (2×) / 560px (1×) giữ lại có lý do nội dung như QC85 đã xác nhận | **HẾT** |
| E7 | R-53 Bento Skyline | Đo thật 1440: workspace 1280px, **lề mỗi bên đúng 80px** (workspaceX 80); `@media(min-width…)` duy nhất là `1100px` cho `.squad-layout` — không có breakpoint Ultra; màn lớn nhất thật là laptop 1440 + Find N5 390 | **KHÔNG ÁP, lý do đúng** |

## F. Mắt tôi thấy gì (tự mở ảnh desktop + mobile)

- **1440 goal** ([reqc_regr_1440_viewport.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_regr_1440_viewport.png), seek 30): hero "MU 1 – 0 ARS", scorer "VÀO! Benjamin Šeško — đánh đầu từ phạt góc · 21:41"; sân sọc xanh đọc rõ, nhãn Rashford/Tzolis/Eze/Fernandes/Mainoo/Šeško/Havertz/Rice/Baleba/Amad/Saka đọc được, không cắt mép trên; viền glow xanh quanh sân (goal glow); event log "3 EVENTS · MAIN" + nút "Xem đủ timeline (50)"; layout 3 cột sạch, không vỡ, không tràn. (Clock trong ảnh là 21:43 vì playback vẫn chạy trong lúc screenshot chậm — số đo seek 30 ghi 21:41 lúc 1,5s sau seek.)
- **390 goal** ([reqc_regr_390_viewport.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_regr_390_viewport.png)): hero "MU 1 – 0 ARS", scorer đủ 2 dòng; sân sọc rõ, nhãn đọc được, không cắt mép trên; transport bar "❚❚ 21:43 ———●——— Next goal →" nằm gọn trong màn hình; tabbar cuộn được (tab Match nằm ngoài khung trái — đúng hành vi cuộn, có fade). Quan sát thêm (không phải finding): nhãn "Saka" chồng lên chip "Havertz" ở khu giữa sân đông người — va chạm nhãn khi cầu thủ đứng sát nhau, có từ trước, ngoài phạm vi vòng này.
- **390 KPI mở rộng** (§ A): card xG mở full-width, 2 cú sút + tổng 0,21, các card khác nguyên vẹn.
- **Modal 390** (§ C): chip + tên đủ, nút × đủ, không cắt.
- **Analysis 1440/390** (§ B): counter "7 / 7" + card 07 selected, toast đúng tên map.

## Ghi chú (không phải finding)

1. **"100NĂNG LƯỢNG V3 · FULL" thiếu khoảng trắng** — có từ v8.4, thấy trong cả 2 ảnh modal (Lammens 100, Šeško 83). Nit thẩm mỹ có sẵn, không sửa vòng này.
2. **Hero clock 21:12 lúc tải tươi vs 21:11 trong NOTE** — chênh do làm tròn phút (window bắt đầu 21:11:52) + playback tự chạy; seek 30 → 21:41 đúng mọi run. Không phải sai dữ liệu.
3. **Tab "Analysis" ở 390 không tự cuộn vào khung khi active** — có từ v8.4, ghi nhận, không tính vi phạm vòng này (tabbar cuộn được + fade báo đúng).
4. **B1 "giữ vị trí cuộn" không kiểm chứng được bằng cuộn thật** — holder squad không cuộn được (danh sách vừa khít khung); pane đổi tại chỗ không làm nhảy trang đã kiểm bằng mắt.
5. **Số đo nhãn là snapshot theo camera đang chạy** (vị trí cầu thủ thay đổi theo frame); số nhãn trong sân 12–15 tùy viewport/thời điểm là bình thường.

## Chưa xác minh

1. **Nhả khóa counter khi cuộn tay trên Find N5 thật** — logic guard đã chứng minh đúng (§ B.1), nhưng delivery qua IO dưới headless bị frame đóng băng; cần ba vuốt tay trên máy thật (bấm card 7 rồi vuốt về đầu, counter phải về "1 / 7" ngay) để chốt hoàn toàn.
2. **Safe-area / notch / khoảng đen trên Find N5 thật** — headless không chứng minh được.
3. **Cảm giác vuốt tay thật** (lực vuốt, snap có kẹt không) — QC chỉ bấm bằng JS `.click()` + `scrollTo`; snap + counter đã đúng, độ mượt tay thật chưa thử.
4. **Ảnh modal Šeško lần đầu hiện danh sách thay vì modal** (§ C) — không tái hiện, chỉ còn là artifact chụp ảnh đơn lẻ; nếu ba mở modal Šeško trên máy thật mà thấy list thì báo lại.
5. **Skill draft là DRAFT** — R-50→68 chưa qua LAP-10X/QC độc lập; nếu draft sửa rule sau này, phần tương ứng cần chạy lại.

## Sự cố probe của chính re-QC (ghi thật, không giấu)

1. **Lệnh exec timeout 900s giết run hồi quy giữa chừng:** run `reqc_regr.mjs` (4 viewport) chạy 900,8s thì bị `timeout 900` của chính lệnh exec kill — chết ở bước GOL contrast của run reduced 1440, không pageerror, không phải lỗi file. Dữ liệu 3 viewport main đã lưu đầy đủ (JSON lưu incremental); run reduced chạy lại riêng bằng [reqc_reduced.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_reduced.mjs) thì xong trong 53s, đủ mọi mục.
2. **Screenshot treo dưới SwiftShader:** element screenshot `#stage` timeout ở cả 3 viewport (6,6–11,1s, "waiting for fonts to load"); 5/6 screenshot viewport ở run F-B1 đầu cũng timeout — chuyển sang chụp viewport + cắt theo rect đo thật (stripe) và chụp lại thì được (F-B1 xg, NB-2 reshoot, Analysis shots đều ok). Đã SAVE JSON trước khi chụp ở mọi script.
3. **Bấm theo substring bấm nhầm card** (reqc_fb1 bấm 'xG' trúng card "Sút") — đã chạy lại follow-up bấm đúng card xG theo label; cả hai đều không vỡ.
4. **rAF đóng băng sau `scrollTo`** (1 tick/10s) làm IO không giao — đã phân biệt bằng đếm rAF + gọi trực tiếp hàm sync (§ B.1), không kết luận vội là lỗi sản phẩm.
5. **Không dùng `pkill -f`** (luật nhà) — mọi process dừng bằng đóng browser trong script / hết timeout tự nhiên; không process Chromium nào còn chạy sau QC.

## Đối chiếu với claim bên sửa (sau khi đo xong)

Khớp: F-B1 hết ở 360/375/390 (mọi card giữ full-width, thu về đúng); NB-1 hết cả 3 viewport sau fix vòng 4 (counter 1/7→7/7, selected 0→6, left đúng max từng viewport; sau 2,5s vẫn "7 / 7"); NB-2 không tái hiện (8/8 đo sạch + ảnh sạch); stripe ≥1,5 cả 3 viewport; reduced-motion PASS; không tràn ngang 360/375/390; seek 30 → 1 – 0 / 21:41.
Khác/bổ sung: (1) Nhả khóa khi cuộn tay về đầu: ở 900 tự về "1 / 7" trong 2s, nhưng ở 390/1440 counter giữ "7 / 7" tới 10s **dưới headless** — đã chứng minh là do frame đóng băng (rAF 1/10s) chứ không phải guard sai (gọi trực tiếp sync → "1 / 7" ngay); claim "nhả đúng sau 300ms" của builder đúng về logic, nhưng delivery phụ thuộc frame — cần xác nhận trên máy thật (mục Chưa xác minh #1). (2) Hero lúc tải là "0 – 0" (tỉ số trực tiếp tại t≈0); tỉ số chung cuộc "MU 1 – 0 ARS" nằm ở `#ft-score`, đo được ở cả 3 viewport. (3) Stripe: tôi đo min 2,36 (390) / 2,53 (900) / 1,57 (1440 cuộn) — cùng kết luận ≥1,5, khác số builder do khác clip/phương pháp, không phải mâu thuẫn về sản phẩm.

## Giới hạn headless (ghi rõ)

- Headless Chromium + SwiftShader (không phải GPU/máy thật): hiệu ứng glow/shimmer chỉ chứng minh bằng class + computed style + ảnh tĩnh, không chứng minh được độ mượt chuyển động trên máy thật.
- Safe-area / notch / màn hình máy thật (Oppo Find N5) **không chứng minh được** bằng headless.
- Seek/click là JS-dispatched qua slider/button thật của app; cuộn là `scrollTo behavior:'instant'`; không có chạm vật lý.
- File 12MB + SwiftShader làm mỗi run dài (F-B1 ~3,5 phút, NB-1 ~5 phút, hồi quy ~15 phút); screenshot đôi khi treo (xem § Sự cố probe).

## Bằng chứng (script + JSON + ảnh của re-QC)

Thư mục `~/workspace/your_files/v8-5-audit-fix-shots/qc-reqc/`:

- Báo cáo này: [QC-REQC-INDEPENDENT.md](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/QC-REQC-INDEPENDENT.md)
- JSON đo: [reqc_fb1.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1.json) · [reqc_fb1_xg.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1_xg.json) · [reqc_nb1.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1.json) · [reqc_nb1_release.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_release.json) · [reqc_nb2.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2.json) · [reqc_nb2_reshoot.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2_reshoot.json) · [reqc_regr.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_regr.json) · [reqc_reduced.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_reduced.json) · [reqc_stripe.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe.json) · [reqc_stripe_clips.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe_clips.json) · [reqc_stripe_1440_scrolled.json](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe_1440_scrolled.json)
- Script: [reqc_fb1.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1.mjs) · [reqc_fb1_xg.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1_xg.mjs) · [reqc_nb1.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1.mjs) · [reqc_nb1_release.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_release.mjs) · [reqc_nb1_shots.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_shots.mjs) · [reqc_nb2.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2.mjs) · [reqc_nb2_reshoot.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2_reshoot.mjs) · [reqc_regr.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_regr.mjs) · [reqc_reduced.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_reduced.mjs) · [reqc_stripe_clips.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe_clips.mjs) · [reqc_stripe.py](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe.py) · [reqc_stripe_1440.mjs](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe_1440.mjs)
- Ảnh tự chụp + tự xem: [reqc_fb1_390_kpi_xg_expanded.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1_390_kpi_xg_expanded.png) · [reqc_fb1_360_kpi_xg_expanded.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_fb1_360_kpi_xg_expanded.png) · [reqc_nb1_1440_analysis_card7.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_1440_analysis_card7.png) · [reqc_nb1_390_analysis_card7.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb1_390_analysis_card7.png) · [reqc_nb2_390_modal_Lammens.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2_390_modal_Lammens.png) · [reqc_nb2_390_modal_sesko2.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_nb2_390_modal_sesko2.png) · [reqc_regr_1440_viewport.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_regr_1440_viewport.png) · [reqc_regr_390_viewport.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_regr_390_viewport.png) · [reqc_regr_900_viewport.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_regr_900_viewport.png) · [reqc_reduced_1440_viewport.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_reduced_1440_viewport.png) · [reqc_stripe_390_stage.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe_390_stage.png) · [reqc_stripe_900_stage.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe_900_stage.png) · [reqc_stripe_1440_stage.png](sandbox://workspace/your_files/v8-5-audit-fix-shots/qc-reqc/reqc_stripe_1440_stage.png)
