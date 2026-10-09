# FE ONE-SHOT FRAMEWORK
### Hệ thống quyết định: Nội dung gì → Thiết kế gì → Làm thế nào

**Phiên bản:** 1.1

**Mục tiêu:** Từ đầu vào về tính năng → làm rõ nhu cầu, chọn thông tin và hiện thực giao diện theo đặc tả đã chốt. Bộ **5 tính năng** bên dưới là ví dụ, không phải số lượng hoặc phạm vi bắt buộc.

**Nguồn quyết định:** Dùng [kế hoạch thông tin lấy người dùng làm trung tâm](../../BA/skills/MAU-KE-HOACH-THONG-TIN.html), điền trong `docs/plan/BAData/roundXX.md`. FE dẫn `NEED-ID`/`INFO-ID` từ cùng phiên bản BAData khi chọn vị trí, hình thức/media, component và bằng chứng; không tạo inventory yêu cầu thứ hai. Các quota, tỉ lệ và bố cục mẫu trong tài liệu này là gợi ý theo bối cảnh, không ghi đè thông tin bắt buộc hoặc acceptance đã chốt. Quyền, hợp đồng dữ liệu và accessibility vẫn phải đạt yêu cầu áp dụng.

| Tầng | Câu hỏi | Output |
|---|---|---|
| **BA** | Ai cần làm gì, cần biết gì? | Kế hoạch nhu cầu/thông tin tại BAData + Ma trận quyền |
| **UX** | Hiểu, quyết định và hành động thế nào? | Tác vụ + Chuỗi tương tác + Acceptance |
| **UI** | Trình bày thế nào để hỗ trợ tác vụ? | Vị trí + Hình thức/media + Component + Frame layout |
| **Code** | Hiện thực ra sao? | File + Token + Contract |

**Thứ tự chốt:** đầu vào → người dùng/tác vụ → thông tin và điều kiện cần → tương tác/cách trình bày → Code. UI và UX có thể lặp để kiểm chứng lựa chọn; không chốt component/layout chỉ từ tên feature hoặc schema. Trước triển khai phần phụ thuộc, BA/FE/QC chốt kế hoạch và acceptance tại G1 theo [chu trình chung](../../../../framework/CHU-TRINH-XAY-DUNG.html); phần độc lập vẫn tiếp tục. Đây là bước chốt hợp đồng trong phạm vi đã giao, không thêm lần xin phép người dùng.

---

# PART 1 — BA: NỘI DUNG GÌ

## 1.1 Input contract

Tên tính năng là **điểm xuất phát**, chưa đủ để suy ra nhu cầu hoặc giao diện chắc chắn cần. Đối chiếu đầu vào, vai trò, tác vụ, hậu quả thiếu thông tin và dữ liệu/API thật trong kế hoạch BAData; không cần chọn trước màu sắc, layout hay thư viện.

```yaml
input:
  - feature_1: "Lịch chấm công"
  - feature_2: "Quản lý nhân sự"
  - feature_3: "Duyệt đơn nghỉ phép"
  - feature_4: "Teams"
  - feature_5: "Cài đặt"
```

## 1.2 Bước BA-1: Làm rõ nội dung — mỗi feature trả lời 6 câu

Với **TỪNG** feature, dẫn nhu cầu/tác vụ đã chốt trước khi liệt kê dữ liệu. Khi chưa rõ, ghi `UNKNOWN`, giả thuyết, owner và cách nghiên cứu/xác minh trong BAData; không tự coi là non-goal. Thiếu đầu vào thiết yếu thì ghi blocker cho phần phụ thuộc, tiếp tục phần độc lập. Non-goal là quyết định phạm vi có lý do đã chốt.

```yaml
feature: "Lịch chấm công"
need_id: "NEED-01"   # dẫn bảng nhu cầu BAData, không suy ra từ tên feature
1_thuc_the:  "Xem lịch theo ngày, thấy ai đi muộn/nghỉ/vắng"
2_du_lieu:   ["ngày", "nhân viên", "trạng thái", "giờ check-in"]
3_quan_he:   "ngày 1-n nhân viên; nhân viên 1-1 nhân sự"
4_hanh_dong: ["xem", "duyệt/từ chối", "sửa"]
5_ai_dc:     ["quản trị", "nhân viên"]
6_khong_lam: ["in lịch", "gửi email"]      # non-goal
```

## 1.3 Bước BA-2: Chuẩn hoá thành Entity

Sáu dạng dưới đây giúp nhận diện dữ liệu sau khi đã xác định tác vụ. Chọn hoặc bổ sung dạng theo hợp đồng BAData/Data/BE; không ép nhu cầu vào taxonomy hoặc dùng entity để tự quyết định thông tin cần hiển thị.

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

Inventory FE là dẫn chiếu triển khai của bảng thông tin BAData. Với mỗi `INFO-ID`, ghi `NEED-ID`, phân loại bắt buộc/có điều kiện/có thể hữu ích, điều kiện áp dụng và mức chắc chắn theo bản đã chốt; không tự nâng giả thuyết thành yêu cầu. Kiểm tra nguồn, định nghĩa, quyền và trạng thái dữ liệu thật trước khi chọn biểu diễn.

```yaml
inventory:
  - id: kpi_nhan_su
    info_id: "INFO-01"
    need_id: "NEED-01"
    type: Aggregate
    primary:   "Tổng nhân sự"                     # chữ lớn nhất
    secondary: ["tăng/giảm %", "so với tháng trước"]  # ví dụ khi so sánh này phục vụ tác vụ
    action:    "click → mở danh sách"
    ssot: true
```

## 1.6 Mẫu compaction — không thay thế SSOT nhu cầu

> **Gợi ý cho card tóm tắt:** 1 nội dung chính + khoảng 2 dòng phụ + đường tới chi tiết khi tác vụ cần. Nội dung quyết định/điều kiện thiết yếu phải xuất hiện trước hành động liên quan; không cắt bỏ chỉ để vừa card.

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
- Nếu card quá tải, cân nhắc nhóm, bảng, chi tiết hoặc component phù hợp. Không tự tách thành nhiều card chỉ vì vượt hai dòng; ghi lý do và acceptance trong kế hoạch trình bày.

## 1.7 Bước BA-5: Non-goal

Ghi các non-goal đã chốt trong BAData và lý do loại khỏi phạm vi; không đặt quota ba mục hoặc dùng non-goal để che điểm chưa xác minh.



---

# PART 2 — UI: NÊN THIẾT KẾ GÌ

## 2.1 Bảng gợi ý — Tác vụ + dữ liệu → Component

Chọn theo `NEED-ID`/`INFO-ID`, tác vụ đọc/so sánh/tra cứu/hành động, số lượng và dữ liệu thực tế. Bảng chỉ gợi ý; lựa chọn khác cần lý do và acceptance, không cần xin phép mới nếu trong thẩm quyền đã giao. Ưu tiên component/pattern SSOT phù hợp; không nhân bản chi tiết giao diện cùng ý nghĩa/hành vi.

| Entity / Dạng dữ liệu | Component có thể phù hợp | Frame gợi ý | Điều kiện lựa chọn |
|---|---|---|---|
| **Aggregate đơn lẻ** | StatCard | Theo ưu tiên | Cần nhận biết một số cùng kỳ đo/định nghĩa |
| **Aggregate nhiều chiều** | ChartCard hoặc bảng | Theo tác vụ | Chart để thấy quan hệ/xu hướng; bảng để tra cứu số chính xác |
| **Time-slot** | GridCalendar, agenda hoặc bảng | Vùng chính khi cần | Cần đọc phân bố thời gian, lịch hoặc danh sách việc |
| **Record nhiều, cột cố định** | DataTable | Đủ bề ngang | Cần so sánh/tra cứu thuộc tính giữa bản ghi |
| **Record ít, giàu text/ảnh** | CardGrid | Theo nhận diện | Ảnh hoặc tóm tắt hỗ trợ lựa chọn; ít dòng không tự bắt buộc grid |
| **Relation** (tag, team, kỹ năng) | Chip hoặc text/link | intrinsic | Chọn/lọc/điều hướng hoặc chỉ đọc quan hệ |
| **Trạng thái đơn lẻ** | Badge cùng nhãn chữ | intrinsic | Cần nhận biết trạng thái, không chỉ dựa màu |
| **Việc chờ duyệt** | Queue/table hoặc KanbanBoard | Vùng chính | Queue để xử lý/so sánh; Kanban khi giai đoạn workflow là trọng tâm |
| **Cấu hình** | FormPanel hoặc form phù hợp | Theo độ dài | Cần chỉnh sửa và hiểu tác động |
| **Chi tiết 1 record** | Modal, drawer hoặc trang riêng | Theo nội dung/viewport | Giữ ngữ cảnh, đọc sâu, chia sẻ URL hoặc thao tác dài |
| **Nội dài/thiết yếu** | Nội dung tại chỗ hoặc trang/panel chi tiết | Theo tác vụ | Không giấu thông tin thiết yếu trong tooltip; bảo đảm truy cập bằng bàn phím |

Chọn text, ảnh, slide, video, audio hoặc công cụ tương tác theo giá trị cho tác vụ trong kế hoạch BAData; không thêm media chỉ vì có asset. Nếu dùng, phải có nguồn/quyền và cách truy cập phù hợp (ví dụ text thay thế, caption/transcript khi áp dụng); thông tin thiết yếu có đường truy cập tương đương. KPI/chart/Top-N chỉ thêm khi trả lời câu hỏi đã chốt, có định nghĩa, kỳ đo, thứ tự/xếp hạng và đường tới dữ liệu liên quan khi cần.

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

**Kết quả cần chốt:** lựa chọn trình bày dẫn nhu cầu/thông tin, dữ liệu/quyền, lý do và acceptance tại BAData; ví dụ trên không tự cấp nhu cầu cho màn hình khác.

## 2.3 Layout frame system — dàn giáo cố định

### Nguyên tắc cốt lõi

> **Mẫu app-shell với nhiều vùng làm việc:** body không scroll, frame con sở hữu scroll. Chỉ áp dụng khi phù hợp tác vụ/viewport; trang dịch vụ hoặc nội dung dài có thể dùng document scroll. Chốt scroll ownership trong kế hoạch, tránh vùng không truy cập được và bảo đảm bàn phím/focus.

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

Các tỉ lệ dưới đây minh họa app-shell trong ví dụ MVP. Chọn vùng chính, số tầng và kích thước theo kế hoạch thông tin BAData; màn hình không cần dashboard/KPI thì không thêm chúng để vừa mẫu. Kiểm chứng với dữ liệu/viewport thật và ghi lý do khi dùng tỉ lệ khác.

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

## 3.1 Mẫu chuỗi tương tác (Click chéo tham chiếu)

Mẫu dưới đây dùng khi xem/sửa chi tiết ngắn tại chỗ. Hành trình thực tế và nơi mở chi tiết phải được chốt theo tác vụ trong BAData; không buộc mọi row/card mở modal. Chọn trang riêng hoặc pattern khác khi cần đọc sâu, URL chia sẻ hoặc thao tác dài, giữ focus và trạng thái đúng.

```text
BƯỚC 1  Kích hoạt đơn vị có hành động xem chi tiết (cell / chip / row / stat)
   ↓
BƯỚC 2  Mở modal theo pattern đã chọn trong mẫu này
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

**Điều kiện của mẫu này:**
- Modal dùng kích thước/scroll phù hợp viewport; không làm nội dung hoặc thao tác thiết yếu mất khả năng truy cập
- Chọn sửa từng hạng mục hoặc form liên quan theo tác vụ và tính toàn vẹn dữ liệu
- Save/Cancel dễ tìm khi đang edit; không mất dữ liệu vô lý khi chuyển/đóng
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

Các đích mở dưới đây minh họa mẫu modal; thay bằng đích đã chốt trong kế hoạch. Không biến nội dung chỉ đọc thành pointer nếu không có hành động.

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

- ☐ Not done - Hover mọi element tương tác có phản hồi ≤120ms
- ☐ Not done - Modal có vào/ra, không xuất hiện đột ngột
- ☐ Not done - Toast trượt vào, không hiện cứng
- ☐ Not done - Chip thêm/xoá có animation
- ☐ Not done - Bảng có stagger khi load (6 dòng đầu)
- ☐ Not done - Chart có animation khi render data
- ☐ Not done - Dropdown/tooltip có fade
- ☐ Not done - Skeleton có shimmer, không phải block xám tĩnh
- ☐ Not done - Số liệu thay đổi có `count-in`
- ☐ Not done - Lỗi form có `shake`
- ☐ Not done - Focus ring chuyển động mượt
- ☐ Not done - Có `prefers-reduced-motion`



---

# PART 5 — CODE: HIỆN THỰC RA SAO

## 5.1 Cấu trúc thư mục bắt buộc

```text
src/
├── styles/
│   ├── tokens.css        ← SSOT: màu, space, radius, motion, font, z
│   ├── base.css          ← reset + scroll ownership theo loại màn + reduced-motion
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

Ví dụ CSS cho app-shell đã chọn document không scroll; trang dùng document scroll điều chỉnh ownership theo mục 2.3, vẫn giữ reset, focus và reduced-motion áp dụng.

```css
*, *::before, *::after { box-sizing: border-box; }
html, body, #root { height: 100%; margin: 0; overflow: hidden; }
body { font-family: var(--font-ui); -webkit-font-smoothing: antialiased; }

@media (prefers-reduced-motion: reduce) {
  *,*::before,*::after{ animation-duration:.01ms !important; transition-duration:.01ms !important; }
}
```

## 5.4 Workflow Code — 10 bước bắt buộc

Chỉ bắt đầu phần phụ thuộc khi kế hoạch thông tin/trình bày và hợp đồng tương ứng đã chốt tại G1. Số component/pattern/view dưới đây là ví dụ triển khai, không phải quota thêm nội dung hoặc code thừa.

| # | Bước | Output | Điều kiện qua |
|---|---|---|---|
| 1 | Dẫn kế hoạch BAData, viết `schema.js` | `NEED-ID`/`INFO-ID` + entity + field + quyền | Không tự thêm/bỏ thông tin; dữ liệu/điều kiện/quyền đã chốt |
| 2 | Viết `tokens.css` | Toàn bộ giá trị | Không literal px trong component |
| 3 | Viết shell phù hợp | Dàn giáo/scroll ownership | Nội dung và hành động truy cập được ở viewport mục tiêu |
| 4 | Dùng/viết primitives | Component nền cần cho tác vụ | Dùng SSOT, mỗi cái có contract rõ |
| 5 | Dùng/viết patterns | Pattern phù hợp | Dùng SSOT, layout không tràn/mất nội dung |
| 6 | Viết feature view | View trong phạm vi | Theo kế hoạch `NEED-ID`/`INFO-ID`, không ép số tầng |
| 7 | Gắn interaction | Hành trình đã chốt | Tác vụ và tình huống lỗi/quyền chạy hết |
| 8 | Gắn motion | Keyframe theo bảng 4.4 | Có `prefers-reduced-motion` |
| 9 | Gắn a11y | role, aria, focus | Tab đi hết được |
| 10 | Chạy audit | Báo cáo 5 mục + đối chiếu kế hoạch thông tin | Acceptance áp dụng đạt; không nhận quota mẫu là bằng chứng nhu cầu |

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
**Pass:** scroll ownership đúng loại màn đã chốt; với app-shell theo mục 2.3, vùng scroll nằm trong frame có `flex:1; min-height:0` và body không scroll. Với document scroll, nội dung/hành động vẫn truy cập được bằng bàn phím và không bị cắt.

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

Chọn checklist theo kế hoạch BAData; mục riêng của mẫu app-shell/modal hoặc quota minh họa ghi phạm vi áp dụng. Chỉ PASS theo acceptance/bằng chứng thật; không bỏ thông tin bắt buộc để đạt số lượng trong mẫu.

**Thông tin và tác vụ**
- ☐ Not done - Các vị trí/hình thức/media/component dẫn `NEED-ID`/`INFO-ID` và phiên bản BAData
- ☐ Not done - Thông tin bắt buộc/có điều kiện có thể tìm, hiểu và dùng trước hành động liên quan; điều kiện và quyền đúng
- ☐ Not done - Giả thuyết hữu ích/UNKNOWN có owner và cách kiểm chứng; không tự thành yêu cầu hoặc non-goal
- ☐ Not done - KPI/chart/Top-N/media có lý do theo tác vụ, nguồn dữ liệu thật và acceptance; không thêm chỉ vì mẫu có
- ☐ Not done - Components/patterns/tokens dùng SSOT; lựa chọn khác có lý do, contract và kiểm chứng

**Frame & Layout**
- ☐ Not done - Scroll ownership đúng loại màn (app-shell mục 2.3 dùng `overflow: hidden` ở body)
- ☐ Not done - AppShell dùng `grid-template` cố định + `minmax(0,1fr)`
- ☐ Not done - Mọi frame con có `min-width:0; min-height:0`
- ☐ Not done - Nội dung/hành động truy cập được trong scroll owner đã chọn
- ☐ Not done - Không có `100vh/100vw`
- ☐ Not done - Dùng `fr` + `minmax()` ít nhất 1 chỗ cho mỗi view

**Token**
- ☐ Not done - 1 file `tokens.css` duy nhất
- ☐ Not done - 0 literal px trong component
- ☐ Not done - 0 màu hex ngoài tokens.css
- ☐ Not done - Mỗi category ≤ 6 giá trị
- ☐ Not done - Font không có bậc < 11px

**Component**
- ☐ Not done - `gap` thay `margin` ở mọi sibling
- ☐ Not done - Dùng components SSOT phù hợp; không bắt thêm `StatCard`/`Modal`/`DataTable` nếu tác vụ không cần
- ☐ Not done - Chip/Table có truncate + `+N`
- ☐ Not done - Mọi tương tác có 6 trạng thái

**UX**
- ☐ Not done - Hành trình xem/sửa/hoàn tất đã chốt chạy hết (mẫu modal chỉ khi phù hợp)
- ☐ Not done - Nếu dùng modal: có tên truy cập, Esc, focus trap và trả focus về trigger
- ☐ Not done - Edit theo từng hạng mục
- ☐ Not done - Quyền: ẩn nút, không disable
- ☐ Not done - Mọi hành động có feedback (toast/skeleton)

**Motion**
- ☐ Not done - ≥ 6 keyframe (enter/exit/loading/skeleton/error/stagger)
- ☐ Not done - Không dùng `transition: all` toàn cục
- ☐ Not done - Có `prefers-reduced-motion`
- ☐ Not done - Skeleton có shimmer
- ☐ Not done - Bảng/chart có animation khi load

## 6.3 Quy trình khi có bug layout

```text
1. Viewport → 2. Body frame → 3. Frame cha → 4. Padding/Gap cha
→ 5. Grid/Flex track → 6. min-size con → 7. Padding con → 8. Content
```
Hỏi: **"Frame cha nào đang sai?"** — Không bao giờ sửa con trước.

---

# PHỤ LỤC — MẪU TRẢ LỜI 1 LẦN

Trước khi code, dẫn **ba bảng liên kết tại [kế hoạch thông tin BA](../../BA/skills/MAU-KE-HOACH-THONG-TIN.html)** trong BAData: nhu cầu; thông tin và điều kiện/mức chắc chắn; cách trình bày và nghiệm thu. Bảng bên dưới chỉ là dẫn chiếu triển khai cho ví dụ năm feature; không thay bảng BAData, không tự áp layout hay non-goal từ tên feature.

```markdown
## Dẫn kế hoạch BAData và phân tích các tính năng trong phạm vi

Phiên bản BAData: ... · NEED-ID/INFO-ID liên quan: ... · UNKNOWN/blocker/owner: ...
Vị trí, media/component và acceptance: dẫn hàng đã chốt của kế hoạch BAData; dữ liệu/API/quyền: dẫn contract tương ứng.

| # | Feature | Entity | Component | Frame chiếm | Hành động | Quyền | Non-goal |
|---|---------|--------|-----------|--------------|-----------|-------|----------|
| 1 | Lịch chấm công | Item | GridCalendar | 4/5 ngang | xem, duyệt | view, approve | in lịch |
| 2 | Nhân sự      | Record | DataTable   | 100% ngang | xem, sửa, xoá | view, edit, delete | import hàng loạt |
| 3 | Duyệt đơn    | Request | KanbanBoard | 1fr, N cột | duyệt, từ chối | approve | phân công |
| 4 | Teams        | Relation | CardGrid   | 1/3 ngang | xem, sửa | view, edit | phân quyền |
| 5 | Cài đặt      | Config  | FormPanel  | 3/4 ngang | sửa | edit | đặt lịch năm |

## Layout tỉ lệ — ví dụ theo tác vụ đã chốt
- Dashboard: `minmax(0,7fr) minmax(0,3fr)`
- Lịch: `minmax(0,4fr) minmax(0,1fr)`
- Nhân sự: `100% ngang`
- Duyệt đơn: `repeat(N, minmax(0,1fr))`
- Cài đặt: `minmax(0,1fr) minmax(0,3fr)`

## Chuỗi tương tác — ví dụ khi phù hợp
Kích hoạt chi tiết → đích modal/trang/panel đã chọn → sửa theo tác vụ (nếu có quyền) → Save/Cancel + feedback + giữ/trả focus
```

---

Framework này hỗ trợ hiện thực lựa chọn đã chốt từ nhu cầu người dùng và dữ liệu thật. Mỗi lần đầu vào, tác vụ hoặc điều kiện thay đổi phải đối chiếu kế hoạch BAData; mẫu không tự quyết định layout hoặc thay nghiệm thu.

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
