# Kỹ năng FE — Căn chỉnh & nhịp visual (v2)

> **Vấn đề gốc (ba Danny đánh giá 2026-10-16):** con chưa biết căn chỉnh — các khối lệch mép, khoảng cách chỗ thưa chỗ dày, nhìn là thấy "tự code" chứ không phải "thiết kế".
> **v2 (revise 2026-10-16 từ phản biện ChatGPT):** giữ luật đối xứng padding–gap ba duyệt 2026-10-11, nhưng **bổ sung phân tầng quan hệ** — luật đối xứng áp dụng trong cùng một mức quan hệ, không ép mọi gap trong toolbar về một số. Sửa 3 điểm yếu: (1) "chung đường mép" phải chỉ rõ là **mép của box nào** (border/padding/content/optical); (2) "2–3 bậc spacing" chưa đủ — cần **phân cấp vai trò** (section/group/field); (3) screenshot 3 viewport **không chứng minh được** căn chỉnh đúng — cần ma trận verify.
> **Nguyên tắc:** Mọi phần tử trên màn hình phải gióng theo một hệ lưới chung. Người dùng không đọc spec, họ **nhìn** — lệch 4px cũng thấy.

Áp dụng cùng [FFCLS](FFCLS-LAYOUT-SYSTEM.html) (padding định biên, gap định quan hệ) và [KY-NANG-DESIGN-TOKENS](KY-NANG-DESIGN-TOKENS.html) (mọi khoảng cách là token).

---

## 1. Ba luật căn chỉnh (v2)

### Luật 1 — Gióng mép theo track (edge alignment)
Các phần tử cùng một alignment track phải chung **cùng một mép của cùng một loại box** (border box / padding box / content box — phải chỉ rõ, mặc định là content box của parent). Không tính "nhìn bằng mắt", mà dùng **chung một grid track hoặc content box của parent** — cấm margin độc lập tính bằng mắt cho từng khối.

```text
ĐÚNG:                    SAI:
┌──────────────┐         ┌──────────────┐
│ Tiêu đề      │           │ Tiêu đề    │
│ ┌──────────┐ │         │ ┌──────────┐ │
│ │ Card     │ │         │ │ Card     │ │
│ └──────────┘ │           └──────────┘ │
└──────────────┘         └──────────────┘
chung content box         card lệch 8px do margin riêng
của parent
```

Ngoại lệ optical (glyph text, icon) được phép nudge 1–2px nhưng **phải ghi lý do** trong exception record. Lỗi kinh điển cần tránh: double-padding — content lồng nhau thụt vào quá sâu.

### Luật 2 — Đối xứng padding–gap theo mức quan hệ (luật nhà, ba duyệt 2026-10-11, bổ sung phân tầng)
Luật ba duyệt giữ nguyên ý: **mức trình bày nào thì khoảng cách trong/ngoài của mức đó tương quan đối xứng**. Bổ sung từ phản biện: các mức quan hệ **khác nhau** thì gap **khác nhau** theo phân cấp gần gũi (proximity hierarchy) — không ép mọi gap về một số.

| Mức quan hệ | Gap mặc định | Ví dụ |
|---|---|---|
| icon → label | 4–8px | icon + chữ trong nút |
| label → control | 4–8px | nhãn + ô nhập |
| control liên quan | 8–12px | các nút trong toolbar |
| control → action | 16–24px | form → nút submit |
| group khác nhau | 24–32px | các card trong section |
| section lớn | 32–64px | các vùng trang |

Quy tắc: gap giữa các group **không liên quan** thường phải lớn hơn gap giữa các phần tử **liên quan chặt**. Trong cùng một mức quan hệ: padding ~12px thì gap ~12px (đối xứng theo luật ba duyệt).

```text
Toolbar ĐÚNG:                    Toolbar SAI (ép đối xứng mù):
padding ngoài 16px               mọi gap đều 16px
icon–label gap 8px               → icon cách chữ quá xa,
control liên quan gap 12px         group dính vào nhau,
group gap 24px                   khó đọc
```

### Luật 3 — Nhịp dọc phân cấp (vertical rhythm)
Không chỉ giới hạn số bậc spacing — mỗi bậc phải gắn với **vai trò cấu trúc**:

```css
.ds-page {
  --_section-gap: clamp(1.5rem, 1rem + 1vw, 2.5rem); /* section lớn */
  --_group-gap: var(--ds-space-6);                    /* group trong section */
  --_field-gap: var(--ds-space-3);                     /* field trong group */
  display: grid;
  gap: var(--_section-gap);
}
```

Form, group, field có trách nhiệm cấu trúc khác nhau — 3 con số không gắn vai trò không đảm bảo đúng phân cấp.

**Quyền sở hữu spacing (từ phản biện):** parent sở hữu khoảng cách giữa các con (dùng `gap`); component sở hữu padding nội bộ của mình. Cấm `margin` dùng để căn chỉnh giữa các khối anh em — nhưng `margin-inline: auto` để căn giữa và các ngoại lệ kỹ thuật được phép.

---

## 2. Checklist căn chỉnh trước khi giao (v2)

- ☐ Not done — **BT-CC-01:** Chụp screenshot, kẻ đường gióng mép của từng track — mọi khối cùng track phải chạm đường gióng (sai số cho phép ≤ 1px CSS cho các mép yêu cầu gióng chính xác).
- ☐ Not done — **BT-CC-02:** Mọi khoảng cách đều là token `--space-*` hoặc exception có lý do; đối chiếu bảng phân tầng quan hệ (luật 2).
- ☐ Not done — **BT-CC-03:** Text trong cùng một khối gióng baseline chung; không để tiêu đề card này cao hơn card kia 2px.
- ☐ Not done — **BT-CC-04:** Icon + text luôn căn giữa theo trục cross (dùng flex `align-items: center`, không margin-top vá).
- ☐ Not done — **BT-CC-05 (v2):** Verify theo **ma trận**, không chỉ 3 viewport:

| Chiều | Các case bắt buộc |
|---|---|
| Viewport | 320, 375, 768, 1440px |
| Container component | hẹp, thường, rộng |
| Nội dung | ngắn, dài, rỗng |
| State | default, loading, error |
| Text | thường, phóng to 200% |
| Theme | light, dark |

Không cần full tổ hợp — chọn combo theo rủi ro. Pixel-compare không thay thế review mắt người về cân bằng quang học.
- ☐ Not done — **BT-CC-06 (luật nhà, ba chốt 2026-10-16 — lưới proportion 20px):** Layout landscape chia theo lưới 20px (chiều dài/rộng ÷ 20, làm tròn ra số ô); ô text tối thiểu 20px chiều cao, không nhỏ hơn; icon/hình ảnh mặc định 20×20 theo lưới, chỉ lớn hơn khi ba chỉ thị; font-size theo thang 12/14/16/20 (chi tiết mục 5).
- ☐ Not done — **BT-CC-07 (luật nhà, ba chốt 2026-10-16 — convert PC → Mobile):** Landscape PC → Landscape Mobile = bóp tỉ lệ, giữ cấu trúc; text không bóp dưới floor BT-CC-06; icon giữ 20×20. PC → Portrait = reflow dọc theo thứ tự ưu tiên; nội dung quyết định luôn hiển thị, cấm `display:none` (chi tiết mục 6).

---

## 3. Lỗi căn chỉnh kinh điển (từ NhaTrangTour)

| Lỗi | Biểu hiện | Cách tránh |
|---|---|---|
| Mép card lệch | Card trong grid thò ra ngoài đường gióng chung | Grid + `gap` token, không margin riêng từng card |
| Padding mỗi trang một kiểu | Trang A padding 24px, trang B 16px | Token `--space-6` dùng chung cho body wrapper |
| Nút CTA lệch trục | Nút "Đặt tour" không thẳng hàng với giá | Flex row, `align-items: center`, cùng một parent |
| Tiêu đề "nhảy" giữa các card | Card cao thấp khác nhau do nội dung | Card cùng hàng `align-items: stretch`, nội dung co giãn bên trong |
| Ép đối xứng mù | Toolbar mọi gap bằng nhau, khó đọc | Phân tầng quan hệ (luật 2 v2) |

---

## 4. Bằng chứng bàn giao

- Screenshot các viewport trong ma trận có kẻ đường gióng (annotate), ghi rõ từng đường.
- Bảng đối chiếu khoảng cách: vị trí → token đã dùng → mức quan hệ (luật 2 v2).
- Không có `margin` dùng để căn chỉnh giữa các khối anh em (ngoại lệ `margin-inline: auto` và kỹ thuật được phép).

**Lịch sử revise:** v1 (2026-10-16) → v2 (2026-10-16): giữ luật đối xứng ba duyệt, bổ sung phân tầng quan hệ; luật 1 chỉ rõ loại box; luật 3 gắn vai trò cấu trúc; BT-CC-05 thành ma trận verify.

---

## 5. Luật chia proportion — lưới 20px (luật nhà, ba chốt 2026-10-16)

**Đơn vị cơ sở: 20px.** Ô text có chiều cao nhỏ nhất là 20px — không được phép nhỏ hơn 20px.

**Chia lưới:** với màn hình Landscape, lấy chiều dài và chiều rộng chia cho 20px, làm tròn ra số ô giao diện.
- Ví dụ 1920×1080 → 96 ô chiều dài × 54 ô chiều rộng.
- **Độ rộng cột luôn là bội số của 20px** (N×20px); cột giữa có thể giãn (flexible). Ví dụ minh họa — không áp cứng vào thực tế: webapp 3 cột tỉ lệ 4:xx:10 → trái 4 ô (80px), giữa giãn, phải 10 ô (200px).

**Thang chữ liên đới** (tính từ đơn vị 20px, theo tỉ lệ vàng):

| Vai trò | Font-size tối thiểu |
|---|---|
| Tooltip / text hướng dẫn cực nhỏ | 12px |
| Text copy giải thích | 14px |
| Tiêu đề nhỏ nhất | 16px |
| Title của trang | 20px |

Không có text nào dưới 12px. Không có ô chứa text nào thấp hơn 20px. Thang chữ này map vào typography roles trong [KY-NANG-DESIGN-TOKENS](KY-NANG-DESIGN-TOKENS.html) (BT-TK-04).

**Icon & hình ảnh:** mọi icon (kể cả font-awesome), hình ảnh đều tham chiếu theo ô vuông nhỏ nhất **20×20** — kích thước mặc định là 20×20, căn theo lưới. Chỉ làm lớn hơn 20px khi **user (ba) chỉ thị rõ ràng**.

**Phạm vi & ngoại lệ BT-CC-06 (reconcile FE-03, 2026-10-16):** lưới 20px là hệ hoạch định **tỉ lệ layout tại breakpoint thiết kế** (landscape), không thay thế responsive CSS. Giữa các breakpoint được scale fluid; text wrap tự nhiên theo container, không ép chiều cao dòng đúng 20px; column widths là bội số 20px *tại breakpoint thiết kế*, container queries/flex co giãn tự nhiên ở giữa.

---

## 6. Luật convert PC → Mobile Landscape / Portrait (luật nhà, ba chốt 2026-10-16)

**Nguyên tắc gốc:** Landscape PC và Landscape Mobile cùng trục ngang, cấu trúc gần giống nhau → convert bằng cách **bóp tỉ lệ**, không đổi cấu trúc. Portrait là đổi trục → reflow dọc.

> Định nghĩa mobile parity (2026-10-16, con quyết theo đề xuất ChatGPT #4): parity = **thông tin và chức năng**, không phải layout giống hệt. Cái gì quyết định booking trên PC thì mobile cũng phải thấy và làm được — hình thức trình bày được reflow theo form factor.

### A. PC → Mobile Landscape (bóp tỉ lệ)
1. **Giữ nguyên cấu trúc** (số cột, thứ tự block, quan hệ cha-con), bóp tỉ lệ theo chiều ngang. Chia lưới lại: mobile landscape 844×390 → 42×19 ô (làm tròn xuống để không vượt viewport).
2. **Text không được bóp quá nhỏ** — floor cứng theo thang chữ BT-CC-06: tooltip ≥ 12px, text copy ≥ 14px, heading nhỏ ≥ 16px, title trang ≥ 20px.
3. Nếu bóp tỉ lệ khiến text chạm floor mà vẫn thiếu chỗ → **không bóp text nữa**, chuyển sang rút gọn nội dung: `line-clamp`, rule-of-5 (tối đa 5 item × 5 field), phần thừa vào popup/trang chi tiết.
4. **Icon giữ 20×20** — không bóp icon theo tỉ lệ layout.
5. Grid nhiều card trên landscape mobile → grid 2 cột compact (theo mobile parity 2026-10-10).

### B. PC → Mobile Portrait (reflow dọc)
1. **Cột ngang → stack dọc** theo thứ tự ưu tiên thông tin — quan trọng nhất lên đầu.
2. Grid nhiều card → **slider ngang** trong container (scroll nội bộ theo BT-PG-06); mỗi card giữ kích thước đọc được, không bóp card.
3. Thông tin quyết định (ảnh, giá, tiêu đề, CTA) **luôn hiển thị** — cấm `display:none` nội dung quan trọng trên mobile (mobile parity 2026-10-10).
4. Mô tả phụ, field thứ 6 trở đi → trang chi tiết (rule-of-5).
5. Chia lưới portrait: 390×844 → 19×42 ô; độ rộng cột là bội số của 20px.

### C. Thứ tự convert chuẩn
PC (thiết kế gốc) → Mobile Landscape (bóp tỉ lệ, giữ cấu trúc) → Mobile Portrait (reflow dọc). Verify cả 3 form factor bằng **screenshot thật** trước khi coi là xong.
