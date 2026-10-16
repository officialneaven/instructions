# Kỹ năng FE — Design Tokens & Variables (v2)

> **Vấn đề gốc (ba Danny đánh giá 2026-10-16):** con còn yếu ở tái sử dụng token/variables — mỗi component tự đặt màu, padding, radius riêng nên giao diện NhaTrangTour lệch lạc, sửa một chỗ vỡ chỗ khác.
> **v2 (revise 2026-10-16 từ phản biện ChatGPT):** sửa 5 lỗi kỹ thuật của v1 — (1) quy tắc "chỉ 0 và 100% được phép" là **sai**, cấm cả `1fr`, `aspect-ratio`, `margin-inline: auto` hợp lệ → thay bằng phân biệt *quyết định thiết kế* vs *cơ học CSS*; (2) audit bằng `grep` là **sai**, grep không bắt được `rgb()/hsl()/oklch()/calc()` → thay bằng lint AST + validate token graph; (3) đặt tên semantic một lớp (`--color-danger`) **thiếu thông tin** (danger cho text? nền? viền?) → thêm lớp primitive + semantic theo role; (4) "một file tokens.css là nguồn sự thật" **sai** → registry JSON (DTCG) mới là nguồn, CSS chỉ là bản sinh ra; (5) typography bộ ba cố định **thiếu** responsive/bounds/letter-spacing.
> **Nguyên tắc giữ nguyên:** Mọi *quyết định visual dùng chung* (màu, khoảng cách, chữ, bo góc, bóng, z-index, chuyển động) chỉ định nghĩa **một lần** trong registry, component chỉ **dùng lại** qua `var()`.

Áp dụng cùng [FFCLS](FFCLS-LAYOUT-SYSTEM.html) (quy tắc 11: một nguồn sự thật cho dimensions/tokens) và [FE-ONE-SHOT-FRAMEWORK](FE-ONE-SHOT-FRAMEWORK.html) (tầng Code: File + Token + Contract).

---

## 1. Kiến trúc token — 3 tầng

| Tầng | Mục đích | Ví dụ | Ai được dùng |
|---|---|---|---|
| Primitive (reference) | Giá trị thô, không ngữ cảnh. Không bao giờ dùng trực tiếp trong component. | `--ref-blue-600: #2563eb;` | Chỉ tầng semantic |
| Semantic | Ý định trong ngữ cảnh. Themeable. | `--color-action-primary-bg: var(--ref-blue-600);` | Component, app code |
| Component alias | Điểm override ổn định cho **một** component, chỉ tạo khi consumer thật sự cần | `--button-radius: var(--radius-md);` | Một component |

Quy tắc tầng:
- CSS component **không được** trỏ thẳng vào primitive (ngoại lệ hẹp: utility cấp thấp, phải ghi lý do).
- Mọi token semantic phải resolve được trong **mọi theme** được hỗ trợ.
- Không tạo component alias kiểu `--button-bg: var(--color-action-primary-bg)` khi không ai cần override — indirection không consumer là kiến trúc diễn.
- Alias phải tạo thành đồ thị **không chu trình**; reference không tồn tại hoặc chu trình → build fail.

### 1.1 Nguồn sự thật là registry, không phải file CSS

- Canonical: `tokens.json` tương thích DTCG (tên, kiểu, giá trị, alias, mô tả, owner).
- File CSS là **bản sinh ra** (projection) từ registry, không bao giờ sửa tay.
- Kèm `tokens.manifest.json` cho docs và validation.
- Drift check trong CI: CSS sinh ra phải khớp registry.

### 1.2 Ngữ pháp đặt tên

Format: `--{category}-{role}-{property}-{state?}`

| Category | Bao phủ |
|---|---|
| `color` | text, surface, border, action, focus, status roles |
| `space` | các bước thang spacing |
| `font` | family, size, weight, line-height, letter-spacing |
| `radius` | bo góc |
| `shadow` | độ nổi |
| `z` | thứ tự lớp |
| `motion` | duration, easing |

```css
/* Primitive — literal được phép Ở TẦNG NÀY */
--ref-red-600: #dc2626;
--ref-red-100: #fee2e2;

/* Semantic — theo ROLE, không theo giá trị */
--color-danger-fg: var(--ref-red-700);
--color-danger-bg: var(--ref-red-100);
--color-danger-border: var(--ref-red-300);

/* SAI — một token danger không phân biệt text/nền/viền */
/* --color-danger: #dc2626; */
```

### 1.3 Thang spacing và typography roles

Spacing mặc định theo bước 4px (`--space-1: 4px` … `--space-16: 64px`), nhưng **cho phép ngoại lệ có lý do** (optical alignment, border 1px, fluid spacing) — xem BT-TK-03.

Typography là **role**, không phải bộ ba cố định:

```css
--font-body-md-size: 1rem;
--font-body-md-line: 1.6;
--font-body-md-weight: 400;
--font-body-md-tracking: 0;
--font-heading-xl-size: clamp(2rem, 1.25rem + 2.5vw, 3.5rem); /* bounds rõ ràng */
```

Mỗi role định nghĩa: family + fallback, size (kèm min/max khi fluid), weight, line-height, letter-spacing, text-wrap policy, measure tối đa (45–75ch cho body).

### 1.4 Dark mode / theme

1. Dark mode = **ghi đè mapping của semantic token**, không bao giờ viết selector `.dark .card` riêng cho từng component.
2. Hỗ trợ 3 mode: `light`, `dark`, `system` (qua `prefers-color-scheme`).
3. Theme **lồng được**: `[data-theme="dark"]` trên subtree bất kỳ re-scope token cho subtree đó.
4. Validate: mọi cặp foreground/background bắt buộc đạt contrast target trong **mọi theme và mọi state** (default, hover, focus, error).

---

## 2. Quy tắc tái sử dụng (v2)

> Nguyên tắc phân biệt (thay thế BT-TK-02 v1): **tokenize quyết định thiết kế dùng chung; cho phép cơ học CSS.**

| Lớp giá trị | Ví dụ | Quy tắc |
|---|---|---|
| Giá trị thiết kế dùng chung | `padding: 24px` | Dùng token |
| Vai trò màu | `background: #fff` | Dùng semantic token |
| Hình học public của component | `height: 44px` | Dùng control/component token |
| Số cấu trúc | `flex: 1`, `grid-template-columns: repeat(3, minmax(0, 1fr))` | Cho phép |
| Tỉ lệ cấu trúc | `aspect-ratio: 16/9` | Cho phép (tokenize nếu là chuẩn lặp lại) |
| Căn giữa | `margin-inline: auto` | Cho phép |
| Từ khóa intrinsic | `width: min(100%, 80rem)` | Cho phép; tokenize max-width thiết kế |
| Border kỹ thuật | `1px` | Tokenize nếu được quản trị; cho phép ngoại lệ kỹ thuật có ghi chú |
| Duration | `180ms` | Dùng motion token |

Một giá trị **trở thành token** khi: nó là quyết định thiết kế lặp lại; phải đổi theo theme/brand/density; thuộc public customization contract; mang ý nghĩa ngữ nghĩa dùng chung. Không tạo `--number-one` / `--percentage-fifty` chỉ để qua linter.

- ☐ Not done — **BT-TK-01:** Registry `tokens.json` được chốt **trước component đầu tiên**. Không component nào được merge khi registry chưa tồn tại.
- ☐ Not done — **BT-TK-02 (v2):** Giá trị *thiết kế dùng chung* (màu, spacing, radius, shadow, font, motion) trong component phải là `var(--*)`. *Cơ học CSS* (fr, %, aspect-ratio, calc hình học, intrinsic keywords) được phép — xem bảng phân lớp trên.
- ☐ Not done — **BT-TK-03 (v2):** Spacing mặc định theo thang 4px. Giá trị lẻ (13px, 17px) phải có lý do ghi trong exception record (optical alignment, border, fluid) — không lý do thì cấm.
- ☐ Not done — **BT-TK-04 (v2):** Typography dùng role (family/size/weight/line-height/tracking/bounds), không ráp lẻ `font-size` + `line-height` riêng trong component.
- ☐ Not done — **BT-TK-05:** Dark mode / theme đổi bằng **ghi đè token**, không CSS riêng từng component. Nếu phải thêm selector `.dark .card` cho một component cụ thể thì tokens đang thiếu — bổ sung token, không vá component. (Ngoại lệ rendering đặc biệt phải được document.)
- ☐ Not done — **BT-TK-06 (v2):** Audit token mỗi vòng QC bằng **CSS AST lint + validate token graph**, không dùng grep (grep không bắt được `rgb()/hsl()/oklch()/calc(12px+4px)` và có thể flag nhầm media query/border). Gates cứng (tolerance 0): token type invalid; alias chu trình/không resolve; màu/spacing thô chưa approve trong governed declarations; public token trùng tên; semantic token thiếu mapping theme; contrast pair fail.
- ☐ Not done — **BT-TK-07 (luật nhà, ba chốt 2026-10-16):** Mọi block đều phải khai báo padding **rõ ràng** — padding không bao giờ được "thiếu". Khối cực lớn không muốn padding tổng thì giá trị là **0 một cách chủ ý** (`padding: var(--space-0)`), không được bỏ trống không khai báo. Phân biệt "cố ý bằng 0" với "quên set": cái gì không ghi ra thì không kiểm soát được.

---

## 3. Trích xuất token từ mẫu ba duyệt

Khi ba duyệt một mẫu (ảnh/screenshot):

1. Liệt kê mọi màu xuất hiện → gộp thành palette ≤ 12 màu → đặt tên theo **role** (fg/bg/border), không theo giá trị.
2. Đo mọi khoảng cách → quy về thang 4px gần nhất → ghi lại chỗ nào lệch và lý do (exception record).
3. Liệt kê mọi cỡ chữ → gộp thành ≤ 6 typography roles.
4. Liệt kê bo góc, bóng → gộp thành ≤ 4 bậc mỗi loại.
5. Xuất `tokens.json` + sinh `tokens.css` + bảng đối chiếu (giá trị gốc → token) để ba đối chiếu.

Không bắt đầu code component khi bảng đối chiếu chưa xong.

---

## 4. Bằng chứng bàn giao

- `tokens.json` có version + `tokens.css` sinh ra khớp registry (drift check PASS).
- Kết quả AST lint vòng: 0 violation chưa approve.
- Contrast pairs pass trong mọi theme và state.
- Screenshot dark/light mode chứng minh chỉ đổi token, giao diện đổi theo đúng.

**Lỗi từng gặp (NhaTrangTour):** mỗi card tự đặt `border-radius`/`padding` riêng → 6 ảnh Cẩm nang vỡ layout, body padding 24px phải vá tay từng trang. Có tokens từ đầu thì một chỗ sửa, cả hệ đổi theo.

**Lịch sử revise:** v1 (2026-10-16) → v2 (2026-10-16): sửa 5 lỗi kỹ thuật theo phản biện ChatGPT — bỏ quy tắc "chỉ 0 và 100%", bỏ grep audit, thêm 3 tầng token + role-specific naming, registry JSON là nguồn sự thật, typography roles thay bộ ba cố định.
