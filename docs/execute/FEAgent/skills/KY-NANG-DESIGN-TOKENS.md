# Kỹ năng FE — Design Tokens & Variables (tái sử dụng)

> **Vấn đề gốc (ba Danny đánh giá 2026-10-16):** con còn yếu ở tái sử dụng token/variables — mỗi component tự đặt màu, padding, radius riêng nên giao diện NhaTrangTour lệch lạc, sửa một chỗ vỡ chỗ khác.
> **Nguyên tắc:** Mọi giá trị visual (màu, khoảng cách, chữ, bo góc, bóng, z-index, chuyển động) chỉ được định nghĩa **một lần** trong file tokens, component chỉ được **dùng lại** qua `var()`. Giá trị hard-code trong component là lỗi.

Áp dụng cùng [FFCLS](FFCLS-LAYOUT-SYSTEM.html) (quy tắc 11: một nguồn sự thật cho dimensions/tokens) và [FE-ONE-SHOT-FRAMEWORK](FE-ONE-SHOT-FRAMEWORK.html) (tầng Code: File + Token + Contract).

---

## 1. Token taxonomy — 8 nhóm bắt buộc

| Nhóm | Prefix | Ví dụ |
|---|---|---|
| Màu sắc | `--color-*` | `--color-brand-600`, `--color-text-primary`, `--color-danger` |
| Khoảng cách | `--space-*` | `--space-1` … `--space-16` (bước 4px) |
| Chữ | `--text-*`, `--font-*` | `--text-body-md`, `--font-weight-bold` |
| Bo góc | `--radius-*` | `--radius-sm/md/lg/full` |
| Bóng | `--shadow-*` | `--shadow-card`, `--shadow-modal` |
| Viền | `--border-*` | `--border-width-thin`, `--border-color` |
| Thứ tự lớp | `--z-*` | `--z-header`, `--z-modal`, `--z-toast` |
| Chuyển động | `--motion-*` | `--motion-fast: 150ms`, `--motion-ease` |

Đặt tên theo **ngữ nghĩa (semantic)**, không theo giá trị literal:

```css
/* ĐÚNG — đổi theme không phải sửa component */
--color-danger: #e5484d;
--color-text-primary: #1a1a1a;

/* SAI — tên gắn cứng giá trị */
--color-red: #e5484d;
--color-black-text: #1a1a1a;
```

---

## 2. Quy tắc tái sử dụng

- ☐ Not done — **BT-TK-01:** File `tokens.css` (hoặc `theme.ts`) được chốt **trước component đầu tiên**. Không component nào được merge khi tokens chưa tồn tại.
- ☐ Not done — **BT-TK-02:** Cấm magic number trong component. Mọi `px`, mã màu hex, `font-size`, `border-radius` trong file component đều phải là `var(--*)`. Ngoại lệ duy nhất: giá trị `0` và `100%`.
- ☐ Not done — **BT-TK-03:** Spacing chỉ dùng thang 4px: `--space-1: 4px`, `--space-2: 8px`, `--space-3: 12px`, `--space-4: 16px`, `--space-6: 24px`, `--space-8: 32px`. Giá trị lẻ (13px, 17px) phải chứng minh bằng ảnh so sánh, nếu không thì cấm.
- ☐ Not done — **BT-TK-04:** Typography là bộ ba cố định (size/line-height/weight), không ráp lẻ: `--text-body-md: 16px/1.5/400`. Component chỉ chọn token, không tự ghép `font-size` + `line-height` riêng.
- ☐ Not done — **BT-TK-05:** Dark mode / theme đổi bằng cách **ghi đè token**, không viết CSS riêng cho từng component. Nếu phải thêm selector `.dark .card { ... }` cho một component cụ thể thì tokens đang thiếu — bổ sung token, không vá component.
- ☐ Not done — **BT-TK-06:** Audit token mỗi vòng QC: `grep -rn '#[0-9a-fA-F]\{3,6\}\|[0-9]\+px' src/components --include='*.css'` — mọi kết quả ngoài file tokens đều là bug phải sửa trước khi qua cổng.

---

## 3. Trích xuất token từ mẫu ba duyệt

Khi ba duyệt một mẫu (ảnh/screenshot):

1. Liệt kê mọi màu xuất hiện → gộp thành palette ≤ 12 màu → đặt tên semantic.
2. Đo mọi khoảng cách → quy về thang 4px gần nhất → ghi lại chỗ nào lệch và lý do.
3. Liệt kê mọi cỡ chữ → gộp thành ≤ 6 bậc typography.
4. Liệt kê bo góc, bóng → gộp thành ≤ 4 bậc mỗi loại.
5. Xuất file `tokens.css` + bảng đối chiếu (giá trị gốc → token) để ba đối chiếu.

Không bắt đầu code component khi bảng đối chiếu chưa xong.

---

## 4. Bằng chứng bàn giao

- File `tokens.css` (hoặc tương đương) có version, kèm bảng đối chiếu từ mẫu duyệt.
- Kết quả `grep` audit token của vòng: 0 magic number ngoài file tokens.
- Screenshot dark/light mode chứng minh chỉ đổi token, giao diện đổi theo đúng.

**Lỗi từng gặp (NhaTrangTour):** mỗi card tự đặt `border-radius`/`padding` riêng → 6 ảnh Cẩm nang vỡ layout, body padding 24px phải vá tay từng trang. Có tokens từ đầu thì một chỗ sửa, cả hệ đổi theo.
