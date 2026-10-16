# Kỹ năng FE — Căn chỉnh & nhịp visual (alignment)

> **Vấn đề gốc (ba Danny đánh giá 2026-10-16):** con chưa biết căn chỉnh — các khối lệch mép, khoảng cách chỗ thưa chỗ dày, nhìn là thấy "tự code" chứ không phải "thiết kế".
> **Nguyên tắc:** Mọi phần tử trên màn hình phải gióng theo một hệ lưới chung. Người dùng không đọc spec, họ **nhìn** — lệch 4px cũng thấy.

Áp dụng cùng [FFCLS](FFCLS-LAYOUT-SYSTEM.html) (padding định biên, gap định quan hệ) và [KY-NANG-DESIGN-TOKENS](KY-NANG-DESIGN-TOKENS.html) (mọi khoảng cách là token).

---

## 1. Ba luật căn chỉnh

### Luật 1 — Gióng mép (edge alignment)
Mọi khối cùng cột phải chung một đường mép trái/phải. Không có khối nào "thò ra" 8px so với hàng xóm trừ khi là chủ ý thiết kế đã ghi rõ.

```text
ĐÚNG:                    SAI:
┌──────────────┐         ┌──────────────┐
│ Tiêu đề      │           │ Tiêu đề    │
│ ┌──────────┐ │         │ ┌──────────┐ │
│ │ Card     │ │         │ │ Card     │ │
│ └──────────┘ │           └──────────┘ │
└──────────────┘         └──────────────┘
mép trái thẳng hàng       card lệch 8px
```

### Luật 2 — Đối xứng padding–gap (luật nhà, ba duyệt 2026-10-11)
Padding ~12px thì gap giữa các phần ~12px. Mức trình bày nào thì khoảng cách trong/ngoài của mức đó tương quan đối xứng. Section lớn (padding 24px) thì gap giữa các section ~24px; card con (padding 12px) thì gap giữa các card ~12px.

### Luật 3 — Nhịp dọc nhất quán (vertical rhythm)
Khoảng cách giữa các section trên một trang chỉ dùng 2–3 bậc trong thang spacing (ví dụ 16/24/32). Trang nào section cách nhau lúc 18px lúc 27px lúc 31px là chưa qua cổng.

---

## 2. Checklist căn chỉnh trước khi giao

- ☐ Not done — **BT-CC-01:** Chụp screenshot, kẻ đường gióng mép trái/phải của từng cột — mọi khối cùng cột phải chạm đường gióng.
- ☐ Not done — **BT-CC-02:** Mọi khoảng cách đều là token `--space-*` (không số lẻ), đối chiếu luật đối xứng padding–gap.
- ☐ Not done — **BT-CC-03:** Text trong cùng một khối gióng baseline chung; không để tiêu đề card này cao hơn card kia 2px.
- ☐ Not done — **BT-CC-04:** Icon + text luôn căn giữa theo trục cross (dùng flex `align-items: center`, không margin-top vá).
- ☐ Not done — **BT-CC-05:** Kiểm tra ở 3 viewport (desktop 1920, portrait 390, landscape 844): căn chỉnh đúng ở desktop nhưng vỡ ở mobile = chưa xong.

---

## 3. Lỗi căn chỉnh kinh điển (từ NhaTrangTour)

| Lỗi | Biểu hiện | Cách tránh |
|---|---|---|
| Mép card lệch | Card trong grid thò ra ngoài đường gióng chung | Grid + `gap` token, không margin riêng từng card |
| Padding mỗi trang một kiểu | Trang A padding 24px, trang B 16px | Token `--space-6` dùng chung cho body wrapper |
| Nút CTA lệch trục | Nút "Đặt tour" không thẳng hàng với giá | Flex row, `align-items: center`, cùng một parent |
| Tiêu đề "nhảy" giữa các card | Card cao thấp khác nhau do nội dung | Card cùng hàng `align-items: stretch`, nội dung co giãn bên trong |

---

## 4. Bằng chứng bàn giao

- Screenshot 3 viewport có kẻ đường gióng (vẽ đè bằng công cụ annotate), ghi rõ từng đường.
- Bảng đối chiếu khoảng cách: vị trí → token đã dùng → đúng luật đối xứng nào.
- Không có `margin` dùng để căn chỉnh (grep `margin` trong CSS layout = 0 kết quả ngoài trường hợp đặc biệt đã ghi lý do).
