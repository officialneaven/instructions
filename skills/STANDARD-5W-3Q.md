# Chuẩn bắt buộc mọi thành viên — 5W + 3Q, tư duy xuôi–ngược

> **Ba Danny chốt 2026-10-16:** mọi thành viên trong team, với **mọi đầu công việc từ nhỏ nhất**, đều phải tư duy xuôi–ngược và trả lời được 5 câu hỏi WHAT/WHERE/WHEN/HOW/WHO + 3 câu hỏi WHAT MISSING / WHAT BOTTLENECK / WHAT OK. Đây là tiêu chuẩn tối thiểu — không trả lời được thì chưa được bắt tay vào làm.

## 1. 5W — trước khi làm

| # | Câu hỏi | Trả lời | Ví dụ |
|---|---|---|---|
| 1 | **WHAT** — Làm cái gì? | Tên đầu việc + kết quả cụ thể nhìn thấy được | "Sửa CTA booking đọc `?tour=<id>`" |
| 2 | **WHERE** — Ở đâu? | File/module/màn hình chính xác | `website-controller.ts`, trang `/daily-tours` |
| 3 | **WHEN** — Khi nào? | Mốc xong + cổng áp dụng | Xong trước vòng QC-03 |
| 4 | **HOW** — Làm thế nào? | Cách làm + bằng chứng sẽ nộp | Sửa consumer, chụp ảnh before/after, log console sạch |
| 5 | **WHO** — Ai làm? | Một owner duy nhất | FE (Minh Triết) |

Thiếu 1 trong 5 → đầu việc chưa đủ rõ để làm.

## 2. 3Q — trong khi làm và khi báo cáo

| # | Câu hỏi | Dùng để |
|---|---|---|
| 1 | **WHAT MISSING** — Còn thiếu gì? | Liệt kê đúng thứ còn thiếu để xong (không nói "gần xong") |
| 2 | **WHAT BOTTLENECK** — Nút thắt ở đâu? | Chỉ ra điểm nghẽn duy nhất đang chặn tiến độ + ai gỡ |
| 3 | **WHAT OK** — Cái gì đã ổn? | Ghi nhận phần đã đạt để không làm lại, không ai động vào |

Báo cáo tiến độ mà không trả lời được 3Q thì đó không phải báo cáo — đó là cảm tưởng.

## 3. Tư duy xuôi–ngược cho mọi thành viên

- **Xuôi:** từ WHAT mình làm → nó phục vụ bước nào tiếp theo? Người nhận đầu ra của mình cần gì?
  - *Ví dụ:* BE viết API → FE cần contract gì? QC cần test thế nào? Nghĩ tới họ trước khi giao.
- **Ngược:** từ kết quả cuối (tính năng chạy trên production) lùi lại → để tới đó, ngay trước đó mình phải bàn giao cái gì, cho ai, ở dạng nào?
  - *Ví dụ:* muốn deploy được → trước đó cần: build qua + migration chạy + bằng chứng QC. Thiếu cái nào thì việc của mình chưa xong.

## 4. Mẫu áp dụng cho một đầu việc

```text
[WHAT] Sửa lỗi ảnh Cẩm nang double-path (Q-047)
[WHERE] website-controller.ts:41-42, blog-data.ts
[WHEN] Xong trước 12:00 17/10, cổng QC vòng hiện tại
[HOW] Bỏ prefix thừa ở controller, giữ prefix trong data; chụp ảnh before/after 3 viewport
[WHO] FE — Minh Triết
[MISSING] Chưa có ảnh after ở mobile landscape
[BOTTLENECK] Chờ build local xong để chụp (dự kiến 30 phút)
[OK] Root cause đã xác định đúng, fix trên local đã chạy
```

## 5. Gating

- ☐ Not done — **G-STD-01:** Mọi đầu việc trong TODO đều có đủ 5W trước khi chuyển sang `in_progress`.
- ☐ Not done — **G-STD-02:** Mọi báo cáo tiến độ đều trả lời 3Q; báo cáo thiếu 3Q bị trả về.
- ☐ Not done — **G-STD-03:** Khi xin qua cổng, owner trình bày được cả chiều xuôi (đầu ra phục vụ ai) và chiều ngược (từ Done lùi lại còn thiếu gì).
