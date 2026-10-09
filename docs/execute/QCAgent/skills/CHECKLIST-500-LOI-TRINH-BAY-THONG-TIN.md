# CHECKLIST 500 LỖI TRÌNH BÀY & NGỮ NGHĨA THÔNG TIN — MỤC LỤC
> **TÀI LIỆU CHUẨN CHUNG** — Bộ checklist anti-patterns về trình bày và ngữ nghĩa thông tin, áp dụng cho **mọi dự án FE**.
> Lệnh của Danny (2026-10-09): tìm ra 500 lỗi, không giảm bớt — bao phủ: cách trình bày, ngữ nghĩa thông tin,
> thông tin user cần để ra quyết định, ý nghĩa của từng mục với user, và điều kiện để trình bày tốt hơn.
> Ví dụ dẫn đường: *"bảo người dùng chọn lịch trình đi chơi mà không cho cái ảnh thì sao mà chọn? Chọn đại à"*
>
> *Mỗi mục ghi: tên lỗi → vì sao sai + tác hại cho user → ví dụ cụ thể → "Cần:" điều phải có để đúng.*
> *QC dùng checklist này trong vòng audit Visual / Data Presentation: mỗi lỗi tìm thấy ghi mã phần + số mục (VD: P3-047).*

---

## Cấu trúc 5 phần (tổng 500 lỗi)

| Phần | File | Số lỗi | Phạm vi |
|------|------|--------|---------|
| 1 | [CHECKLIST-500-P1-TRINH-BAY.md](CHECKLIST-500-P1-TRINH-BAY.md) | 120 | Lỗi trình bày thuần túy: thứ bậc thị giác, bố cục, typography, màu sắc, ảnh & media, khoảng trắng, responsive, motion |
| 2 | [CHECKLIST-500-P2-NGU-NGHIA-THONG-TIN.md](CHECKLIST-500-P2-NGU-NGHIA-THONG-TIN.md) | 100 | Ngữ nghĩa từ ngữ: nhãn nút, tiêu đề, thuật ngữ, nhóm/gộp, đơn vị/định dạng, trạng thái, ngôn ngữ, placeholder/i18n, thông báo lỗi |
| 3 | [CHECKLIST-500-P3-THONG-TIN-QUYET-DINH.md](CHECKLIST-500-P3-THONG-TIN-QUYET-DINH.md) | 120 | Thiếu thông tin tại điểm user ra quyết định — nguyên tắc vàng: mọi quyết định đều phải có ĐỦ thông tin để quyết |
| 4 | [CHECKLIST-500-P4-Y-NGHIA-MUC.md](CHECKLIST-500-P4-Y-NGHIA-MUC.md) | 80 | Mục/section không có ý nghĩa rõ ràng với user: thừa, thiếu, sai chỗ, sai đối tượng, không dẫn đến hành động |
| 5 | [CHECKLIST-500-P5-DIEU-KIEN-TRINH-BAY.md](CHECKLIST-500-P5-DIEU-KIEN-TRINH-BAY.md) | 80 | Thiếu điều kiện để trình bày tốt: progressive disclosure, empty/error/loading states, sort/filter, breadcrumb, trợ giúp ngữ cảnh, phản hồi hành động, ghi nhớ lựa chọn |

---

## Cách dùng trong audit

1. QC đối chiếu từng màn hình với 5 phần checklist, ghi mã lỗi dạng `Pn-XXX` (VD: `P1-061` = lỗi tour không ảnh ở Phần 1).
2. Mỗi finding trong `audit_N.md` trích dẫn mã checklist tương ứng.
3. `fixReport_N.md` phải nêu rõ đã bổ sung "Cần:" của từng mã lỗi.
4. Checklist này sống cùng repo — phát hiện lỗi mới trong dự án thì bổ sung vào phần tương ứng (giữ nguyên tắc: không giảm bớt, mỗi lỗi cụ thể + ví dụ + "Cần:").
