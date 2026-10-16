# Kỹ năng FE — Hiệu năng & Accessibility (ngưỡng tối thiểu)

> **Vấn đề gốc (distill từ ChatGPT 2026-10-16):** hiệu năng và a11y của mình mới ở mức "khuyên nên làm", chưa thành **gate đo được**. Chuẩn này đặt ngưỡng cứng: Core Web Vitals theo field data, checklist LCP/INP/CLS theo nguyên nhân (attribution), và thanh a11y tối thiểu mọi trang phải qua — automation + test tay.
> **Nguyên tắc:** Không có con số thì không có gate. Không qua gate thì không release.

---

## 1. Ngưỡng Core Web Vitals (p75, real-user, đo riêng mobile và desktop)

| Metric | Ngưỡng |
|---|---|
| LCP | ≤ 2.5s |
| INP | ≤ 200ms |
| CLS | ≤ 0.1 |

### 1.1 LCP — phân rã 4 pha để tìm nguyên nhân

Đừng chỉ nhìn con số — phân rã LCP thành: **TTFB + resource load delay + load duration + render delay**. Cơ hội lớn nhất thường là **load delay** (phát hiện muộn), không phải bytes.

| Nút thắt | Cách soi | Can thiệp |
|---|---|---|
| TTFB cao | Server/CDN timing | Tối ưu server, cache, CDN |
| Load delay | LCP resource phát hiện muộn trong HTML | HTML có ý nghĩa sớm, preload có chọn lọc |
| Load duration | File nặng | AVIF/WebP + `srcset`, nén đúng |
| Render delay | CSS/JS chặn render | Inline critical CSS, dời JS không critical |

Checklist LCP:
- Xác định **đúng element LCP** của từng page template (không đoán).
- Không bao giờ lazy-load ảnh LCP. Anti-pattern: gắn `loading="lazy"` cho mọi ảnh rồi tuyên bố "đã tối ưu".
- `fetchpriority="high"` cho hero image (có chọn lọc).
- Ảnh có `width`/`height` hoặc `aspect-ratio`; `srcset` + `sizes` đúng.
- Không có JS nặng non-critical trước nội dung hiển thị; rút ngắn critical dependency chain.

```html
<img src="/images/hero-960.webp"
     srcset="/images/hero-480.webp 480w, /images/hero-960.webp 960w, /images/hero-1600.webp 1600w"
     sizes="(max-width: 768px) 100vw, 60vw"
     width="960" height="600" fetchpriority="high" alt="...">
```

### 1.2 INP — phân rã theo interaction

INP = **input delay + processing + presentation delay**. Ví dụ filter 420ms = 130ms input delay (main thread bận) + 210ms processing (lọc 20.000 rows đồng bộ) + 80ms presentation (update DOM lớn).

- Profile interaction chậm **thật**, không đoán.
- Feedback hiển thị ngay, dời phần còn lại; không rerender cả dashboard vì 1 cell.
- Không tính toán đồng bộ trên full dataset mỗi keystroke; debounce search nặng mạng (không delay feedback local).
- Virtualize list thật sự lớn; Web Worker cho tác vụ CPU nặng; tránh layout thrash (đọc/ghi DOM xen kẽ).
- Điều tra main-thread task > 50ms trong interaction critical; đo p75 và đuôi xấu.

### 1.3 CLS — attribution theo event

CLS 0.18 không giải thích nguyên nhân — phải thu thập **element bị shift + event trước đó**:

| Nguyên nhân | Sửa |
|---|---|
| Ảnh không kích thước | Thêm aspect-ratio |
| Font swap | Căn fallback metrics |
| Notification chèn trên nội dung | Reserve chỗ / overlay |
| Chart nở ra | Reserve hình học cuối |
| Ad load muộn | Slot có kích thước định trước |

Quy tắc: mọi ảnh/video/embed reserve chỗ trước; skeleton khớp hình học nội dung; không chèn nội dung **phía trên** nội dung hiện có một cách bất ngờ; chuyển động dùng transform/opacity. (Shift từ user input hợp lệ gần nhất được loại khỏi CLS.)

### 1.4 Budget khởi điểm (điều chỉnh theo dự án)

- Critical-route JS ≤ 150 KB gzip; app CSS khởi đầu ≤ 50 KB gzip.
- 1–2 font family tự host; subset font, minimize file load eager.
- 0 ảnh lớn chưa tối ưu; 0 preload thừa; third-party script khởi đầu phải được duyệt rõ ràng.
- Tách budget theo route — đừng để admin table chậm trốn trong điểm trung bình của marketing page.

Đo: DevTools Performance, Lighthouse (lab regression), PageSpeed/CrUX (field), thư viện `web-vitals` (field theo route/device), Playwright, bundle analyzer. Release gate: không regression p75 vượt tolerance đã duyệt.

## 2. Thanh accessibility tối thiểu (WCAG 2.2 AA)

Baseline: automation + **test tay bắt buộc**. Automated 100 điểm ≠ accessible.

### 2.1 Cấu trúc & điều hướng

- Một `h1` có ý nghĩa; heading hierarchy logic; `<title>` và `lang` đúng.
- Landmark semantic; skip link; link để điều hướng / button để hành động.
- Mọi control có accessible name; nút icon-only có label; thứ tự Tab logic; không kẹt bàn phím (trừ modal được quản lý).

### 2.2 Contrast, focus, target

| Yêu cầu | Tối thiểu |
|---|---|
| Text thường | 4.5:1 |
| Text lớn | 3:1 |
| UI non-text | 3:1 |
| Pointer target (WCAG 2.2 AA) | 24×24 CSS px |
| Touch target (chuẩn nhà, ba duyệt) | **44×44 CSS px** cho control chính |
| Focus | Nhìn thấy rõ, không bị che |
| Reflow | Dùng được ở 320 CSS px |

```css
:where(a, button, input, select, textarea):focus-visible {
  outline: 2px solid var(--color-focus);
  outline-offset: 2px;
}
@media (prefers-reduced-motion: reduce) {
  .ds-animated { animation: none; transition: none; }
}
```

### 2.3 Form

- Label programmatic persistent (placeholder không thay label).
- Required/invalid được thông báo programmatically; message lỗi chỉ rõ vấn đề + cách sửa.
- `fieldset`/`legend` group; `aria-describedby` cho help/error.
- Validation không xóa input user đã nhập; auth không chặn password manager/paste.

### 2.4 Nội dung động & phức tạp

- Alt text có ý nghĩa; ảnh decorative ẩn khỏi AT; không dùng màu làm kênh ý nghĩa duy nhất.
- `aria-live` cho status message, không cướp focus.
- Dialog quản lý focus/modal/dismissal/trả focus; tabs/menu/combobox custom implement đúng keyboard pattern.
- Drag-and-drop có alternative không-drag; tooltip keyboard-accessible.

### 2.5 Protocol test tay (mọi page template)

1. Chạy keyboard-only: Tab/Shift+Tab/Enter/Space/arrows/Escape.
2. Text 200% + zoom trang 400%.
3. Screen reader trên workflow đại diện.
4. Forced-colors / high-contrast.
5. Reduced motion.

## 3. Quy tắc

- ☐ Not done — **BT-PA-01:** p75 LCP/INP/CLS đạt ngưỡng (mục 1), đo field data riêng mobile/desktop, riêng từng route template.
- ☐ Not done — **BT-PA-02:** Mọi regression hiệu năng đều có attribution (nguyên nhân đo được + owner + before/after), không fix mù.
- ☐ Not done — **BT-PA-03:** Mọi page template qua protocol test tay a11y (mục 2.5); không chỉ dựa vào automated score.
- ☐ Not done — **BT-PA-04:** Touch target control chính ≥ 44×44px (chuẩn nhà); không control nào dưới 24×24px.
- ☐ Not done — **BT-PA-05:** Budget JS/CSS/font được enforce ở build; third-party script mới phải được duyệt.

## 4. Bằng chứng bàn giao

- Report field data p75 theo route (LCP/INP/CLS) + lab Lighthouse.
- Checklist attribution cho mọi metric vượt ngưỡng.
- Evidence test tay a11y: keyboard run, screen reader, zoom, forced-colors (ghi lại, không nói suông).

**Nguồn:** distill từ ChatGPT 2026-10-16 (prompt 2 + follow-up) — "performance attribution", "minimum accessibility bar".
