# VISUAL QA — Chuẩn FAANG cho mọi sản phẩm

> Tiêu chuẩn của Danny (2026-10-04): **mọi sản phẩm phải qua check visual thực tế** — render thật, chụp thật, đo thật. Sản phẩm phải đạt mức **outstanding, chuẩn FAANG** (Facebook/Apple/Amazon) mới được giao.

## 1. Nguyên tắc

1. **Không tin code, chỉ tin mắt thấy.** Sản phẩm chưa qua render thực tế = chưa xong.
2. **3 viewport bắt buộc:** mobile 390px · tablet 768px · desktop 1440px.
3. **0 lỗi console** (định nghĩa chặt tại mục 1a). 1 lỗi ngoài allowlist = FAIL.
4. **0px tràn ngang** ở mọi viewport = FAIL nếu có.
5. Mọi màn hình phải có đủ: **loading (skeleton) · empty · error** — thiếu 1 trạng thái = chưa đạt.

## 1a. Định nghĩa console sạch (CONSOLE_CLEAN)

"0 lỗi console" nghĩa là **0 lỗi không được giải thích hoặc cho phép bằng allowlist có bằng chứng**. Trong suốt scenario kiểm thử (từ trước navigation đến sau thao tác cuối cùng), tất cả các mục sau phải bằng 0, trừ mục đã vào allowlist:

- 0 `pageerror` (lỗi trang: uncaught exception)
- 0 unhandled promise rejection
- 0 `console.error` bất ngờ
- 0 request failed (tài nguyên/API tải lỗi)
- 0 HTTP 4xx/5xx bất ngờ
- 0 lỗi CSP / CORS / mixed content
- 0 hydration error (React/Vue/SSR)
- 0 lỗi phát sinh sau từng thao tác (click, nhập liệu, chuyển trang, cuộn)

Không yêu cầu xóa mọi warning. Warning chỉ cần ghi nhận, không tính FAIL — trừ khi warning đó che giấu một lỗi thật.

**Allowlist:** mỗi mục được cho phép phải ghi rõ lý do + bằng chứng (ví dụ: script bên thứ ba của nhà cung cấp X, đã xác minh không ảnh hưởng chức năng). Allowlist không kèm bằng chứng = không hợp lệ.

**Playwright (bắt buộc):** gắn listener **trước** navigation — `page.on('pageerror')`, `page.on('console')`, `page.on('requestfailed')`, `page.on('response')`. Thu log console + network trong suốt scenario. FAIL nếu có lỗi ngoài allowlist. Lưu console log, network log, trace và screenshot làm bằng chứng.

**Kiểm tra thủ công bổ sung:** mở DevTools → tab Console + Network, thao tác lại các luồng chính, xác nhận không có lỗi đỏ. Automation pass không tự chứng minh DevTools sạch — đây là lớp xác minh bổ sung, không thay thế automation.

## 2. Checklist visual (chấm Đạt/Không đạt từng mục)

**Layout & Spacing**
- ☐ Not done - Không tràn ngang ở 390/768/1440
- ☐ Not done - Khoảng cách đều theo bước (4/8/12/16/24), không giá trị lẻ
- ☐ Not done - Căn lề pixel-perfect: các mép thẳng hàng khi soi screenshot
- ☐ Not done - Body không scroll lạ; vùng scroll nằm đúng frame con

**Typography**
- ☐ Not done - Font chữ nhỏ nhất ≥ 11px, thang size nhất quán
- ☐ Not done - Không vỡ dòng kỳ lạ, không chữ bị cắt ở mobile
- ☐ Not done - Tiêu đề phân tầng rõ (H1 > H2 > body)

**Màu sắc & Token**
- ☐ Not done - Màu dùng từ token định nghĩa trước, không hex rải rác
- ☐ Not done - Tương phản chữ/nền đọc được (không chữ mờ)

**Trạng thái & Tương tác**
- ☐ Not done - Loading có skeleton shimmer (không màn hình trắng)
- ☐ Not done - Empty state có nội dung hướng dẫn, không trang trống
- ☐ Not done - Mọi nút bấm được đều phản hồi (hover/active/feedback)
- ☐ Not done - Modal: căn giữa, có Esc đóng, focus đúng

**Motion**
- ☐ Not done - Animation mượt, không giật; không `transition: all` bừa bãi
- ☐ Not done - Tôn trọng `prefers-reduced-motion`

**A11y tối thiểu**
- ☐ Not done - Nút chỉ có icon phải có aria-label
- ☐ Not done - Tab đi hết được các control chính

## 3. Quy trình thực thi (bắt buộc trước khi giao)

```text
1. Render sản phẩm trên browser thật (Playwright/Chromium)
2. Chụp screenshot ở 390 / 768 / 1440
3. Chạy check tự động: scripts/visual-qa.js <file-hoặc-url>
   → console errors, tràn ngang, title, thời gian load
   → áp định nghĩa CONSOLE_CLEAN tại mục 1a; lưu console log, network log, trace, screenshot
4. Soi screenshot bằng mắt, chấm checklist mục 2
5. Ghi kết quả vào bảng QA Lab (Lý thuyết vs Bằng chứng → Đúng/Sai/Lẫn lộn)
6. FAIL mục nào → sửa → chạy lại từ bước 1
7. PASS hết → mới được giao cho Danny
```

## 4. Chuẩn FAANG là gì (định nghĩa thực tế)

| Hãng | Điểm học được |
|------|---------------|
| Apple | Pixel-perfect, khoảng trắng thở được, motion mượt như nhung, chi tiết nhỏ cũng chỉn chu |
| Facebook | Mọi trạng thái đều có UI (loading/empty/error), scale được cho hàng tỷ user, không bao giờ màn hình trắng |
| Amazon | Mật độ thông tin cao nhưng vẫn rõ ràng, mọi nút đều làm đúng việc nó nói, checkout không bao giờ lỗi lặt vặt |

**Tóm lại:** nhìn vào phải thấy "người làm kỹ" — không lệch 1px, không trạng thái trống, không lỗi console, mobile đẹp như desktop.

## 5. Ngoại lệ trung thực
- **APK:** VM không chạy được emulator (đã chứng minh) → visual check runtime do Danny làm trên máy thật. Phía con: verify chữ ký, manifest, resources đầy đủ + báo rõ giới hạn này.
