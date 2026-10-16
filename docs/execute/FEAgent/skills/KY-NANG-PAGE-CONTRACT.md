# Kỹ năng FE — Page Contract (template trang + layout primitives)

> **Vấn đề gốc (distill từ ChatGPT 2026-10-16):** 50 trang mà mỗi trang tự invent max-width, sidebar, gutter riêng thì 5 layout primitives cũng không cứu được drift. Thiếu **hợp đồng layout**: geometry contract toàn cục, template contract theo loại trang, và quy tắc ai được override cái gì.
> **Nguyên tắc:** Trang được **lắp ráp** từ primitives và template có sẵn, không phát minh CSS layout mới. Trang nào cũng khai báo contract của nó.

Áp dụng cùng [KY-NANG-DESIGN-TOKENS](KY-NANG-DESIGN-TOKENS.html) và [KY-NANG-CAN-CHINH](KY-NANG-CAN-CHINH.html).

---

## 1. Năm layout primitives

1. **Stack** — luồng dọc; 2. **Inline** — căn ngang; 3. **Grid** — đặt 2D; 4. **Container** — chiều rộng nội dung + gutter; 5. **App Shell** — navigation + cấu trúc trang dùng chung.

Quy tắc vàng: **một chủ sở hữu cho mỗi quan hệ spacing** — parent sở hữu khoảng cách giữa các con (dùng `gap`); component sở hữu padding nội bộ.

```css
.ds-stack { display: flex; flex-direction: column; gap: var(--ds-stack-gap, var(--ds-space-4)); }
.ds-card { /* Không có external margin */ }
```

Sai kinh điển: `.card { margin-bottom: 24px; }` + `.section { gap: 20px; }` + `.card + .card { margin-top: 16px; }` — 3 khai báo tranh nhau một quan hệ không gian.

## 2. Geometry contract toàn cục

| Thuộc tính | Mặc định | Token |
|---|---|---|
| Content max-width | 1280px | `--content-max` |
| Reading max-width | 70ch | `.ds-prose` |
| Desktop sidebar | 256px | App shell |
| Header height | 64px | App shell |
| Page gutter | fluid 16–32px | Container |
| Section gap | 32px desktop / 24px compact | Stack/template |
| Card padding | 16/24px | Component size/density |
| Control height chuẩn | 40px | Component token |
| Control height dense | 32px | Density mode rõ ràng |

Không trang dashboard nào được khai báo `max-width: 1190px` ngẫu nhiên khi contract toàn cục là 1280px.

### 2.1 Density modes

`comfortable` (form, marketing, dashboard thường) vs `compact` (admin table, filter, vận hành dày). Dùng density kế thừa (`[data-density="compact"]`), không phải mỗi component một bộ variant `tiny`/`micro` riêng. Không default touch control về compact khi chưa verify target size (tối thiểu 44px theo chuẩn nhà).

## 3. Page templates — 4–6 cấu trúc cho cả hệ

Với ~50 trang, chỉ dùng ~4–6 template: Marketing, Article, Dashboard, List/detail, Form/workflow, Settings. Trang không được invent max-width/sidebar/gutter mới trừ khi chứng minh được primitives hiện có thật sự không đáp ứng.

### 3.1 Quyền sở hữu CSS theo tầng

| Tầng | Sở hữu | Không được override |
|---|---|---|
| Tokens | Quyết định thiết kế toàn cục | Markup riêng của trang |
| Layout primitives | Gap, track, alignment | Màu/semantics của component |
| Components | Padding, hình học nội bộ, state | Hình học của parent page |
| Templates | Sắp xếp vùng, nhịp trang | Cấu trúc internal của component |
| Page composition | Thứ tự nội dung, config được hỗ trợ | Giá trị token toàn cục |
| Exceptions | Khác biệt one-off đã document | Hành vi toàn cục không document |

Cấm: spacing tùy tiện trong CSS trang khi chưa có exception duyệt; `!important` để vá layout; selector chọc vào markup private của component con; negative margin như "sửa routine"; fixed height cho vùng text biến đổi; override hình học header/sidebar riêng từng trang.

Từ chối mẫu: `.customers-page .ds-button { height: 43px !important; padding: 11px 19px; }` — bypass component contract.

## 4. Responsive — chọn đúng công cụ

| Vấn đề | Công cụ đúng | Ví dụ |
|---|---|---|
| Card thích ứng theo chỗ được cấp | Container query | Card trong sidebar vs cột chính |
| Navigation toàn app đổi | Media query | Sidebar desktop → nav mobile |
| Headline scale mượt | `clamp()` | Hero heading |
| Số cột theo chỗ trống | Intrinsic CSS Grid | Gallery card |
| Giảm chuyển động | Preference media query | Tắt animation không cần thiết |

Quy tắc quyết định: phụ thuộc **viewport** → media query; phụ thuộc **chỗ được cấp cho component** → container query; giá trị **thay đổi liên tục** → fluid CSS function.

### 4.1 Container query

```css
.product-slot { container: product / inline-size; }
@container product (min-width: 32rem) {
  .ds-product-card { grid-template-columns: minmax(0, 12rem) minmax(0, 1fr); }
}
```

Lưu ý: query container phải là **ancestor** của phần tử được restyle — không query chính kích thước của card từ trong card.

### 4.2 Responsive là hợp đồng chức năng, không chỉ CSS

| Interface | Rộng | Hẹp | Cách xử lý |
|---|---|---|---|
| KPI cards | 4 cột | 2 → 1 | Reflow |
| Data table | Đủ cột | Scroll vùng riêng / record card / list→detail | Giữ dữ liệu |
| Filter toolbar | 1 hàng | Wrap / panel thu gọn | Progressive disclosure |
| Sidebar nav | Thường trực | Drawer/menu | Đổi model navigation |
| Master/detail | 2 pane | List → details | Đổi sắp xếp workflow |
| Form | 2 cột | 1 cột | Reflow |

Ba pattern hợp lệ cho table trên mobile: (A) scroll ngang trong vùng riêng (lưới tài chính); (B) record card có label (khi không cần so sánh cross-row); (C) workflow list/detail. **Cấm mặc định:** giấu 6/12 cột bằng `display: none` cho vừa màn hình — chỉ được giấu dữ liệu không thiết yếu hoặc khi đã accessible ở nơi khác (đúng luật mobile parity của ba).

Tiêu chí: cùng một task quan trọng phải **tìm được và làm xong** ở mọi độ rộng.

## 5. Page contract — mỗi route khai báo

Mỗi route/nhóm route có `page.contract.yaml` (tối giản, sinh từ code khi được — không tạo nguồn sự thật thứ hai):

```yaml
page:
  route: /customers
  template: list-detail
  container: { max: 1280px, gutter: fluid }
  async_states: [loading, empty, error, refreshing]
  performance: { lcp_budget_ms: 2500 }
  a11y_notes: "table có scroll region, keyboard đầy đủ"
```

Validator phải nối giá trị contract với implementation — file YAML đứng một mình không chứng minh gì.

## 6. Quy tắc

- ☐ Not done — **BT-PG-01:** Mọi trang dùng template đã document hoặc exception đã duyệt; không invent max-width/sidebar/gutter mới.
- ☐ Not done — **BT-PG-02:** Spacing tuân thủ quyền sở hữu tầng (mục 3.1); 0 `!important` vá layout; 0 selector chọc vào private markup.
- ☐ Not done — **BT-PG-03:** Component phụ thuộc slot dùng container query; chuyển đổi viewport dùng media query; type/spacing fluid có bounds rõ ràng.
- ☐ Not done — **BT-PG-04:** Data table khai báo chiến lược mobile rõ ràng (scroll/record-card/list-detail); không giấu dữ liệu thiết yếu bằng `display: none`.
- ☐ Not done — **BT-PG-05:** Mọi route có page contract; async states + performance budget + a11y notes được liệt kê.
- ☐ Not done — **BT-PG-06 (luật nhà, ba chốt 2026-10-16 — scroll ownership):** Trang không scroll — chỉ component bên trong được scroll.
  - Grid nội dung lớn hơn 100dvh/dvw → trang hiển thị dạng **rút gọn** + nút "Xem thêm"; click mở **popup hoặc trang mới đầy đủ**. Không đổ toàn bộ overview lên trang lớn.
  - Dạng list → **auto scroll to load more** (infinite scroll trong list container).
  - Bảng, flex, các khối nằm gọn trong 1 trang (kể cả khối wrap toàn bộ nội dung bằng đúng 1 trang) → **trang không được scroll**; chỉ cho phép scroll **bên trong** component (table, grid, flex...).
  - **Ngoại lệ (reconcile FE-01, 2026-10-16):** trang đọc tài liệu (blog / article / docs / điều khoản) dùng **document scroll bình thường** — BT-PG-06 áp cho webapp/app-like pages, không áp cho trang đọc.

## 7. Bằng chứng bàn giao

- Page contract của route + screenshot các template ở ma trận verify ([KY-NANG-CAN-CHINH](KY-NANG-CAN-CHINH.html) mục BT-CC-05).
- Test: resize không vỡ, text 200%/zoom 400% vẫn dùng được, table mobile giữ đủ dữ liệu.
- Không có CSS trang nào override geometry toàn cục chưa duyệt.

**Nguồn:** distill từ ChatGPT 2026-10-16 (prompt 2 + follow-up) — "layout contracts", "responsive transformation strategies", "page contract".
