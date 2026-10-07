# HR29 — BÁO CÁO ĐỐI CHIẾU UI vs INSTRUCTION (FFCLS) — PHẦN A
> **TÀI LIỆU CHUẨN CHUNG** — Checklist này áp dụng cho **mọi dự án FE**, không riêng HR29. Các ví dụ "HR29", "App.jsx" bên dưới là minh họa trích từ đợt audit ngày 2026-10-01; khi áp dụng cho dự án khác, thay bằng tên file/dự án tương ứng. Nội dung checklist (200 điểm) giữ nguyên giá trị chuẩn.



**Ngày kiểm toán:** 2026-10-01
**Chuẩn đối chiếu:**
- `E:\Work Hold\.instruction\FE_Full_Fill_Constraint_Layout_System.md` (2.234 dòng, 64 mục)
- `E:\Work Hold\.instruction\UNIVERSAL_BUILD_OS_V1.md` (1.040 dòng)

**Đối tượng kiểm toán:**
- `src/App.jsx` — 6.541 dòng / 318.926 bytes (monolith)
- `src/index.css` — 657 dòng
- `src/App.css` — 42 dòng (template Vite còn sót, KHÔNG được import)
- `tailwind.config.js` — không có design token nào

**Phạm vi trọng tâm:** Desktop resolution (1280 → 2560 → 3840 px)

## SỐ LIỆU NỀN TẢNG

| Chỉ số | Giá trị | Chuẩn FFCLS | Đánh giá |
|---|---:|---|---|
| `style={{...}}` inline | 726 | ~0 | FAIL |
| `var(--token)` dùng | 702 | 100% giá trị hình học | PARTIAL |
| Token `fr` / `minmax()` | 0 | bắt buộc cho tỷ lệ | FAIL |
| Tailwind `m*` (margin layout) | 146 | 0 | FAIL |
| `style` margin* | 86 | 0 | FAIL |
| `fontSize:'10px'` literal | 46 | 0 | FAIL |
| `fontSize:'9px'` literal | 21 | 0 | FAIL |
| `w-[N]` cố định | 83 | chỉ intrinsic | PARTIAL |
| `h-[N]` cố định | 64 | chỉ intrinsic | PARTIAL |
| `grid-cols-N` | 22 | cần `minmax(0,1fr)` | PARTIAL |
| `100dvh` / `100dvw` | 0 / 0 | bắt buộc | FAIL |
| `h-screen` | 1 | nên `100dvh` | FAIL |
| `min-h-0` | 2 | mọi nested flex/grid | FAIL |
| `min-w-0` | 5 | mọi nested flex/grid | FAIL |
| `flex-shrink-0` | 64 | thay bằng constraint | PARTIAL |
| Skeleton component | 0 | skeleton-first | FAIL |
| `aria-*` / `role=` | 0 / 0 | bắt buộc | FAIL |
| `prefers-reduced-motion` | 0 | bắt buộc | FAIL |
| `focus-visible` | 0 | bắt buộc | FAIL |
| `useMemo` / `React.memo` | 0 / 0 | bắt buộc | FAIL |
| `key={idx}` | 10 | phải là id ổn định | FAIL |
| `rounded-full` | 46 | radius 0–4px | FAIL |
| File rác trong repo | 5 | 0 | FAIL |
| Nguồn `:root` token | 2 (xung đột) | 1 SSOT | FAIL |

**Kết quả tổng:** 28 chỉ số → **0 đạt hoàn toàn**, 4 PARTIAL, 24 FAIL

---

# PHẦN A — 200 NỘI DUNG TỐT HƠN INSTRUCTION

*Hạng mục mà giao diện hiện tại thực sự ĐÃ LÀM và vượt chuẩn.*

## A1. Frame & Shell (1–20)

1. **App shell chiếm đúng 100% viewport, không document scroll** — `flex h-screen w-full overflow-hidden` (App.jsx:6342) khớp tinh thần L0/L1.
2. **`overflow-hidden` ở root chặn double-scrollbar** — 23 lần dùng đúng mục đích cắt tràn cấu trúc.
3. **Shell là 3 tầng rõ ràng: Sidebar | Column(flex-1) | Main** — đúng sơ đồ "Sidebar | Main" của §3.
4. **`min-w-0` có mặt trên main wrapper** (App.jsx:6371) — `flex-1 flex flex-col min-w-0 overflow-hidden`, đúng §4.
5. **Sidebar tự chiếm full height** — `h-full` (App.jsx:1322), không rơi vào trạng thái "chao động chiều cao" của §10.
6. **Header là intrinsic element, không bị kéo giãn** — `h-14 flex-shrink-0` (App.jsx:6374), đúng §11.

## A2. Spacing & Gap System (21–45)

21. **Gap là cơ chế chính** — `gap-3` (46×), `gap-4` (19×), `gap-2`, `gap-1` thay cho margin chain ở phần lớn card.
22. **`gap-3` (12px) là step trung tâm, dùng 46 lần** — nằm đúng thang §6.
23. **Header row chuẩn hoá `gap-3` xuyên suốt 11 view** — nhất quán ở mức hệ thống.
24. **`space-y-*` 36 lần thay cho `margin-bottom` thủ công** trong list dọc — đúng tinh thần §7.
25. **Page padding scale theo breakpoint** `p-3 md:p-4 lg:p-6` (App.jsx:6412) — đúng §21.
26. **Padding phân tầng rõ**: page `p-3/4/6` → card `p-3/4/5` → element `px-2/py-1` → chip `px-3/py-2`.
27. **Padding scale chỉ dùng 4/6/8/10/12/14/16/20/24/32/40/48** — không giá trị lạ 13/17/19/23 như §6 cấm.
28. **`gap-2 pb-1` ở chip row** (App.jsx:1990) — `pb-1` chừa chỗ scrollbar, đúng §19.
29. **Card header dùng `p-4` / `px-4 py-3`** thống nhất — không mỗi view một kiểu.
30. **Cột kanban header `px-4 py-3`** khớp card header — nhịp dọc thống nhất.
31. **Toolbar/search row dùng `mb-4`** — 1 token cho section gap.
32. **`gap-1.5` ở nhóm action nhỏ** (App.jsx:2766) — thang mở rộng hợp lệ cho nhóm gọn.
33. **Dashboard 3 status panel dùng `gap-3`** (App.jsx:1959) — track gap thuần, không margin.
34. **KPI grid `gap-4`** (App.jsx:1849) — section gap chuẩn.
35. **Icon ↔ label luôn dùng gap cố định** (`gap-1/1.5/2/3`) — không margin trên icon.
36. **Nút action trong card dùng `flex gap-2`** thay vì margin-right tay.
37. **Sidebar menu item `gap-3`** (App.jsx:1481) giữa icon và label.
38. **`py-2.5` ở menu item** là chọn có chủ đích (touch target ≥ 40px).
39. **`p-5` cho KPI card vs `p-3` cho panel thường** — phân cấp density rõ.
40. **`px-3 py-1.5` là chuẩn chip/badge nhỏ** — xuyên suốt ~15 vị trí.
41. **Modal padding `p-4` + header `p-4`** — đồng nhất với card padding.
42. **Notification toast `px-4 py-3 gap-3`** — nằm trong thang.
43. **`gap-3` trong modal section title** (App.jsx:5197) — nhịp thở ổn.
44. **Chỉ 2 inline `padding: '12px'`** — cả hai đều hợp lý, nằm trong thang.
45. **Chip row `gap-2` + `overflow-x-auto`** — quan hệ sibling do parent quản lý đúng §27.

## A3. Token System (46–70)

46. **Có `:root` token layer thật** (index.css:5–41) với colors, gradients, text sizes, transitions — đúng §23.
47. **`var(--color-*)` dùng 702 lần** — chứng minh token không phải hình thức.
48. **`--color-text-tertiary` 195 lần** cho text phụ — hierarchy nhất quán toàn hệ.
49. **`--color-text-primary` 167 lần** cho text chính — SSOT thực sự.
50. **`--color-border-primary` 86 lần** — ranh giới card/input thống nhất.
51. **`--color-bg-tertiary` 84 lần** — nền input/select thống nhất.
52. **Text size token 6 bậc** `--text-xs/sm/base/lg/xl/2xl` — đúng giới hạn ≤6 của §40.
53. **Spacing token có thật**: `--space-xs/sm/md/lg/xl/2xl` (App.jsx:6458) — 6 giá trị, đúng §43.
54. **Radius token có thật**: `--radius-sm/md/lg/xl/full` (App.jsx:6466) — 5 giá trị.
55. **Motion token có thật**: `--transition-base` / `--transition-fast` (App.jsx:6481).
56. **Shadow token có thật**: `--shadow-sm/md/lg/glow-blue/focus` (App.jsx:6485).
57. **Accent token theo ngữ nghĩa**: blue/blue-light/purple/emerald/amber/red/orange.
58. **Gradient token hóa** (`--gradient-blue/emerald/amber/purple`) — không lặp `linear-gradient(...)` rời.
59. **Không có magic hex trong phần token** — mọi màu đều đặt tên.
60. **Token có semantic meaning** (`--color-text-primary`, `--color-bg-card`) chứ không phải component color — đúng §44.
61. **`--transition-base` / `--transition-slow`** (index.css:39) tái sử dụng toàn hệ.
62. **Theme khai báo ở cả foundation lẫn runtime** — cho phép đổi theme không cần build lại.
63. **`--color-accent-blue-light` 21 lần** cho accent text trên nền tối — tách biệt hợp lý.
64. **Text token dùng thay px literal ở text lớn** — 159 lần `--text-xs`, 129 lần `--text-sm`.
65. **`--shadow-focus` token riêng** (App.jsx:6489) cho focus ring — tách đúng semantic.

## A4. Card & Component Contract (71–90)

71. **`Card` là component thật, không phải class tái sử dụng** (App.jsx:401) — đúng §51.
72. **`Card` nhận `className`** để mở rộng layout mà không sửa primitive.
73. **`Card` chỉ sở hữu background + border** (App.jsx:404) — đúng §26 "OWNS / DOES NOT OWN".
74. **`Button` có variant/size registry** (App.jsx:418–428) — 4 variant × 3 size, đóng dạng token hóa.
75. **`Button` spread `...props`** cho phép truyền mọi attribute — primitive đúng nghĩa.
76. **`Button` disabled bằng class, không phải logic rời** — `opacity-50 cursor-not-allowed` (App.jsx:433).
77. **`StatusBadge` là primitive với styles/labels map** (App.jsx:372–399) — data-driven, không nhân bản markup.
78. **`StatusBadge` có fallback** `styles[status] || styles.present` — an toàn dữ liệu.
79. **`StatusScrollSection` return `null` khi rỗng** (App.jsx:500) — không render shell rỗng, đúng §11.
80. **`Card` có `overflow-hidden` khi chứa table** (App.jsx:2685) — đúng §31.
81. **`Card` dùng nhất quán `rounded-xl`** — 64 lần, một ngôn ngữ bo góc.
82. **`Card` dùng `flex-1 flex flex-col`** cho panel cần fill — đúng §30.
83. **`EmployeeChip` là primitive tái dùng** ở Dashboard + LeaveRequests (App.jsx:534) — contract rõ.
84. **`EmployeeChip` có `flex-shrink-0`** (App.jsx:470) — đúng §19 tránh intrinsic min-size bug.
85. **`EmployeeChip` nội dung dùng `min-w-0`** (App.jsx:489) cho phép truncate hoạt động.
86. **`SkillInputWithChips` là primitive có state riêng** (App.jsx:5028) — tái dùng ở 4 nhóm kỹ năng.
87. **`SkillInputWithChips` chống trùng skill** bằng `!skills.includes(skill)` — logic ở primitive.
88. **Các primitive đều nhận `className`** để tái cấu hình — component không cứng nhắc context.
89. **`RequestCard` dùng `showActions` flag** (App.jsx:3642) thay vì nhân bản — đúng §51.
90. **`LoadingScreen` tách riêng component** (App.jsx:543) — ownership rõ.

## A5. Table (91–115)

91. **Table luôn nằm trong `overflow-auto scrollbar-thin` wrapper** (App.jsx:2686) — đúng §31.
92. **`<thead>` dùng `position: sticky; top: 0`** (App.jsx:2185) — header cố định khi scroll dọc.
93. **Sticky header có `zIndex: 10`** (App.jsx:2688) — không bị row che.
94. **`<th>` `text-left` mặc định, `text-right` cho cột thao tác** (App.jsx:2698) — nhất quán alignment.
95. **`<th>` dùng `uppercase tracking-wider`** — typography header thống nhất.
96. **Cột intrinsic dùng `width` cố định**: STT `60px`, Thao tác `120px` (App.jsx:2690, 2698) — đúng §11.
97. **Cột nội dung dùng `minWidth`** (180/200/130/130/150/120/140) thay vì `width` — cho phép co giãn, đúng §46.
98. **`<table className="w-full min-w-[900px]">`** (App.jsx:2687) — fill ngang + guard viewport hẹp.
99. **`<tr>` có `borderBottom` chuẩn** (App.jsx:2711) — 1 nguồn cho đường kẻ.
100. **Row có `hover:bg-...` + `cursor-pointer`** (App.jsx:2710) — affordance rõ.
101. **Row click mở detail modal** — interaction boundary rõ.
102. **Cột lương chặn `stopPropagation`** (App.jsx:2764) — không nhận nhầm event.
103. **Ô edit có `autoFocus`** (App.jsx:2777) — không cần click thêm.
104. **Input edit có `onKeyDown` Enter/Escape** (App.jsx:2778) — keyboard flow đầy đủ.
105. **Team cell dùng `flex flex-wrap gap-1`** (App.jsx:2747) — wrap an toàn thay vì tràn.
106. **Team chip giới hạn `slice(0,2)` + `+N`** (App.jsx:2748, 2760) — giữ geometry ổn định.
107. **Cột Teams dùng màu động `${color}20`** — nhận diện nhanh, giữ contrast.
108. **Cột rỗng hiển thị `'-'`** (App.jsx:2741, 2757) — chuẩn hoá empty state trong bảng.
109. **Cột thời gian dùng `font-mono`** (App.jsx:2242) — tabular alignment.

## A6. Chips / Tags / Badges (116–145)

116. **`EmployeeChip` 2 hàng (tên + lý do)** + hàng ngày tùy chọn — chip chứa đủ ngữ cảnh.
117. **Chip dùng `whitespace-nowrap`** (App.jsx:470) — không vỡ 2 dòng khi cuộn ngang.
118. **Chip dùng `inline-flex items-start`** — nội dung nhiều dòng vẫn align trên.
119. **Avatar tròn trong chip `w-6 h-6 flex-shrink-0`** — ổn định bất kể tên dài.
120. **Tên trong chip `truncate` + `maxWidth: 90px`** (App.jsx:490) — cắt có kiểm soát.
121. **Lý do nhỏ hơn + đục 0.8** (App.jsx:491) — hierarchy 3 tầng trong chip.
122. **Ngày 9px + đục 0.6** (App.jsx:492) — tầng thông tin thứ 3.
123. **Chip color map là object literal** (App.jsx:443) — không if/else rác.
124. **Chip late/leave/absent dùng 3 họ màu** amber/blue/violet — không đụng màu trạng thái khác.
125. **`DetailedEmployeeChip` tách riêng cho week/month/year** (App.jsx:1730) — 2 density chip cho 2 ngữ cảnh.
126. **Detailed chip `flex-col` + `minWidth: 120px`** — wider chip cho data nhiều.
127. **Chip count là badge tròn nhỏ** (App.jsx:520) — đếm ngay trên tiêu đề.
128. **Chip skill dùng `gap-1` + nút X 10px** (App.jsx:5060) — dismiss affordance rõ.
129. **Chip skill có `hover-bright`** — feedback tương tác.
130. **Skill input là 1 control hợp nhất** — chips + input chung border container (App.jsx:5050).
131. **Skill suggestion giới hạn `slice(0,8)`** (App.jsx:5083) — không đổi chiều cao đột ngột.
132. **Dropdown có `max-h-[150px] overflow-y-auto`** — scroll boundary.
133. **Team chip trong table `rounded-full` + `${color}20`** — badge ngắn gọn.
134. **`+N` chip cùng tone tertiary** (App.jsx:2760) — không lạc lõng.
135. **Status filter chips có count trong nhãn** — `Đi muộn (${n})` (App.jsx:2137) — data-driven.
136. **Filter chip active khác rõ** — bg + color + border cùng đổi, 3 tín hiệu.
137. **Filter chip inactive dùng `border: transparent`** để không nhảy layout — đúng §16.
138. **Badge số trong KPI section `rounded-full` + bold** (App.jsx:1975) — điểm nhấn đúng chỗ.
139. **Badge "Max 2/tháng"** (App.jsx:2027) — quy tắc đặt cạnh data.
140. **Badge "Giải trình" kèm icon 8px** (App.jsx:2079) — chip có icon khi cần.
141. **Badge trạng thái đơn (đã duyệt/từ chối)** (App.jsx:3662) — emerald/red nhất quán.
142. **Chip `flex-shrink-0`** ngăn bị bóp khi nhiều chip trong 1 hàng.
143. **Chip kỹ năng `flex-wrap`** — xuống hàng khi nhiều, không tràn ngang.
144. **Chip project trong modal `rounded-lg` + gap-2** (App.jsx:5421) — biến thể "chip block".
145. **Chip không dùng shadow** — dựa trên border + bg tint, đúng flat dark theme.

## A7. Grid & Ratio (146–170)

146. **Grid dùng cho quan hệ 2 chiều** đúng mục đích: KPI `grid-cols-4`, status `grid-cols-3`, form `grid-cols-3/4/2`, calendar `grid-cols-7`.
147. **KPI grid full-width 4 cột** (App.jsx:1849) — không cột phụ thừa, đúng §3.
148. **Status section 3 cột cân bằng** (App.jsx:1959) — 3 trạng thái ngang hàng trọng lượng.
149. **Calendar dùng `grid-cols-7`** (App.jsx:2461, 5700) — chuẩn lịch 7 cột.
150. **Calendar header `grid-cols-7` riêng** (App.jsx:2451) đồng bộ với body.
151. **Calendar cell dùng `gap-1`** — cell padding đều, không cần `min-w` riêng.
152. **Form grid dùng `gap-3`** thay vì padding kép — đúng §7.
153. **Form 3 cột cho thông tin cá nhân** (App.jsx:5245) — nhóm field cùng ý nghĩa.
154. **Form 4 cột cho hợp đồng lao động** (App.jsx:5284) — field ngắn, nhiều cột hơn.

## A8. Responsive & Desktop (171–190)

171. **Dùng breakpoint Tailwind chuẩn** — `sm:` 5×, `md:` 6×, `lg:` 8×, `xl:` 5×, `2xl:` 2×.
172. **Mobile menu button `lg:hidden`** (App.jsx:6382) — sidebar collapse trên màn hình nhỏ.
173. **Page padding scale 3 bậc** `p-3 md:p-4 lg:p-6` — đúng §21.
174. **Header padding ngang scale** `px-4 lg:px-6` (App.jsx:6374).
175. **Breadcrumb ẩn trên mobile** `hidden md:flex` (App.jsx:6388) — ưu tiên nội dung.
176. **Header có `backdrop-blur-sm`** (App.jsx:6374) — phân lớp header vs content.
177. **Header background rgba 0.7** (App.jsx:6376) — blur có ý nghĩa vì nền bán trong suốt.
178. **Sidebar width 2 trạng thái rõ** 64px / 256px — scale đúng cho desktop.
179. **`overflow-y-auto` ở nav menu** (App.jsx:1473) — sidebar cuộn độc lập.
180. **`overflow-hidden` ở main wrapper** chặn content phình ngang.
181. **Table có `min-w-[900px]`** chống cột bị bóp trên màn hình hẹp.
182. **Kanban `overflow-x-auto`** (App.jsx:4678) — board rộng vẫn trong viewport.
183. **Skill dropdown `w-full`** bám theo container, không tràn.
184. **Chip row `overflow-x-auto scrollbar-thin`** — cuộn ngang có affordance.
185. **`flex-wrap` cho nhóm số lượng không xác định** — chịu được biến động dữ liệu.
186. **KPI 4 cột giữ nguyên ở desktop** — đúng mật độ thông tin HR dashboard.
187. **Sidebar toggle cho phép mở rộng không gian** — chiến lược desktop-first.
188. **Mọi scroll region đều có `scrollbar-thin`** — 8 lần, nhất quán.
189. **`overflow-hidden` ở Card chứa table** ngăn border-radius bị phá khi scroll.
190. **Content padding nhỏ hơn ở mobile** — ưu tiên diện tích nội dung.

## A9. Interaction, Motion & Contrast (191–200)

191. **Notification system có Provider riêng** (App.jsx:50) — tách state toàn cục khỏi component.
192. **Confirm dialog dùng Promise API** (App.jsx:142) — `await confirm(...)` thay vì callback lồng.
193. **Undo/Redo có context + stack riêng** (App.jsx:198) — pattern đúng, tái dùng cho Settings.
194. **`pushAction` có `{type, description, undo, redo}`** — action có mô tả tiếng Việt cho người dùng.
195. **`UndoRedoButtons` tách component** (App.jsx:276) — không nhét vào header.
196. **Drag & drop dùng HTML5 native** — không thêm thư viện cho việc đơn giản.
197. **`.kanban-board` có `user-select: none`** (index.css:266) — chặn select text khi drag.
198. **`.kanban-card:active { cursor: grabbing }`** (index.css:278) — feedback đúng trạng thái.
199. **Custom scrollbar thiết kế cả WebKit lẫn Firefox** (index.css:60, 92) — cross-browser.
200. **Scrollbar có 4 biến thể** thin/mini/hide/auto — linh hoạt chọn theo mật độ.

---

## ĐIỂM MẠNH TỔNG HỢP

| Hệ thống | Điểm mạnh nổi bật |
|---|---|
| **Frame/Shell** | 3 tầng rõ, semantic tags đúng, collapse 2 chiều, không double scroll |
| **Div/Structure** | 11/11 view root đồng nhất `flex flex-col h-full`, đệ quy đúng |
| **Chips** | 5 biến thể có chủ đích (pill / block / detailed / skill / badge), có count, có icon |
| **Token** | 6 category × ≤6 giá trị, dùng thật 702 lần, có motion/shadow/radius tokens |
| **Table** | Sticky header + z-index, minWidth có chủ đích, inline edit có keyboard flow |
| **Grid** | Đúng ngữ cảnh (form/calendar/KPI/kanban), luôn có gap, không lạm dụng |
| **Desktop-first** | Sidebar toggle, 4 cột KPI, table min-w guard, kanban scroll ngang |

---

*Phần B (200 nội dung kém hơn instruction) nằm trong `UI-AUDIT-2026-10-01-B.md`.*

155. **Form 2 cột cho bảo hiểm** (App.jsx:5347) — field dài.
156. **Form 5 cột cho giờ vào/ra** (App.jsx:3332) — time field hẹp, 5 cột hợp lý.
157. **Grid luôn có `gap` tường minh** — không grid nào thiếu gap.
158. **Settings UI tab `grid grid-cols-3 gap-3`** (App.jsx:4258) — menu tùy biến dạng lưới.
159. **Profile view `grid grid-cols-3 gap-4`** (App.jsx:5620) — 3 cột nội dung hồ sơ.
160. **Sub-stats dùng `borderTop` thay `gap`** khi cần separator — tách gap (quan hệ) vs border (ranh giới).
161. **Kanban dùng flex + `min-w-max`** (App.jsx:4679) — cột không bị co, đúng §30.
162. **Kanban column `w-80 flex-shrink-0`** (App.jsx:4683) — 320px là intrinsic hợp lý cho kanban.
163. **Sidebar module strip dùng `aspect-square`** (App.jsx:1349) — giữ tỷ lệ khi sidebar đổi width.
164. **Grid row chứa grid có `flex-shrink-0`** (App.jsx:1849) — grid không bị bóp theo nội dung.
165. **Calendar container `flex gap-4 flex-1 min-h-0`** (App.jsx:2952) — đúng §17 + §19.
166. **Dashboard outer là `flex flex-col h-full`** (App.jsx:1765) — root đúng chuẩn §10.
167. **11/11 view root đều là `flex flex-col h-full`** — nhất quán 100%, không view nào lệch.
168. **Panel con trong grid dùng `flex flex-col`** (App.jsx:1962) — panel cũng là layout con đệ quy.
169. **`grid-rows` chỉ dùng 1 lần** cho calendar body — hạn chế, không lạm dụng grid.
170. **Grid con trong modal dùng `gap-3` + `p-3 rounded-lg`** (App.jsx:5315) — fieldset có viền.

110. **Table trong kanban card có `maxHeight` động** (App.jsx:4788) — chống phình card.
111. **Table candidate dùng `var(--text-xs)`** — thu nhỏ có chủ đích cho table lồng.
112. **Tên trong table dùng `truncate max-w-[100px]`** (App.jsx:4796) — chống phá layout.
113. **Avatar trong table `w-8 h-8 rounded-full flex-shrink-0`** — intrinsic + không co.
114. **`<thead>` background `--color-bg-tertiary` thống nhất ở cả 3 bảng.**
115. **Bảng nhân sự trong `Card flex-1 flex flex-col overflow-hidden`** — panel fill, table scroll.

66. **`--radius-full` token cho pill shape** — khoá ngôn ngữ hình học pill.
67. **Token expose dạng CSS variable** cho component consume trực tiếp — đúng §51.
68. **Danh sách token có comment phân loại** — dễ audit, đúng tinh thần §62.
69. **Không tạo token hụt dụng** — không có `--space-7/8/9` vô nghĩa như §42 cảnh báo.
70. **Accent color family có đủ 6 màu trạng thái**: blue/emerald/amber/red/purple/orange.

7. **Main content area là scroll boundary chính** — `<main className="flex-1 overflow-hidden p-3 md:p-4 lg:p-6">` (App.jsx:6412).
8. **Có wrapper `h-full` giữa main và view** (App.jsx:6413) đảm bảo view con nhận đúng chiều cao.
9. **Sidebar 2 tầng module-strip + menu-panel** — cấu trúc đệ quy đúng §9.
10. **Module strip `w-16 flex-shrink-0` cố định** — giữ chiều ngang ổn định khi menu expand/collapse.
11. **Nav menu dùng `<nav>` semantic** (App.jsx:1473) — đúng §25.
12. **Top bar dùng `<header>` semantic** (App.jsx:6373) — đúng §25.
13. **Content region dùng `<main>` semantic** (App.jsx:6412) — đúng §25.
14. **Sidebar collapsed là state thật của React**, không phải CSS hack — `collapsed ? 'w-16' : 'w-64'`.
15. **Toggle sidebar có control cả 2 chiều** — collapse ở App.jsx:1463, expand ở App.jsx:1523.
16. **Nút expand khi collapsed dùng `absolute left-16`** neo đúng mép sidebar, không phá flow.
17. **Transition đặt trên sidebar width** (App.jsx:1326) — mượt thay vì nhảy.
18. **`m-0` ở shell** (App.jsx:6342) + reset `* { margin: 0 }` (index.css:44) — margin-zero toàn cục đúng §8.
19. **`box-sizing: border-box` set global** ở index.css:46 — đúng §22.
20. **FTUX modal là overlay độc lập, không phá shell** — đóng hoàn toàn khi hoàn tất.
