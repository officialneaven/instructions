# PHẦN B — 200 NỘI DUNG KÉM HƠN INSTRUCTION
> **TÀI LIỆU CHUẨN CHUNG** — Danh sách anti-patterns áp dụng cho **mọi dự án FE**. Các ví dụ "HR29" bên dưới là minh họa trích từ đợt audit ngày 2026-10-01; khi áp dụng cho dự án khác, thay bằng tên file/dự án tương ứng.



*Nghĩa là: hạng mục UI hiện tại VI PHẠM hoặc THIẾU so với chuẩn FFCLS.*
*Mỗi mục ghi: vị trí lỗi → vi phạm mục nào của instruction → cách sửa.*

---

## B1. Viewport & Frame (1–20) — Mức: CRITICAL

1. **`h-screen` thay vì `h-dvh`** (App.jsx:6342) — vi phạm §L0. Trên Windows Chrome, `100vh` > vùng nhìn thật khi taskbar/zoom → footer bị cắt.
2. **`100dvw` không xuất hiện 0 lần** — §L0 bắt buộc. Nên khai báo `--viewport-width: 100dvw`.
3. **Không có token viewport constraint** (App.jsx:6425) — §45 yêu cầu `--viewport-width/-height/-max-width`. Thiếu hoàn toàn.
4. **Không có maximum application canvas** — §45 nói shell nên `width: min(100dvw, var(--viewport-max-width))`. Ở 4K UI giãn vô hạn.
5. **`main` wrapper `overflow-hidden`** (App.jsx:6412) + view con tự `overflow-y-auto` → 2 lớp scroll. §31 yêu cầu 1 scroll boundary duy nhất.
6. **Không có `min-h-0` trên `<main>`** (App.jsx:6412) — §17 bắt buộc mọi nested flex container. Chỉ 2 occurrence toàn file.
7. **Sidebar không có `flex-shrink-0`** (App.jsx:1322) — khi bảng có `min-w-[900px]`, sidebar bị bóp.
8. **`<header>` dùng `h-14` cố định** (App.jsx:6374) — §30 chỉ cho phép toolbar fixed height. Ở 2560px header 56px trông nhỏ lạc lõng.
9. **Sidebar width `w-64` cố định** (App.jsx:1322) — không token, không scale. Ở 2560px content 2304px → dải đọc quá dài.
10. **Không có `max-width` cho cột đọc nội dung** — §5 ví dụ 7fr/3fr chính là để tránh dòng quá dài.
11. **9 modal không có body scroll lock** — nền vẫn cuộn được khi modal mở.
12. **Không có `overscroll-behavior`** — cuộn chuột lên trên dễ đóng backdrop nhầm.
13. **FTUX modal `max-w-2xl`** (App.jsx:945) — ở 2560px modal 672px, tỷ lệ 1:3.8 trông lạc lõng.
14. **`EmployeeDetailModal` dùng `w-[900px]`** (App.jsx:5194) — §46 cấm component tự phát minh px. Không scale.
15. **Modal dùng `max-h-[90vh]`** (App.jsx:5194) — nên `max-h-[90dvh]` + `min-h-0` để con co đúng.
16. **9 modal đều không có `role="dialog"`** — vi phạm §25 accessibility wrapper.
17. **9 modal không có `aria-modal`/`aria-labelledby`** — cùng lỗi.
18. **Không có focus trap trong modal** — §25 nêu accessibility là lý do hợp lệ để bọc wrapper, nhưng focus management chưa làm.
19. **Không có Escape đóng modal chung** — mỗi modal tự xử lý, không nhất quán.
20. **`fixed inset-0` × 9 không có scroll lock** — 2 lớp scroll chồng nhau.

## B2. Margin Violations (21–45) — Mức: CRITICAL

21. **146 lần Tailwind `m*`** — vi phạm §8 triệt để: `mb-3`, `mb-4`, `mt-3`, `m-0`.
22. **86 lần `margin*` trong inline style** — §8 + §41 cấm tuyệt đối.
23. **`marginBottom: '4px'` 27 lần** (App.jsx:1858…) — phải dùng `gap`.
24. **`marginTop: '4px'` 19 lần** — cùng lỗi.
25. **`marginBottom: '8px'` 17 lần** — cùng lỗi.
26. **`marginBottom: '6px'` 5 lần** — 6px không nằm trong thang 4/8/12 của §6.
27. **`marginBottom:'16px'` 3× + `marginTop:'8px'` 2×** — lẽ ra phải là `gap` trong flex col.
28. **KPI card dùng `marginBottom:4px` + `marginTop:4px`** (App.jsx:1858, 1862) — §28 nói card own `gap`, không margin chain.
29. **Label form dùng `marginBottom`** 27 chỗ (App.jsx:5247…) — nên `flex flex-col gap-1.5`.
30. **`mb-4` trên page header 26 lần** — page header nên do parent `gap` quản lý.
31. **`mb-3` 19 lần** trong section con — cùng lỗi.
32. **`mt-3` 5 lần** — cùng lỗi.
33. **`marginLeft:'4px'` trong tooltip** (App.jsx:1378) — nên dùng `gap` hoặc padding.
34. **`marginRight:'4px'` 3 lần** — cùng lỗi.
35. **`marginTop:'2px'` 2 lần** — 2px không có trong thang token nào.
36. **Sidebar dùng `mb-4` cho logo** (App.jsx:1334) — nên là `gap` trong flex col.
37. **Tooltip dùng `ml-2`** (App.jsx:1369, 1437) — nên dùng `left-full` + padding thay vì margin.
38. **`--space-*` token tồn tại (App.jsx:6458) nhưng 0 component nào dùng** — token chết.
39. **`space-y-*` 36 lần chứng minh dev biết cách đúng nhưng không áp dụng đồng bộ.**
40. **`gap-0.5` trong chip** (App.jsx:489) — 2px nằm ngoài thang.
41. **Section dùng lẫn `mb-4` VÀ `gap-4`** trong cùng 1 view — không nhất quán.
42. **Không có tài liệu giải thích exception nào** — §8 yêu cầu exception phải hiếm và có lý do.
43. **Nested margin collapse không kiểm soát** — 146 margin trong cây đệ quy tạo hành vi không xác định khi đổi display.
44. **Page header `mb-4` cộng dồn với `<main>` padding `lg:p-6`** — khoảng trắng kép không có chủ đích.
45. **Chip dùng `gap-0.5` + `px-3 py-2`** (App.jsx:489) — tỷ lệ padding/gap lệch.

## B3. Token Violations (46–70) — Mức: CRITICAL

46. **Hai nguồn `:root` xung đột** — index.css:5 (`--color-bg-primary: #0a0a0a`) vs App.jsx:6427 (`#0a0c10`). Vi phạm §55 SSOT.
47. **`--text-sm` khác nhau** — index.css:32 = 14px, App.jsx:6474 = 13px. Component nào đọc giá trị nào?
48. **`--transition-base` khác nhau** — index.css:39 = `all 0.2s ease`, App.jsx:6481 = `0.35s all ease-in-out`.
49. **`--transition-slow` chỉ có ở index.css** — theme switch sẽ vỡ.
50. **151 hex literal trong App.jsx** — `#10b981` 23×, `#60a5fa` 19×, `#f59e0b` 19×. Vi phạm §41/§62.
51. **`--color-accent-red` chỉ có ở App.jsx** — coupling ẩn với index.css.
52. **`--radius-*` chỉ tồn tại ở App.jsx:6466** — nửa vời token.
53. **`--space-*` chỉ tồn tại ở App.jsx:6458** — nửa vời token.
54. **`--shadow-*` chỉ tồn tại ở App.jsx:6485** — nửa vời token.
55. **100+ utility class CSS không được dùng** — `.btn-primary`, `.badge-success`, `.gap-md`, `.p-md`, `.shadow-card`… Token layer chết gây hiểu nhầm SSOT.
56. **`tailwind.config.js` `extend: {}`** — mọi giá trị phải viết tay trong class. §23 chưa thực thi ở tầng toolchain.
57. **Không có token `--text-3xs`** nhưng UI dùng 9/10/11px cầm tay — 67 chỗ vi phạm.
58. **Không có token line-height** — §62 yêu cầu. Chỉ `lineHeight: 1` rời 1 chỗ (App.jsx:1859).
59. **Không có token opacity** — hàng chục `rgba(…, 0.1/0.15/0.2/0.25/0.3/0.5/0.6/0.7/0.8/0.9)` viết tay.
60. **Dùng Tailwind `shadow-lg` không token hóa** (App.jsx:433).
61. **`--gradient-blue-orange` chỉ dùng 1 lần** cho focus ring (App.jsx:6507) — token đơn lẻ.
62. **`@import` Google Fonts trong runtime `<style>`** (App.jsx:6423) — chặn render, gây FOIT.
63. **Không có font fallback token** — `font-family: 'Saira', sans-serif` trong `*` selector.
64. **`* { transition: var(--transition-base) }`** (App.jsx:6494) — transition cho MỌI phần tử. Anti-pattern hiệu năng.
65. **`letterSpacing:'1px'` không token** (App.jsx:1837).
66. **Không có audit trail cho token drift** — không script nào verify §60.
67. **`#8b5cf6` hard-code 13 lần** trong khi token là `#7c3aed` — 2 sắc tím cùng tồn tại.
68. **`#f59e0b` 19× khác `--color-accent-amber: #d97706`** — 2 màu amber cùng tồn tại.
69. **`#ef4444` 10× không có token tương ứng** (`--color-accent-red: #dc2626`) — nhất quán danger bị phá.
70. **Không dùng `@theme` trong Tailwind layer** — nên dùng để có token type-safe.

## B4. Typography Violations (71–90) — Mức: HIGH

71. **`fontSize:'10px'` 46 lần** — §41 cấm, dưới ngưỡng đọc. §12 nói Small 12–13px.
72. **`fontSize:'9px'` 21 lần** — dưới WCAG cho text phụ, không đọc được.
73. **`fontSize:'11px'` 6 lần** — không thuộc token nào.
74. **`fontSize:'2rem'` rời** (App.jsx:1859) — không token, không trong thang 6 bậc.
75. **`fontSize:'12px'` rời 2 lần** (App.jsx:5894) — có `--text-xs` nhưng không dùng.
76. **Hệ quả: 67 chỗ text dưới 12px** — ở 2560px gần như vô hình.
77. **Thiếu `--text-3xs:10px`, `--text-4xs:9px`** — dùng nhiều nhưng không token hóa, vi phạm §40.
78. **H1 dùng `--text-xl` = 20px** (App.jsx:1769) — §12 nói Page Title nên 24px. Cả 11 view đều vậy.
79. **Không có cấp Display** — §12 khuyến nghị 32–40px. Không phần tử nào đạt.
80. **Hierarchy yếu**: 20px → 13px → 12px → 10px → 9px. Tỷ lệ H1/H3 = 1.54, quá nhỏ.
81. **`opacity: 0.8/0.6` cho text phụ chip** (App.jsx:491) — giảm contrast thay vì dùng semantic token.
82. **Không có token font-weight** — `fontWeight: 500/600/700` viết tay ~80 lần.
83. **Không có line-height token** — text 9–10px dùng line-height mặc định, dễ cắt descender.
84. **`text-transform:'capitalize'` cho breadcrumb** (App.jsx:6393) — hack vì `activeMenu` là id.
85. **Không `font-variant-numeric: tabular-nums`** cho cột số (lương, tổng) — số không căn dọc.
86. **`letterSpacing:'1px'` chỉ cho clock** — không có tracking token cho chữ khác.
87. **Không `text-wrap: balance` cho heading dài** — ở desktop xuống dòng xấu.
88. **Chỉ 7 `truncate` toàn file** trong khi có hàng chục chỗ text dài không cắt.
89. **Không `line-clamp`** (0 lần) — kanban card reason dài sẽ phình cao.
90. **Font Saira có số "1" giống "l"** — ở size 9–10px cực khó đọc.

## B5. Grid & Ratio Violations (91–115) — Mức: HIGH

91. **0 lần dùng `fr`** toàn bộ file — §3, §29, §18 đều yêu cầu. Vi phạm nền tảng nhất.
92. **0 lần `minmax()`** — §4/§18 bắt buộc.
93. **`grid-cols-4` cứng** (App.jsx:1849) — ở 2560px mỗi KPI card 590px, nội dung chỉ 200px → 65% trống.
94. **`grid-cols-3` cho status panel** (App.jsx:1959) — ở 4K mỗi panel 780px, chip 90px lơ lửng giữa.
95. **Không có layout 2 cột chính** — Dashboard thiếu cột phụ (§3 ví dụ Primary 70% | Secondary 30%).
96. **Không có `2xl:` variant grid** — `grid-cols-4` giữ nguyên từ 1280 đến 3840.
97. **Form `grid-cols-4` trong modal 900px** (App.jsx:5284) — mỗi field 200px, label dài wrap 3 dòng.
98. **Form `grid-cols-3` trong modal** (App.jsx:5245) — field giãn theo nhưng label không.
99. **`grid-cols-7` calendar thiếu `minmax(0,1fr)`** — ô có thể bị nội dung ép rộng hơn.
100. **Kanban 5 cột `w-80` = 1664px + gap** — ở 1280px luôn phải cuộn ngang.
101. **Settings tab `grid-cols-3`** (App.jsx:4258) — 8 item trong lưới 3×3, ô cuối trống lệch.
102. **Không có `grid-auto-flow: dense`** — không lỗi do grid đều đồng nhất, nhưng thiếu tối ưu.
103. **`grid-rows` chỉ 1 lần** — calendar body mặc định content-driven, không fill chiều cao.
104. **Calendar body thiếu `min-h-0`** (App.jsx:2460) — `flex-1 overflow-y-auto p-4` có thể phình.
105. **Mọi `grid-cols-N` thiếu `min-width:0` trên item con** — nội dung dài sẽ phá track.
106. **Không có context panel phụ ở Dashboard** — §3 ví dụ 2 cột là pattern chuẩn.
107. **Layout 1 cột ở 2560px** — dải đọc 2300px gây mỏi mắt.
108. **KPI icon `w-16 h-16`** (App.jsx:1852) — ở card 590px, icon 64px lạc lõng.
109. **3 status panel `minHeight:'120px'` hard-code** (App.jsx:1966) — không theo constraint.
110. **Bar chart `height:'120px'` hard-code** (App.jsx:1925) — §46 cấm, không scale ở desktop.
111. **Tooltip chart `fontSize:'11px'`** (App.jsx:1944) — dưới token.
112. **Chart tick `fontSize: 9`** (App.jsx:1931, 1935) — không đọc được.
113. **Chart `radius={[6,6,0,0]}`** — số 6 không token hóa.
114. **Không debounce `ResponsiveContainer`** — resize liên tục gây render nặng.
115. **Không có chart skeleton** — §13–16 bắt buộc skeleton dùng chung geometry với chart thật.

## B6. Table Violations (116–135) — Mức: HIGH

116. **Không có `<caption>`** trên 4 bảng — vi phạm accessibility §25.
117. **`<thead>` không có `scope="col"`** — screen reader không phân biệt cột.
118. **`<td>` không có `scope`** tương ứng cho header cell dữ liệu.
119. **`min-w-[900px]` trên table** (App.jsx:2687) — §46 cấm arbitrary px cho structural.
120. **9 cột trong bảng nhân sự** — ở 1440px mỗi cột ~140px, Email bị truncate liên tục.
121. **Không có column resize** — người dùng không kiểm soát tỷ lệ cột.
122. **Không có column visibility** — không giải quyết mật độ thông tin ở màn hình hẹp.
123. **Không có sort** — bảng 9 cột phải đọc tuần tự.
124. **Không có pagination** — 500 nhân viên → 500 dòng DOM.
125. **Không có zebra striping hay row divider token** — chỉ `borderBottom` viết tay.
126. **Border 2 tone cho cùng 1 hệ** — row dùng `--border-secondary`, header dùng `--border-primary`.
127. **`hover-bright` + `hover:bg` trên cùng row** (App.jsx:2710) — `filter: brightness` trên cả row gây nhấp nháy text.
128. **Chỉ 4 bảng, không bảng nào dùng chung component** — nhân bản markup.
129. **Không `table-layout: fixed`** — cột co giãn theo nội dung, mỗi render có thể nhảy.
130. **Không có virtualization** cho bảng lớn.
131. **Cell padding `px-4 py-3` viết tay ~60 lần** — nên có `.cell` class.
132. **Input edit không có `aria-label`** — screen reader không biết đang sửa lương của ai.
133. **Không có empty state riêng cho bảng** — 0 kết quả lọc → bảng trống trơn.
134. **Không có loading row/skeleton row** — §13.
135. **Team chips `slice(0,2)` không có tooltip** xem phần còn lại.

## B7. Chip & Badge Violations (136–155) — Mức: MEDIUM

136. **`maxWidth:'90px'` cắt tên trong chip** (App.jsx:490) — tên Việt 2 từ thường > 90px → "Nguyễn V…". Nên dùng tooltip.
137. **`maxWidth:'100px'` cho ngày** (App.jsx:492) — chuỗi `01/01 → 05/01` bị cắt.
138. **Ba tầng text 10px/9px trong một chip** — mật độ thông tin quá cao.
139. **`opacity: 0.8` và `0.6`** cho text phụ chip — contrast xuống dưới 4.5:1.
140. **Chip không có `aria-label` đầy đủ** — screen reader đọc rối.
141. **Nút X xoá skill 10px** (App.jsx:5064) — dưới 24px touch target.
142. **Skill chip không có border** — chỉ bg tint, viền khó thấy.
143. **`rounded-full` 46 lần** — §33 nói radius mặc định 0–4px.
144. **5 bậc radius cùng tồn tại** `rounded(4) lg(8) xl(12) 2xl(16) full` — chưa có luật chọn.
145. **`rounded-2xl` cho icon KPI** (App.jsx:1852) trong khi chip khác `rounded-xl` — không nhất quán.
146. **Badge count `fontSize:'10px'`** (App.jsx:1975) — số đếm khó đọc.
147. **Badge "-25% lương" 9px** (App.jsx:1984) — gần như không đọc được.
148. **Chip không có hover state riêng** phần lớn — chỉ `hover-bright` chung.
149. **Chip không có focus state** — chip không keyboard-accessible.
150. **Filter chips `fontSize:'11px'`** (App.jsx:2117) — nhỏ hơn body 13px, nghịch hierarchy.
151. **Chip project `rounded-lg`** (App.jsx:5423) khác pill — biến thể không có luật.
152. **Không có overflow popover** — `+N` chỉ là text, không click được.
153. **Team chip `${color}20`** — nếu team color sáng thì contrast thấp.
154. **Chip không có `max-width` responsive** — ở mobile chip tự dài, đẩy layout.
155. **Không có chip variant "readonly"** phân biệt chip đã chọn với chip có thể xoá.

## B8. Div & Wrapper Discipline (156–175) — Mức: MEDIUM

156. **726 inline `style={{}}`** — §41 "zero raw pixel in component" vi phạm ở quy mô lớn nhất.
157. **Nested `<div>` không có class** — hàng trăm `<div>` trần chỉ để bọc, vi phạm §25.
158. **`<div className="flex flex-col min-w-0">` bọc thêm** (App.jsx:1454) trong khi Sidebar parent đã flex.
159. **`<div className="flex-1">` bọc quanh nội dung card** (App.jsx:1857) khi card đã flex — thừa 1 tầng.
160. **Card `rounded-xl` + child `rounded-lg` lồng nhau** 2 tầng bo góc — visual noise.
161. **`<span>` chứa `<div>`** ở một số chỗ — sai ngữ nghĩa HTML.
162. **`<p>` liền `<p>` trong modal form** (App.jsx:3672–3674) — không validate DOM.
163. **Tooltip dùng `div` thay vì `role="tooltip"`** — 6 vị trí.
164. **Icon button không có `aria-label`** — sidebar collapse, expand, bell, X…
165. **Không có `<ul>/<li>` cho menu list** — dùng `<div className="space-y-1 px-2">`.
166. **Không có `<label for>`** cho bất kỳ input nào — 60+ input không liên kết label.
167. **Input search không có `<label>` ẩn** — chỉ dựa vào placeholder.
168. **Table row click không có `tabIndex`/`onKeyDown`** (App.jsx:2712) — không keyboard-accessible.
169. **Status filter chips không có `aria-pressed`** — trạng thái toggle không được công bố.
170. **`key={idx}` 10 lần** (App.jsx:1993, 2038…) — reorder/xoá sẽ nhảy state. Vi phạm §48.
171. **Không có ErrorBoundary** — 1 lỗi trong 1 view làm trắng cả app.
172. **Không có Suspense boundary** — thiếu ranh giới lỗi.
173. **`App.jsx` 6.541 dòng monolith** — không có structure map §58.
174. **Component định nghĩa bên trong component cha** (`RequestCard` App.jsx:3642, `DetailedEmployeeChip` App.jsx:1730) — remount mỗi render.
175. **Không có file component riêng** — tất cả trong 1 file, không review được.

## B9. Skeleton, Motion & Responsiveness (176–190) — Mức: HIGH

176. **0 skeleton component** — §13 skeleton-first là bắt buộc.
177. **Chỉ 1 `animate-pulse`** toàn file — skeleton gần như không tồn tại.
178. **`LoadingScreen` là full-screen spinner** (App.jsx:543) — §14 nói skeleton phải giữ geometry.
179. **Layout shift khi load** — skeleton không có → nội dung nhảy từ 0 → full.
180. **`useMemo` 0 lần** — `filteredEmployees` tính lại mỗi render (App.jsx:2606, 2194).
181. **Clock `setInterval` 1000ms re-render toàn bộ tree** (App.jsx:1666) — Dashboard render mỗi giây gồm chart và table.
182. **Không có `React.memo`** — mọi component con render lại theo parent.
183. **`key` là index ở 10 chỗ** — thêm/xoá chip làm React tái sử dụng sai node.
184. **`transition` trên `*` selector** (App.jsx:6494) — hiệu năng kém, chuyển động không kiểm soát.
185. **Không `prefers-reduced-motion`** — có 4 animation `animate-spin/bounce`, không escape hatch.
186. **Không `focus-visible`** — không có focus ring chuẩn; chỉ có gradient focus cho input.
187. **Focus input dùng `!important` × 4** (App.jsx:6503–6508) — §55: "!important = architecture drift".
188. **Chỉ 26 breakpoint usages / 6.541 dòng** — responsive coverage rất mỏng.
189. **Không có `xl:`/`2xl:` layout thay đổi** — `2xl:` dùng 2 lần, thiếu thiết kế desktop rộng.
190. **Không `prefers-contrast`** — không hỗ trợ high contrast mode.


## B10. Quality, Semantics & Maintainability (191–200) — Mức: MEDIUM

191. **`App.css` template Vite còn sót** (42 dòng: `.logo`, `@keyframes logo-spin`, `#root max-width:1280px`).
192. **`src/App.jsx.backup` 219KB** trong thư mục src — file rác.
193. **`src/App.jsx.before-revert` 223KB** — file rác.
194. **`code-vibe/hr29-full.jsx` 239KB** trong repo root — file rác (đã revert nhưng chưa xoá).
195. **`src/data/sample-data.json` 20KB không được import** — dead asset.
196. **`src/assets/react.svg` 4KB không dùng** — dead asset.
197. **`public/vite.svg` làm favicon** (index.html:6) — branding sai.
198. **Không có ESLint rule cho design system** — eslint.config.js không chặn px rời/margin.
199. **Không có test nào** — không có visual regression để bảo vệ layout.
200. **`index.html` không có `theme-color`, không preload font, không `color-scheme: dark`** — thiếu polish desktop.


---

## PHẦN C — ƯU TIÊN HÀNH ĐỘNG (Desktop-first)

### P0 — Làm ngay (impact cao, effort thấp)

| # | Hành động | Vị trí | Lợi ích Desktop |
|---|---|---|---|
| 1 | `h-screen` → `h-dvh`, thêm `w-dvw` | App.jsx:6342 | Fix cắt viewport |
| 2 | Gộp 2 `:root` thành 1 SSOT | index.css:5 / App.jsx:6425 | Fix 8 token conflict |
| 3 | Xoá 3 file backup + `App.css` | src/ | Giảm ~680KB rác |
| 4 | Thêm `--text-3xs:10px`, `--text-4xs:9px` rồi thay 67 chỗ | App.jsx:6473 | Literal → token |
| 5 | `min-h-0` cho mọi scroll container | 19 chỗ `overflow-y-auto` | Fix overflow bug |
| 6 | `flex-shrink-0` cho Sidebar | App.jsx:1322 | Fix sidebar bị bóp |
| 7 | Bỏ `transition` trên `*` | App.jsx:6494 | Hiệu năng |
| 8 | Chuyển `@import` font ra `index.html` + `preconnect` | App.jsx:6423 | Fix FOIT |

### P1 — Tái cấu trúc grid cho Desktop

| # | Hành động | Hiện tại | Đề xuất |
|---|---|---|---|
| 9 | Dashboard 2 cột | 1 cột full width | `grid-cols-[minmax(0,7fr)_minmax(0,3fr)]` |
| 10 | KPI grid responsive | `grid-cols-4` | `grid-cols-2 xl:grid-cols-4 2xl:grid-cols-6` |
| 11 | Sidebar scale | `w-64` | `w-64 2xl:w-72` |
| 12 | Header scale | `h-14` | `h-14 2xl:h-16` |
| 13 | Modal employee width | `w-[900px]` | `w-[min(1200px,92vw)]` |
| 14 | Content max-width | không có | `--content-max: 1920px` |
| 15 | Chart height | `120px` hard-code | `h-[clamp(120px,18vh,220px)]` |
| 16 | Kanban column | `w-80` | `w-[clamp(280px,22vw,360px)]` |
| 17 | Chiến lược breakpoint | 26 usages | Ít breakpoint, nhiều `clamp()` hơn |

### P2 — Token hoàn chỉnh

| # | Hành động | Chi tiết |
|---|---|---|
| 18 | Token spacing vào `tailwind.config.js` | `spacing: { 'space-md': 'var(--space-md)' }` |
| 19 | Token color vào Tailwind | `colors: { 'c-primary': 'var(--color-text-primary)' }` |
| 20 | Xoá 100+ utility class chết | index.css:436–657 |
| 21 | Thay 151 hex literal | bằng `var(--color-*)` |
| 22 | Thêm token opacity | `--opacity-10/20/25/30` |
| 23 | Thêm token line-height | `--lh-tight:1.1 / --lh-base:1.5` |
| 24 | Thêm token font-weight | `--fw-medium:500` etc. |
| 25 | ESLint rule | chặn `style={{…px` và `m[trbl]-` trong JSX |

### P3 — Component primitives

| # | Hành động |
|---|---|
| 26 | Tạo `Table` component dùng chung cho 4 bảng |
| 27 | Tạo `Chip` component với 4 variant |
| 28 | Tạo `Skeleton` component theo geometry thật |
| 29 | Tạo `Modal` component có focus trap + Escape + scroll lock |
| 30 | Tạo `Field` component (label + input + error) |
| 31 | Tách 6 file từ App.jsx monolith |
| 32 | Thêm `ErrorBoundary` |
| 33 | Thêm `useMemo` cho filtered lists |
| 34 | Tách Clock thành component riêng + `React.memo` |

---

## KẾT LUẬN

**Điểm mạnh cốt lõi:** Cấu trúc frame 3 tầng đúng; 11/11 view root nhất quán `flex flex-col h-full`; token color thực sự được dùng (702 lần); table có sticky header + z-index và inline edit có keyboard flow; chip có 5 biến thể có chủ đích; scroll boundary có chủ đích ở table/kanban/chip row.

**Điểm yếu cốt lõi:**
1. **0 lần `fr`/`minmax()`** — toàn bộ tỷ lệ nằm trong `grid-cols-N` cứng → không mở rộng được ở desktop lớn.
2. **2 nguồn token xung đột** — `:root` conflict ở 8+ giá trị.
3. **232 vi phạm margin** (146 Tailwind + 86 inline) — trái §8.
4. **67 chỗ text 9–11px** — dưới ngưỡng đọc, đặc biệt tệ ở màn hình lớn.
5. **0 skeleton** — loading dùng spinner fullscreen, vi phạm §13–16.
6. **Chỉ 26 breakpoint usages / 6.541 dòng** — thiếu thiết kế cho 1920–3840px.

**Ước lượng tiến độ:** P0 (8 việc) → layout ổn định mọi resolution. P0+P1+P2 (25 việc) → đạt ~80% FFCLS. Full compliance cần thêm P3 (9 việc).

---

*Báo cáo tạo bằng phân tích tĩnh 6.541 dòng JSX + 657 dòng CSS. Mọi số liệu đếm tự động từ mã nguồn.*

