# FE ONE-SHOT FRAMEWORK
### Hệ thống quyết định: Nội dung gì → Thiết kế gì → Làm thế nào

**Phiên bản:** 1.0
**Mục tiêu:** Từ input **5 đầu tính năng** → giao diện hoàn chỉnh, chạy được, đúng yêu cầu, trong 1 lần giao.

| Tầng | Câu hỏi | Output |
|---|---|---|
| **BA** | Nội dung gì? | Inventory nội dung + Ma trận quyền |
| **UI** | Nên thiết kế gì? | Component đã quyết + Frame layout |
| **UX** | Làm thế nào? | Chuỗi tương tác + Motion |
| **Code** | Hiện thực ra sao? | File + Token + Contract |

**Thứ tự bắt buộc:** BA → UI → UX → Code. Không bao giờ đảo.

---

# PART 1 — BA: NỘI DUNG GÌ

## 1.1 Input contract

Input tối thiểu: **tên 5 tính năng**. Không cần biết trước màu sắn, layout, hay thư viện.

```yaml
input:
  - feature_1: "Lịch chấm công"
  - feature_2: "Quản lý nhân sự"
  - feature_3: "Duyệt đơn nghỉ phép"
  - feature_4: "Teams"
  - feature_5: "Cài đặt"
```

## 1.2 Bước BA-1: Nhân bản nội dung — mỗi feature trả lời 6 câu

Với **TỪNG** feature. Không câu nào trả lời "không rõ" — không rõ = non-goal.

```yaml
feature: "Lịch chấm công"
1_thuc_the:  "Xem lịch theo ngày, thấy ai đi muộn/nghỉ/vắng"
2_du_lieu:   ["ngày", "nhân viên", "trạng thái", "giờ check-in"]
3_quan_he:   "ngày 1-n nhân viên; nhân viên 1-1 nhân sự"
4_hanh_dong: ["xem", "duyệt/từ chối", "sửa"]
5_ai_dc:     ["quản trị", "nhân viên"]
6_khong_lam: ["in lịch", "gửi email"]      # non-goal
```

## 1.3 Bước BA-2: Chuẩn hoá thành Entity

Mọi feature phải quy về 1 trong 6 entity gốc. Không thêm entity mới.

| Entity | Bản chất | Dấu hiệu nhận biết |
|---|---|---|
| `Item` | Bản ghi có mốc thời gian | "khi nào xảy ra" |
| `Record` | Bản ghi vĩnh viễn | "thông tin này tồn tại" |
| `Relation` | Nhiều-nhiều | "A thuộc B, B thuộc A" |
| `Aggregate` | Số liệu tổng hợp | "bao nhiêu / tỉ lệ" |
| `Config` | Thiết lập | "người quản trị đặt" |
| `Request` | Việc cần duyệt | "chờ ai quyết" |

## 1.4 Bước BA-3: Ma trận quyền (bắt buộc)

Mỗi hành động gắn 1 quyền. **Không có quyền = không render nút**, không phải disable.

| Hành động | Quyền | Nếu không có quyền |
|---|---|---|
| Xem | `view` | Ẩn cả khung |
| Tạo | `create` | Ẩn nút |
| Sửa | `edit` | Ẩn icon edit từng field |
| Xóa | `delete` | Ẩn nút |
| Duyệt | `approve` | Ẩn nút duyệt, chỉ cho xem |

## 1.5 Bước BA-4: Content inventory

```yaml
inventory:
  - id: kpi_nhan_su
    type: Aggregate
    primary:   "Tổng nhân sự"                     # chữ lớn nhất
    secondary: ["tăng/giảm %", "so với tháng trước"]  # tối đa 2
    action:    "click → mở danh sách"
    ssot: true
```

## 1.6 SSOT — Quy tắc compaction

> **1 nội dung lớn chính + tối đa 2 dòng phụ nhỏ + "Xem thêm" → popup.**

```text
┌─ card 280×112 ────────────────────┐
│  NGUY HIỂM                  ← 1 nội dung chính (text-2xl)  │
│  Đang chờ duyệt             ← phụ 1 (text-xs tertiary)      │
│  Từ 3 nguồn · 2h trước     ← phụ 2 (text-xs tertiary)      │
│                     [Xem thêm →] ← 1 hành động duy nhất      │
└────────────────────────────────────┘
```

- Chiều cao: `64px + 2×18px + 14px = 114px → token 112px`
- Bề rộng chữ: `min(240px, 60% frame)`
- **Cấm 3 dòng phụ trở lên.** 3 dòng phụ = phải tách thành 2 card.

## 1.7 Bước BA-5: Non-goal

Mỗi feature tối đa **3 non-goal**. Đây là hàng rào chống scope creep.



---

# PART 2 — UI: NÊN THIẾT KẾ GÌ

## 2.1 Bảng tra cứu — Entity → Component

| Entity / Dạng dữ liệu | Component bắt buộc | Frame chiếm | Không được dùng |
|---|---|---|---|
| **Aggregate đơn lẻ** | StatCard | 1/6 chiều ngang | Bảng |
| **Aggregate nhiều chiều** | ChartCard | 2/3 chiều ngang | StatCard lặp |
| **Time-slot** | GridCalendar | 1fr (rộng nhất) | Bảng |
| **Record nhiều, cột cố định** | DataTable | 1fr | Card grid |
| **Record ít, giàu text/ảnh** | CardGrid | 1fr | Bảng |
| **Relation** (tag, team, kỹ năng) | Chip | intrinsic | Pill to |
| **Trạng thái đơn lẻ** | Badge | intrinsic | Chip |
| **Việc chờ duyệt** | KanbanBoard | 1fr | Table |
| **Cấu hình** | FormPanel | 1/3 chiều ngang | Modal |
| **Chi tiết 1 record** | Modal giữa màn hình | 900px cố định | Drawer |
| **Nội dài > 3 dòng** | Popover/Modal | theo nội dung | Tooltip |

## 2.2 Ví dụ chuẩn hoá — Lịch chấm công

```yaml
feature: "Lịch chấm công"
quyet_dinh:
  - "Theo dõi theo ngày"     → Time-slot → GridCalendar 7 cột
  - "1 ngày có nhiều người"  → mỗi ô = Cell chứa Chip
  - "3 trạng thái"           → Chip color theo Badge token
  - "muốn xem ai"            → Cell clickable → Modal giữa màn hình
  - "sửa từng mục"           → Modal có Edit từng chip → form → Save/Cancel
  - "không phải ai cũng sửa" → can(perm.edit) mới render nút Edit
```

**Kết quả bắt buộc:**

## 2.3 Layout frame system — dàn giáo cố định

### Nguyên tắc cốt lõi

> **Body KHÔNG BAO GIỜ scroll. Mỗi frame con tự scroll riêng.**

```css
/* L0 — Viewport */
html, body, #root { height: 100%; overflow: hidden; }

/* L1 — Body frame: dàn giáo cố định */
.app-body {
  display: grid;
  grid-template-columns: 64px minmax(0,256px) minmax(0,1fr);
  grid-template-rows: 56px minmax(0,1fr);
  height: 100dvh;
  overflow: hidden;
  min-width: 0; min-height: 0;
}

/* L2 — Mỗi ô của dàn giáo = 1 frame độc lập */
.app-frame {
  display: flex; flex-direction: column;
  min-width: 0;
  min-height: 0;          /* BẮT BUỘC — thiếu nó là con phá kích thước */
  overflow: hidden;
}

/* L3 — Vùng scroll duy nhất trong frame */
.app-frame__scroll { flex:1; min-height:0; overflow-y:auto; overflow-x:hidden; }
```

### Quy tắc Fill — không vượt frame cha

```css
.frame {
  display:flex; flex-direction:column;
  min-width:0; min-height:0;
  gap:var(--gap); padding:var(--pad);
}
.frame__fill { flex:1; min-width:0; min-height:0; }  /* CHIẾM HẾT */
.frame__fit  { flex:0 0 auto; }                      /* GIỮ KÍCH THƯỚC */
```


## 2.4 Ma trận Truncate / Wrap / Scroll

| Loại nội dung | Quy tắc | CSS bắt buộc |
|---|---|---|
| Text 1 dòng ngắn (nhãn, tag) | Không cắt | `white-space: nowrap` |
| Text có thể dài (tên, email) | **Truncate** | `min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap` |
| Text đa dòng (mô tả) | **Clamp** | `display:-webkit-box; -webkit-line-clamp:2; overflow:hidden` |
| Chip trong ô lịch | Truncate + giới hạn số | `slice(0,3)` + `+N` |
| Bảng dài | Scroll bên trong | wrapper `overflow:auto` + `min-h-0` |
| Cột bảng rộng | `minWidth` chứ không `width` | cho phép co giãn |
| Danh sách card | Wrap, không scroll ngang | `flex-wrap: wrap` |

> **Điều kiện của Truncate:** mọi tầng cha phải có `min-width: 0`. Không có nó thì `truncate` không hoạt động.


## 2.5 Tỉ lệ thông tin — bài toán trình bày 5 tính năng MVP

### 2.5.1 Nguyên tắc

> **Không chia đều. Chia theo mức độ ra quyết định.**
> Thông tin dùng để **quyết** chiếm nhiều diện tích hơn thông tin dùng để **tra cứu**.

### 2.5.2 Tỉ lệ chuẩn theo vai trò

```text
┌──────────── 100% chiều ngang Main ────────────┐
│  A. VÙNG QUYẾT ĐỊNH   62%  │  B. VÙNG TRA CỨU  38% │
│  (KPI, biểu đồ, hành động)  │  (bảng, lịch, form)   │
└─────────────────────────────────────────────────┘
```

**Phân bổ chiều cao trong Main:**

| Tầng | % cao | Nội dung |
|---|---|---|
| T1 — Toolbar | 8% (fixed 56px) | Tìm kiếm, filter, action |
| T2 — Primary | 45% | Grid lịch / Chart / Kanban |
| T3 — Secondary | 35% | Bảng / Danh sách |
| T4 — Tertiary | 12% | Stat nhỏ, chú thích |

### 2.5.3 Áp dụng cho 5 feature

| # | Feature | Layout tỉ lệ | Lý do |
|---|---|---|---|
| 1 | **Dashboard** | cols `minmax(0,7fr) minmax(0,3fr)`; rows `minmax(0,2fr) minmax(0,3fr)` | KPI dẫn dắt · Chart phụ; Row2: Bảng 2fr · Status 3fr |
| 2 | **Lịch chấm công** | `minmax(0,4fr) minmax(0,1fr)` | Lịch 4/5 (đọc là chính) · Panel chi tiết 1/5 |
| 3 | **Quản lý nhân sự** | **100% ngang**, rows `minmax(0,1fr)` | Bảng là toàn bộ giá trị; chia nhỏ sẽ làm hỏng bảng |
| 4 | **Duyệt đơn** | `repeat(N, minmax(0,1fr))` | Kanban chia đều vì các cột cùng quyền ưu tiên |
| 5 | **Cài đặt** | `minmax(0,1fr) minmax(0,3fr)` | Menu nhỏ 1fr · Form rộng 3fr (form cần bề ngang) |

### 2.5.4 Cây quyết định chọn tỉ lệ

```text
Có bao nhiêu khối ngang hàng?
├─ 1 khối           → 100%, không chia
├─ 2 khối
│   ├─ Một khối dẫn dắt quyết định → 7fr : 3fr
│   ├─ Cả hai ngang quyền ưu tiên    → 1fr : 1fr
│   └─ Một khối cần bề ngang (form)  → 1fr : 3fr
└─ N khối (3–6)

---

# PART 3 — UX: LÀM THẾ NÀO

## 3.1 Chuỗi tương tác chuẩn (Click chéo tham chiếu)

```text
BƯỚC 1  Click vào bất kỳ đơn vị thông tin nào (cell / chip / row / stat)
   ↓
BƯỚC 2  Modal mở GIỮA MÀN HÌNH (không phải sidebar, không phải drawer)
   ↓
BƯỚC 3  Modal hiện: tiêu đề + nội dung chi tiết đầy đủ
   ↓        └─ mỗi hạng mục có icon Edit riêng (nếu có quyền edit)
   ↓
BƯỚC 4  Bấm Edit hạng mục đó → riêng hạng mục đó chuyển sang form
   ↓
BƯỚC 5  Save  → lưu + đóng form + giữ modal
        Cancel → hoàn tác + giữ modal
   ↓
BƯỚC 6  Đóng modal (Esc / click nền) → trở về đúng vị trí đang xem
```

**Bất biến của chuỗi này:**
- Modal **luôn ở giữa màn hình**, max-width cố định, cao tối đa 90dvh, tự scroll bên trong
- Edit **theo từng hạng mục**, không edit cả modal một lần
- Save/Cancel **luôn hiện** khi đang edit, nằm trong modal
- Không có quyền `edit` → không có icon Edit ở đâu cả

## 3.2 Contract của Modal

```jsx
<DetailModal
  open={open} onClose={close} title={record.title}
  sections={[
    { id:'basic',  label:'Thông tin cơ bản', fields:[...], editable: can('edit') },
    { id:'job',    label:'Công việc',        fields:[...], editable: can('edit') },
    { id:'history',label:'Lịch sử',         fields:[...], editable: false },
  ]}
/>
```

| Thuộc tính | Giá trị bắt buộc |
|---|---|
| Vị trí | `position:fixed; inset:0; display:grid; place-items:center` |
| Bề rộng | `min(900px, 100vw - 2*var(--pad-outer))` |
| Chiều cao | `max-height:90dvh; overflow-y:auto; min-height:0` |
| Focus | Tự focus khi mở; trả focus về trigger khi đóng |
| A11y | `role="dialog" aria-modal="true" aria-labelledby` |
| Esc | Đóng |
| Backdrop | Click đóng, nhưng **không** đóng khi đang edit |

## 3.3 Quyết định tương tác theo đối tượng

| Đối tượng | Click vào → | Khi không có quyền |
|---|---|---|
| StatCard | Modal danh sách liên quan | Ẩn card |
| Chip trong Cell | Modal nhân viên đó | Chip readonly, không pointer |
| Cell lịch | Modal ngày đó | — |
| Table row | Modal record | Row không pointer |
| Kanban card | Modal chi tiết | — |
| Form field | Vào chế độ edit nếu có quyền | Hiện dạng text tĩnh |

## 3.4 Trạng thái bắt buộc của mọi component tương tác

```text
default → hover → focus-visible → active → selected → disabled
```

| Trạng thái | Dấu hiệu bắt buộc |
|---|---|
| hover | nền sáng hơn 4–6% |
| focus-visible | viền 2px `--color-focus` + `outline-offset: 2px` |
| active | nền tối hơn 4% |
| selected | viền accent + nền accent 10% |
| disabled | `opacity:.45; cursor:not-allowed` + không bắt sự kiện |

## 3.5 Feedback bắt buộc cho mọi hành động

| Hành động | Feedback |
|---|---|
| Lưu thành công | Toast success, tự ẩn sau 4s |
| Lỗi | Toast error, **không** tự ẩn |
| Hủy | Không cần toast |
| Xóa | Toast có nút **Undo** |
| Tải > 300ms | Skeleton — không spinner overlay |

---

# PART 4 — MOTION & POLISH

## 4.1 Nguyên tắc

> **Không static.** Mọi chuyển trạng thái phải có chuyển động.
> Nhưng chuyển động phải **phục vụ nhận thức**, không phải để trang trí.

| Tiêu chí | Giá trị |
|---|---|
| Mục đích | Dẫn mắt mắt tới nơi thay đổi |
| Thời lượng | 120–320ms |
| easing vào | `cubic-bezier(0.16, 1, 0.3, 1)` (decelerate) |
| easing ra | `cubic-bezier(0.4, 0, 1, 1)` (accelerate) |
| easing cả hai | `cubic-bezier(0.4, 0, 0.2, 1)` |
| Số thuộc tính động | ≤ 2 mỗi lần |

## 4.2 Motion tokens

```css
:root {
  --motion-1: 120ms;  /* micro  : hover, press     */
  --motion-2: 180ms;  /* element: chip add/remove */
  --motion-3: 240ms;  /* panel  : expand/collapse  */
  --motion-4: 320ms;  /* modal, page transition   */
  --ease-in:   cubic-bezier(0.16, 1, 0.3, 1);
  --ease-out:  cubic-bezier(0.4, 0, 1, 1);
  --ease-both: cubic-bezier(0.4, 0, 0.2, 1);
}
```

## 4.3 Keyframe library

```css
/* --- Enter --- */
@keyframes fade-in     { from{opacity:0}                            to{opacity:1} }
@keyframes fade-in-up  { from{opacity:0;transform:translateY(8px)}   to{opacity:1;transform:none} }
@keyframes scale-in    { from{opacity:0;transform:scale(.96)}        to{opacity:1;transform:none} }
@keyframes slide-down  { from{opacity:0;transform:translateY(-6px)}  to{opacity:1;transform:none} }
@keyframes slide-right { from{opacity:0;transform:translateX(24px)}  to{opacity:1;transform:none} }

/* --- Exit --- */
@keyframes fade-out    { from{opacity:1} to{opacity:0} }
@keyframes scale-out   { from{opacity:1;transform:scale(1)}   to{opacity:0;transform:scale(.96)} }
@keyframes slide-out-right { from{opacity:1;transform:none} to{opacity:0;transform:translateX(100%)} }

/* --- Feedback --- */
@keyframes shake {
  10%,90% { transform:translateX(-1px) }
  20%,80% { transform:translateX(2px)  }
  30%,50%,70% { transform:translateX(-4px) }
  40%,60% { transform:translateX(4px)  }
}
@keyframes pulse-soft   { 0%,100%{opacity:1} 50%{opacity:.45} }
@keyframes skeleton-sweep {
  0%   { background-position: 200% 0 }
  100% { background-position: -200% 0 }
}

/* --- Data --- */
@keyframes count-in { from{opacity:0;transform:translateY(6px)} to{opacity:1;transform:none} }
@keyframes bar-grow { from{transform:scaleY(0)} to{transform:scaleY(1)} }
```

**Cách dùng trong Tailwind:**

```js
// tailwind.config.js
keyframes: {
  'fade-in-up': {'0%':{opacity:0,transform:'translateY(8px)'},'100%':{opacity:1,transform:'none'}},
  'scale-in':   {'0%':{opacity:0,transform:'scale(.96)'},'100%':{opacity:1,transform:'none'}},
  'shake':      {'10%,90%':{transform:'translateX(-1px)'},'40%,60%':{transform:'translateX(4px)'}},
  'slide-right':{'0%':{opacity:0,transform:'translateX(24px)'},'100%':{opacity:1,transform:'none'}},
},
animation: {
  'fade-in-up':'fade-in-up var(--motion-3) var(--ease-out) both',
  'scale-in':'scale-in var(--motion-2) var(--ease-in) both',
  'shake':'shake 400ms var(--ease-out)',
  'slide-right':'slide-right var(--motion-3) var(--ease-out) both',
}
```

## 4.4 Bảng ánh xạ — Sự kiện → Animation

| Sự kiện | Animation | Duration | Easing |
|---|---|---|---|
| Hover card | `translateY(-1px)` + shadow | `--motion-1` | ease-both |
| Press button | `scale(.97)` | `--motion-1` | ease-out |
| Chip thêm | `scale-in` | `--motion-2` | ease-in |
| Chip xoá | `scale-out` + collapse width | `--motion-2` | ease-out |
| Panel mở | `slide-down` | `--motion-3` | ease-in |
| Modal vào | `fade-in` overlay + `scale-in` box | `--motion-4` | ease-out |
| Modal ra | `fade-out` + `scale-out` | `--motion-2` | ease-out |
| Toast vào | `slide-in-right` | `--motion-3` | ease-out |
| Toast ra | `slide-out-right` | `--motion-2` | ease-in |
| Loading | `pulse-soft` vô hạn | 1200ms | linear |
| Skeleton | `skeleton-sweep` | 1400ms | linear |
| Drag card | `rotate(3deg) scale(1.02)` + shadow | `--motion-2` | ease-out |
| Drop vào cột | `scale(1.03)` highlight | `--motion-2` | ease-out |
| Lỗi form | `shake` | 400ms | ease-out |
| Số liệu đổi | `count-in` | `--motion-3` | ease-out |
| Chart render | `bar-grow` (stagger 40ms) | 600ms | ease-out |
| Tooltip | `fade-in-up` | `--motion-1` | ease-out |
| Dropdown | `slide-down` + fade | `--motion-2` | ease-out |
| Route đổi | `fade-in` content | `--motion-3` | ease-out |
| Focus ring | `box-shadow` transition | `--motion-1` | ease-out |

## 4.5 Stagger — chuyển động theo bậc

```css
.stagger > * { animation: fade-in-up var(--motion-3) both; }
.stagger > *:nth-child(1){ animation-delay:  0ms }
.stagger > *:nth-child(2){ animation-delay: 40ms }
.stagger > *:nth-child(3){ animation-delay: 80ms }
/* +40ms mỗi phần tử, tối đa 8 */
```

Dùng cho: card list vừa load, KPI row, 6 dòng table đầu.

## 4.6 Motion thuần cho React — không cần thư viện

```jsx
function useEnter(delay = 0) {
  const [on, setOn] = useState(false);
  useEffect(() => {
    const t = requestAnimationFrame(() => setOn(true));
    return () => cancelAnimationFrame(t);
  }, []);
  return { className: on ? 'animate-fade-in-up' : 'opacity-0',
           style: { animationDelay: `${delay}ms` } };
}
```

```js
// tailwind.config.js — dùng token, không hardcode ms
theme: { extend: {
  keyframes: {
    'fade-in-up':  {'0%':{opacity:0,transform:'translateY(8px)'},'100%':{opacity:1,transform:'none'}},
    'scale-in':    {'0%':{opacity:0,transform:'scale(.96)'},'100%':{opacity:1,transform:'none'}},
    'slide-right': {'0%':{opacity:0,transform:'translateX(24px)'},'100%':{opacity:1,transform:'none'}},
    'shake':       {'10%,90%':{transform:'translateX(-1px)'},'40%,60%':{transform:'translateX(4px)'}},
  },
  animation: {
    'fade-in-up': 'fade-in-up var(--motion-3) var(--ease-out) both',
    'scale-in':   'scale-in   var(--motion-2) var(--ease-in)  both',
    'slide-right':'slide-right var(--motion-3) var(--ease-out) both',
    'shake':      'shake 400ms var(--ease-out)',
  },
}}
```

**Lưu ý:** Tailwind không đọc được CSS variable trong `theme.extend` cho keyframes, nên khai báo duration ở class (`animate-*`) dùng giá trị số, hoặc dùng class `.animate-*` tự viết trong `base.css` để giữ 100% token discipline. Khuyến nghị: **viết animation class trong CSS**, không dùng `tailwind.config.js`, để mọi giá trị đều đi qua token.

## 4.7 Transition nền tảng — polish bắt buộc

```css
:root {
  --t-fast: 120ms cubic-bezier(.4,0,.2,1);
  --t-base: 180ms cubic-bezier(.4,0,.2,1);
  --t-slow: 320ms cubic-bezier(.4,0,.2,1);
}

/* CHỌN LỌC — KHÔNG dùng `* { transition: all }` */
.card,.btn,.chip,.input,.table-row,.nav-item {
  transition:
    background-color var(--t-fast),
    border-color     var(--t-fast),
    color            var(--t-fast),
    transform        var(--t-fast),
    box-shadow       var(--t-base),
    opacity          var(--t-fast);
}

.skeleton {
  background: linear-gradient(90deg, var(--surface-1) 25%, var(--surface-2) 37%, var(--surface-1) 63%);
  background-size: 200% 100%;
  animation: skeleton-sweep 1400ms linear infinite;
  border-radius: var(--radius-1);
}
```

## 4.8 Tôn trọng người dùng — BẮT BUỘC

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: .01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .01ms !important;
    scroll-behavior: auto !important;
  }
}
```

## 4.9 Checklist "không static"

- [ ] Hover mọi element tương tác có phản hồi ≤120ms
- [ ] Modal có vào/ra, không xuất hiện đột ngột
- [ ] Toast trượt vào, không hiện cứng
- [ ] Chip thêm/xoá có animation
- [ ] Bảng có stagger khi load (6 dòng đầu)
- [ ] Chart có animation khi render data
- [ ] Dropdown/tooltip có fade
- [ ] Skeleton có shimmer, không phải block xám tĩnh
- [ ] Số liệu thay đổi có `count-in`
- [ ] Lỗi form có `shake`
- [ ] Focus ring chuyển động mượt
- [ ] Có `prefers-reduced-motion`



---

# PART 5 — CODE: HIỆN THỰC RA SAO

## 5.1 Cấu trúc thư mục bắt buộc

```text
src/
├── styles/
│   ├── tokens.css        ← SSOT: màu, space, radius, motion, font, z
│   ├── base.css          ← reset + html/body overflow:hidden + reduced-motion
│   └── utilities.css     ← .frame, .frame__fill, .frame__scroll, .truncate-1
├── primitives/           ← contract ổn định, KHÔNG chứa domain
│   └── Card, Button, Chip, Badge, Modal, Toast, Input, Select, Table, Skeleton
├── patterns/             ← có layout riêng, dùng lại được
│   └── DataTable, GridCalendar, KanbanBoard, StatCard, ChartCard, FormPanel
├── features/             ← MỖI 1 feature = 1 thư mục
│   ├── attendance/  { CalendarView.jsx, store.js, schema.js }
│   ├── employees/   { EmployeesView.jsx, columns.js }
│   └── requests/    { RequestsBoard.jsx, approve.js }
├── lib/                  ← useEnter, useCan, useToast
└── app/
    ├── AppShell.jsx      ← dàn giáo grid cố định
    └── router.jsx
```

**Quy tắc phụ thuộc (1 chiều, không bao giờ đảo):**
```text
app → features → patterns → primitives → styles
```

## 5.2 Token file — SSOT duy nhất

```css
/* tokens.css — KHÔNG token nào được khai ở file khác */
:root {
  /* Color — semantic, tối đa 6 giá trị mỗi family */
  --surface-0:#0b0d10; --surface-1:#14171c; --surface-2:#1c2027;
  --surface-3:#262b33; --surface-hover:#2a303a;
  --text-1:#e8edf4;    --text-2:#98a3b3;     --text-3:#667085;
  --accent:#3b82f6;    --accent-weak:rgba(59,130,246,.12);
  --success:#10b981;   --warning:#f59e0b;     --danger:#ef4444;  --info:#38bdf8;
  --border-1:#232830;  --border-2:#313945;

  /* Space — 6 giá trị */
  --sp-1:4px; --sp-2:8px; --sp-3:12px; --sp-4:16px; --sp-5:24px; --sp-6:32px;

  /* Radius — 5 giá trị */
  --radius-1:4px; --radius-2:8px; --radius-3:12px; --radius-4:16px; --radius-full:999px;

  /* Font — 6 bậc, KHÔNG có 9px/10px */
  --fs-1:11px; --fs-2:12px; --fs-3:13px; --fs-4:14px; --fs-5:16px; --fs-6:20px;

  /* Motion */
  --motion-1:120ms; --motion-2:180ms; --motion-3:240ms; --motion-4:320ms;

  /* Z — 6 bậc */
  --z-base:1; --z-sticky:10; --z-card:20; --z-overlay:40; --z-modal:50; --z-toast:90;

  /* Frame */
  --canvas-max:2560px; --pad-outer:16px;
  --rail-w:64px; --sidebar-w:256px; --header-h:56px;
}
```

## 5.3 Base — nền tảng bắt buộc

```css
*, *::before, *::after { box-sizing: border-box; }
html, body, #root { height: 100%; margin: 0; overflow: hidden; }
body { font-family: var(--font-ui); -webkit-font-smoothing: antialiased; }

@media (prefers-reduced-motion: reduce) {
  *,*::before,*::after{ animation-duration:.01ms !important; transition-duration:.01ms !important; }
}
```

## 5.4 Workflow Code — 10 bước bắt buộc

| # | Bước | Output | Điều kiện qua |
|---|---|---|---|
| 1 | Viết `schema.js` | entity + field + quyền | Không field nào chưa có quyền |
| 2 | Viết `tokens.css` | Toàn bộ giá trị | Không literal px trong component |
| 3 | Viết `AppShell` | Dàn giáo grid | `body` không scroll |
| 4 | Viết primitives | 8 component nền | Mỗi cái có contract rõ |
| 5 | Viết patterns | 6 pattern layout | Dùng `minmax(0,1fr)` |
| 6 | Viết feature view | 5 view | Mỗi view là `frame` + 3 tầng |
| 7 | Gắn interaction | Modal + Edit + Save/Cancel | Chuỗi 6 bước chạy hết |
| 8 | Gắn motion | Keyframe theo bảng 4.4 | Có `prefers-reduced-motion` |
| 9 | Gắn a11y | role, aria, focus | Tab đi hết được |
| 10 | Chạy audit | Báo cáo 5 mục | 0 FAIL |

## 5.5 Component contract chuẩn

```jsx
function Chip({ label, tone = 'neutral', onRemove, removable, ...rest }) {
  return (
    <span className={cx('chip', `chip--${tone}`, removable && 'chip--removable')} {...rest}>
      <span className="chip__label truncate-1">{label}</span>
      {removable && (
        <button className="chip__x" onClick={onRemove} aria-label={`Xóa ${label}`}>
          <X size={12} />
        </button>
      )}
    </span>
  );
}
```

**Ràng buộc:**
- Nhận `tone` (semantic) chứ không nhận `color` (thực tế)
- Không nhận `style` từ ngoài (tránh phá token)
- Nếu component con tự có margin → parent lo `gap`

## 5.6 Hook quyền

```js
const can = (action) => PERMISSIONS[role].includes(action);
// Ẩn nút:  {can('create') && <Button/>}   ← KHÔNG dùng disabled
```

---

# PART 6 — AUDIT FLOW

## 6.1 Audit 5 mục — chạy trước khi bàn giao

### Audit 1 — Token compliance
```bash
# Cấm: literal px trong component
grep -rn "fontSize: '[0-9]" src/            # kết quả phải = 0
grep -rn "marginTop\|marginBottom\|marginLeft\|marginRight" src/  # = 0
grep -rn "#[0-9a-fA-F]\{6\}" src/ | grep -v tokens.css  # chỉ được 0 hoặc trong palette
grep -rn "transition: all\|transition:'all'" src/  # = 0
```
**Pass:** 0 vi phạm.

### Audit 2 — Layout constraint
```bash
grep -rn "fr\b" src/ | wc -l            # phải > 0
grep -rn "minmax(" src/ | wc -l        # phải > 0
grep -rn "100vh\|100vw" src/           # = 0 (phải dùng dvh/dvw)
grep -rn "min-h-0" src/ | wc -l        # phải ≥ số scroll container
```
**Pass:** có `fr`, có `minmax`, không `100vh`, `min-h-0` đủ.

### Audit 3 — Scroll ownership
```bash
grep -rn "overflow-y-auto\|overflow-auto" src/ | wc -l
```
**Pass:** mỗi vùng scroll nằm trong 1 frame có `flex:1; min-height:0`; `body` không bao giờ scroll.

### Audit 4 — A11y
```bash
grep -rn "onClick=" src/ | wc -l
grep -rn "aria-label\|role=" src/ | wc -l
grep -rn "prefers-reduced-motion" src/  # phải có ≥1
```
**Pass:** mọi icon-only button có `aria-label`; có `role="dialog"`; có reduced-motion.

### Audit 5 — Motion
```bash
grep -rn "@keyframes" src/ | wc -l    # phải ≥ 6
grep -rn "animation:" src/ | wc -l
```
**Pass:** có keyframe cho enter/exit/loading/skeleton/error; có bảng 4.4 áp dụng.

## 6.2 Checklist bàn giao (Definition of Done)

**Frame & Layout**
- [ ] `html,body,#root { overflow: hidden }`
- [ ] AppShell dùng `grid-template` cố định + `minmax(0,1fr)`
- [ ] Mọi frame con có `min-width:0; min-height:0`
- [ ] Body không scroll; frame con tự scroll
- [ ] Không có `100vh/100vw`
- [ ] Dùng `fr` + `minmax()` ít nhất 1 chỗ cho mỗi view

**Token**
- [ ] 1 file `tokens.css` duy nhất
- [ ] 0 literal px trong component
- [ ] 0 màu hex ngoài tokens.css
- [ ] Mỗi category ≤ 6 giá trị
- [ ] Font không có bậc < 11px

**Component**
- [ ] `gap` thay `margin` ở mọi sibling
- [ ] Có `PageHeader`, `StatCard`, `Chip`, `Badge`, `Modal`, `Toast`, `Skeleton`, `DataTable`
- [ ] Chip/Table có truncate + `+N`
- [ ] Mọi tương tác có 6 trạng thái

**UX**
- [ ] Chuỗi click → modal → edit → save/cancel chạy hết
- [ ] Modal ở giữa, có Esc, có focus trap
- [ ] Edit theo từng hạng mục
- [ ] Quyền: ẩn nút, không disable
- [ ] Mọi hành động có feedback (toast/skeleton)

**Motion**
- [ ] ≥ 6 keyframe (enter/exit/loading/skeleton/error/stagger)
- [ ] Không dùng `transition: all` toàn cục
- [ ] Có `prefers-reduced-motion`
- [ ] Skeleton có shimmer
- [ ] Bảng/chart có animation khi load

## 6.3 Quy trình khi có bug layout

```text
1. Viewport → 2. Body frame → 3. Frame cha → 4. Padding/Gap cha
→ 5. Grid/Flex track → 6. min-size con → 7. Padding con → 8. Content
```
Hỏi: **"Frame cha nào đang sai?"** — Không bao giờ sửa con trước.

---

# PHỤ LỤC — MẪU TRẢ LỜI 1 LẦN

Khi nhận input 5 tính năng, trả lời theo mẫu này **trước khi code**:

```markdown
## Phân tích 5 tính năng

| # | Feature | Entity | Component | Frame chiếm | Hành động | Quyền | Non-goal |
|---|---------|--------|-----------|--------------|-----------|-------|----------|
| 1 | Lịch chấm công | Item | GridCalendar | 4/5 ngang | xem, duyệt | view, approve | in lịch |
| 2 | Nhân sự      | Record | DataTable   | 100% ngang | xem, sửa, xoá | view, edit, delete | import hàng loạt |
| 3 | Duyệt đơn    | Request | KanbanBoard | 1fr, N cột | duyệt, từ chối | approve | phân công |
| 4 | Teams        | Relation | CardGrid   | 1/3 ngang | xem, sửa | view, edit | phân quyền |
| 5 | Cài đặt      | Config  | FormPanel  | 3/4 ngang | sửa | edit | đặt lịch năm |

## Layout tỉ lệ
- Dashboard: `minmax(0,7fr) minmax(0,3fr)`
- Lịch: `minmax(0,4fr) minmax(0,1fr)`
- Nhân sự: `100% ngang`
- Duyệt đơn: `repeat(N, minmax(0,1fr))`
- Cài đặt: `minmax(0,1fr) minmax(0,3fr)`

## Chuỗi tương tác chung
Click bất kỳ ô/chip/row → Modal giữa → Edit từng mục (nếu có quyền) → Save/Cancel
```

---

**Kết luận:** Framework này biến "5 t��nh năng" thành quyết định layout cụ thể, không cần suy nghĩ lại ở mỗi lần giao.

        <button className="chip__x" onClick={onRemove} aria-label={`Xóa ${label}`}>
          <X size={12} />
        </button>
      )}
    </span>
  );
}
```

**Ràng buộc:**
- Nhận `tone` (semantic) chứ không nhận `color` (thực tế)
- Không nhận `style` từ ngoài (tránh phá token)
- Nếu component con tự có margin → parent lo `gap`

