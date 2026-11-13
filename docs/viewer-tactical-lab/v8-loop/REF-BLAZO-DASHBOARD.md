# REF — Blazo dashboard mockup (ba gửi tham khảo 2026-11-07 11:57)

Nguồn: repo `agentblazo/blazo`, file `assets/dashboard-mockup.png` (1,03 MB, 2000×1333, commit b43d8e4, shashankmishrra).
Bản lưu local: `~/workspace/your_files/blazo-dashboard-mockup.png` (md5 `658b155cf4a96501c28e31371580fd277c68af973d086acd8fb284c2137496d4`).
Sản phẩm: Blazo — open-source observability cho AI agents. Chỉ mượn PATTERN + LAYOUT, không copy code/logo/dữ liệu (số runs, token, cost trong mockup là dữ liệu demo của Blazo, không dùng).

## Mắt thấy trong ảnh (2000×1333, tự mở)

- Nền gần đen, thẻ sáng hơn 1 nấc, viền 1px, bo ~12px. Accent duy nhất cam (#f97316-ish) cho brand + trạng thái active. Màu ngữ nghĩa theo LOẠI: xanh lá = thành công/phân tích, xanh dương = công cụ/tìm kiếm, tím = sinh nội dung/token output, đỏ = lỗi, xám = chờ/trung tính.
- Sidebar trái ~240px: logo ngọn lửa + "blazo", nav có icon (Overview, Traces active — chữ cam + vạch cam trái + nền cam đậm, Runs, Agents, Tools, Evaluations, Datasets, Playground, Alerts có chấm đỏ, Settings). Dưới cùng: thẻ giới thiệu sản phẩm + nút GitHub + toggle dark mode.
- Topbar: nút mở command palette (⌘), ô search "Search runs, traces, agents, tools..." + phím tắt ⌘K, dropdown "Last 24 hours", pill "Live" chấm xanh lá, avatar + chevron.
- Hàng KPI 4 thẻ: nhãn nhỏ xám + số anh hùng trắng + delta có mũi tên (xanh ↑ / đỏ ↓) + sparkline nhỏ màu ngữ nghĩa. Total Runs 12.482 ↑18% (cam), Success Rate 96,3% ↑2,1% (xanh lá), Total Tokens 8.4M ↑22% (tím), Error Rate 3,7% ↓1,3% (đỏ).
- Panel chính (trace): breadcrumb "← Traces / run_01H8K3Z9F4Q2", tiêu đề + pill "Success" xanh lá, nút Share + "…". Dòng meta: run id • ngày • giờ • 42.6s • Research Agent • gpt-4o. Tabs: Trace (active, gạch chân cam), Logs, Artifacts, Evaluation, Metrics. Toggle Timeline/List bên phải.
- Timeline dạng Gantt: trục thời gian 0s–40s (mỗi 5s), cây có chevron mở rộng, icon + thời lượng căn phải. Bar màu theo loại: span gốc cam dài toàn bộ, Plan xám, Search competitors xanh dương, web_search/fetch_url xám, Analyze content xanh lá, Generate report tím, llm_call/parse_content/save_document xám. Span cha phủ toàn bộ thời lượng, span con thụt vào, có đường nối dọc cha–con.
- Rail phải 3 thẻ: Run Summary (pill Success góc phải; hàng label xám trái / value trắng phải; Input/Output thụt vào làm sub-row), Token Usage (128.421 total; thanh ngang xếp chồng Input xanh dương 33% / Output tím 67%; legend có chấm màu), Latency Breakdown (tổng 42.6s góc phải; hàng: LLM Calls 15.2s 36% bar cam, Tools 18.4s 43% bar xanh dương, Processing 6.1s 14% bar xanh lá, Other 2.9s 7% bar xám — bar trên track tối).
- Hàng dưới: tabs Input/Output/Metadata (Input active gạch cam) + khối code JSON (số dòng, tô màu cú pháp: key cam/đỏ, string xanh dương, boolean xanh lá); Step Details (web_search, 6.8s, tabs Input/Output/Logs, JSON).
- Thẻ Tags dưới phải: "Tags" + nút "+ Add tag"; chip: research, competitor-analysis, production.

## Map sang viewer Tactical Lab (chỉ pattern, dữ liệu phải tính từ engine-window-v3.json)

| # | Pattern Blazo | Áp cho viewer | Dữ liệu (thật, tính từ DATA) |
|---|---|---|---|
| B1 | KPI + sparkline + delta | Thẻ KPI thêm sparkline nhỏ + delta so với ngữ cảnh | xG tích lũy theo từng giây trong cửa sổ 60s; tốc độ theo frame; KHÔNG bịa ngoài cửa sổ |
| B2 | Timeline Gantt (span cha–con) | Tab Analysis: timeline dạng Gantt — phase là span cha, event là span con, trục 21:11–22:11 | phase_counts (attacking_transition 301 / organised_attack 250 / progression 50 frame) + 50 event có timestamp |
| B3 | Summary label/value + sub-row | Detail pane (R-51) theo kiểu Run Summary: label xám trái, value trắng phải, sub-row thụt vào | Cầu thủ được chọn: tên, vị trí, quãng đường, tốc độ tối đa, năng lượng (đã có trong DATA) |
| B4 | Breakdown bar trên track + % | Stats/Analysis: thanh tỉ trọng phase (kiểu Latency Breakdown) | phase_counts → 50% / 42% / 8% |
| B5 | Stacked bar 2 phần + legend chấm màu | Thanh tỉ trọng 2 phía (vd. event mix MU–ARS) | Đếm event theo đội trong cửa sổ; KHÔNG bịa possession (DATA không có possession theo frame) |
| B6 | 1 accent + màu theo LOẠI | Luật màu: 1 màu cho mỗi loại event/phase, nhất quán khắp viewer | GOL đỏ, SHT…, phase mỗi màu — ghi vào token registry, không màu lẻ |
| B7 | Tabs + toggle Timeline/List | Viewer đã có tabs; toggle Timeline/List áp cho event log | Event log đã có MAIN 3 / FULL 50 |

## KHÔNG áp

- Sidebar trái (viewer mobile-first, đã có top tabs + bottom bar).
- Search / command palette (viewer không có dữ liệu để tìm).
- Số liệu Blazo (runs, token, cost), logo lửa, màu cam brand (viewer giữ accent mint của hệ token riêng).
- Nút Share / Tags / GitHub (không có dữ liệu thật tương ứng).

## Trạng thái

- Ba gửi 2026-11-07 11:57, lệnh "Tham khảo" — đã đọc + map xong, chưa build. v8.6 đang làm nốt (finisher chạy), v8.7 là phiên bản ứng viên tiếp theo nếu ba gật.
- **Ba gật 2026-11-07 12:03: ÁP VÀO v8.7 sau khi v8.6 xong** — khởi build v8.7 chỉ sau khi v8.6 đóng + QC PASS, theo đúng luật 1 vòng 1 lúc.
- Nếu áp: builder v8.7 lấy file này làm ref, từng pattern ghi rõ B1–B7, đo lại bằng Playwright, QC độc lập như mọi vòng.
