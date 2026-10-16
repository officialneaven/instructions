# Kỹ năng FE — Component Contract (hợp đồng hành vi component)

> **Vấn đề gốc (distill từ ChatGPT 2026-10-16):** design system của mình mới chỉ là "thư viện CSS đẹp" — component trông đúng trong docs nhưng chưa ai định nghĩa nó **hành xử** thế nào: bấm Escape thì sao? focus đi đâu khi đóng dialog? Tab có kẹt trong modal không? Component không có behavior spec thì không thể gọi là xong.
> **Nguyên tắc:** Mỗi component có **4 hợp đồng**: Semantic (HTML/ARIA) — Visual (CSS/variant/state) — Behavioral (events, keyboard, focus) — Lifecycle (mount, đóng, cleanup). CSS-first không có nghĩa là CSS-only.

Áp dụng cùng [KY-NANG-DESIGN-TOKENS](KY-NANG-DESIGN-TOKENS.html) (token) và [KY-NANG-CAN-CHINH](KY-NANG-CAN-CHINH.html) (layout).

---

## 1. Bốn hợp đồng của một component

| Hợp đồng | Định nghĩa | Ví dụ (Dialog) |
|---|---|---|
| Semantic | Element HTML + ARIA role đúng | `<dialog>`, `role="dialog"` |
| Visual | CSS, variant, state | size, intent, density |
| Behavioral | Events, chuyển trạng thái, keyboard | Escape đóng, Tab kẹt trong modal |
| Lifecycle | Mount, mở, đóng, cleanup | Trả focus về nút trigger, hủy listener |

### 1.1 API component

| Bề mặt API | Hướng dẫn |
|---|---|
| Variant | Attribute `data-*` (`data-variant="primary"`, `data-size="md"`), không dùng modifier class |
| Boolean state | Attribute native / ARIA (`disabled`, `aria-pressed`) |
| Nội dung | Slot / children, không phải prop chuỗi `title`/`label` |
| Events | DOM events native; document tên custom event |
| Styling hook | Chỉ public class, token, `data-*` đã document |

```html
<button class="ds-button" data-variant="primary" data-size="md">
  Lưu thay đổi
</button>
```

### 1.2 Composition over configuration

- `Card` expose slot `header`/`body`/`footer` — không nhận prop `headerTitle`, `footerText`, `showDivider`.
- Configuration chỉ cho variant liệt kê được (tối đa ~5 kiểu hiển thị, ~3 cỡ). Composition cho cấu trúc nội dung.
- Anti-pattern: `Modal` có 14 props điều khiển layout bên trong. Nếu caller cứ phải "đánh nhau" với props thì boundary của component sai — tách nhỏ nó ra.

### 1.3 Quản lý variant

1. Một trục variant = một attribute `data-*` (`data-variant`, `data-size`, `data-density`).
2. Giới hạn ~5 kiểu hiển thị, ~3 cỡ mỗi component; nhiều hơn nghĩa là component đang làm 2 việc.
3. State (hover, focus-visible, pressed, disabled, loading) **trực giao** với variant — xử lý trong CSS, không tạo variant mới.
4. Document mọi tổ hợp variant được hỗ trợ chính thức; tổ hợp chưa test = chưa hỗ trợ.

### 1.4 Ví dụ: behavior spec của Dialog

| Event | Hành vi bắt buộc |
|---|---|
| Mở | Gọi `showModal()`; native top-layer áp dụng |
| Focus ban đầu | Đặt focus vào phần tử hợp lý theo chiến lược rõ ràng |
| Tab / Shift+Tab | Focus ở yên trong modal |
| Escape | Đóng, trừ khi cancellation bị chặn một cách có chủ ý và accessible |
| Nút đóng | Đóng + emit lý do đóng nếu cần |
| Dismiss | Trả focus về trigger hoặc điểm đến hợp lý |
| Unmount | Gỡ listener, khôi phục state đã sửa |

Test behavior dạng **invariant assertions**: trigger mở được dialog; dialog có accessible name; focus di chuyển đúng; Tab không thoát modal; Escape theo policy; đóng thì focus được trả về; nội dung dài vẫn scroll/đóng được ở màn hẹp; listener được cleanup khi gỡ.

Anti-pattern: component qua automated accessibility scanner → team đánh dấu "keyboard xong". Static analysis không validate được bug tương tác theo thời gian.

### 1.5 Loading, disabled, readonly là 3 thứ khác nhau

- `disabled` = action không khả dụng; nút disabled native rời khỏi thứ tự Tab.
- `aria-disabled="true"` chỉ **thông báo** không khả dụng, không chặn activation — phải tự implement suppression (nguy hiểm với payment: double transaction).
- `aria-busy="true"` thông báo đang cập nhật, không chặn trùng lặp.
- Nút loading: giữ accessible name, chặn submit trùng, định nghĩa focus retention/cancellability.

---

## 2. Quy tắc

- ☐ Not done — **BT-CP-01:** Mọi component interactive đều có behavior spec (states, keyboard map, focus strategy, events, lifecycle) trước khi code.
- ☐ Not done — **BT-CP-02:** Variant dùng `data-*` attribute; tối đa ~5 kiểu hiển thị / ~3 cỡ; state trực giao với variant.
- ☐ Not done — **BT-CP-03:** Composition cho cấu trúc nội dung (slot), configuration chỉ cho variant liệt kê được.
- ☐ Not done — **BT-CP-04:** Keyboard contract được test tay: Tab/Shift+Tab/Enter/Space/arrows/Escape đúng spec.
- ☐ Not done — **BT-CP-05:** Component chịu được text dài, nội dung rỗng, viewport hẹp.
- ☐ Not done — **BT-CP-06:** Public API có document; internal selector đánh dấu private, docs không hướng dẫn selector phụ thuộc cấu trúc internal.
- ☐ Not done — **BT-CP-07 (luật nhà, ba chốt 2026-10-16):** Mọi block HTML đều phải có **id hoặc class name** để sau này dễ tham chiếu (debug, test, analytics, deep-link) — không để element "vô danh" trôi nổi. Format class: `block_subblock_components` — ví dụ `header_nav_link`, `card_body_price`, `hero_banner_cta`, `booking_form_submit`. Id cho landmark duy nhất mỗi trang (`#main-booking-form`); class cho pattern lặp lại. **Ưu tiên semantic HTML trước** (`<nav>`, `<main>`, `<button>`) — id/class là để tham chiếu, không thay thế ngữ nghĩa (reconcile FE-06, 2026-10-16).
- ☐ Not done — **BT-CP-08 (luật nhà, ba chốt 2026-10-16 — con trải hết parent, không vượt):** Component con phải stretch hết chiều ngang parent, không được vượt quá parent. Text quá dài → wrap tối đa theo chiều ngang/dọc đã định; user quy định chiều cao tối thiểu (ví dụ 2 lines) → truncate đúng số lines đó (`line-clamp`), không để text đẩy vỡ kích thước khối cha. Mọi case vượt (text dài, số lớn, nội dung rỗng) phải được **dự đoán trước** và có cách xử lý đã định. **Thông tin quyết định (giá, tên, CTA, trạng thái) không bao giờ bị truncate** — truncate/`line-clamp` chỉ áp cho text mô tả phụ (reconcile FE-02, 2026-10-16).
- ☐ Not done — **BT-CP-09 (luật nhà, ba chốt 2026-10-16 — skeleton wireframe trước):** Luôn tạo **skeleton wireframe lý tưởng** trước (kích thước, vị trí các khối), sau đó lắp thông tin vào — **cấm phá vỡ kích thước** đã định. Khối con tự bóp nhỏ (`flex-shrink`, `min-width: 0`) hoặc cắt (truncate, ellipsis) để vừa khối cha, đồng thời phải dãn ra cho hết chiều cao/chiều dài được cấp (stretch, không để khoảng trống thừa). Skeleton phải khớp hình học nội dung thật (xem [KY-NANG-ASYNC-STATES](KY-NANG-ASYNC-STATES.html)).
- ☐ Not done — **BT-CP-10 (luật nhà, ba chốt 2026-10-16 — animation mặc định):** Mọi show/load/appear trên giao diện đều phải có keyframe animation. Mặc định đơn giản nhất: **fade in/out 0.35s ease-in-out**. Tôn trọng `prefers-reduced-motion`. **Motion phải phục vụ nhận biết trạng thái** — không animate lại toàn bộ list khi chỉ một item thay đổi; không animate cho live list update liên tục (reconcile FE-04, 2026-10-16).
- ☐ Not done — **BT-CP-11 (luật nhà, ba chốt 2026-10-16 — đồng nhất kích thước):** Một layout tốt chỉ dùng **tối đa ~6 kích thước** components/cards. Đã dùng card 320x480 thì không xuất hiện card 350x600 — trừ khi có chỉ thị đặc biệt từ USER (ba). Kích thước card phải là token hoặc nằm trong bộ cỡ đã chốt. **~6 là ngân sách variant** — variant mới thay thế variant cũ trong ngân sách, không cộng dồn (reconcile FE-08, 2026-10-16).

## 3. Bằng chứng bàn giao

- File behavior spec + ví dụ live light/dark cho mọi variant được hỗ trợ.
- Kết quả test keyboard tay + test invariant (mục 1.4).
- Visual regression baseline đã duyệt.

**Nguồn:** distill từ ChatGPT 2026-10-16 (prompt 1 + follow-up) — phần "component cần behavioral specification, không chỉ CSS variants".
