# Kỹ năng BA — Vẽ flow, luồng nghiệp vụ, ERD

> **Vấn đề gốc (ba Danny đánh giá 2026-10-16):** con chưa biết vẽ flow, ERD, luồng nghiệp vụ — nhảy thẳng vào đặc tả chữ rồi code, nên NhaTrangTour sai luồng booking (CTA gửi `?tour=<id>` nhưng không có consumer), sai quan hệ dữ liệu.
> **Nguyên tắc:** Tính năng nào chưa có sơ đồ thì chưa được code. Vẽ là cách rẻ nhất để phát hiện luồng gãy — rẻ hơn mọi vòng QC.

Sơ đồ vẽ bằng **canvas draw.io tương tác** (kéo-thả, zoom tại con trỏ, toolbar +/−/reset) theo quyết định của ba 2026-10-04 — không nộp ảnh tĩnh chụp màn hình thay sơ đồ gốc.

---

## 1. Bốn loại sơ đồ bắt buộc

| Loại | Trả lời câu hỏi | Khi nào vẽ |
|---|---|---|
| **User flow** | Người dùng đi qua những màn hình/bước nào để xong việc? | Mọi tính năng có >2 bước |
| **Luồng nghiệp vụ** (swimlane) | Ai làm gì, hệ thống nào chịu trách nhiệm ở bước nào? | Mọi tính năng đụng ≥2 vai trò/hệ thống |
| **ERD** | Dữ liệu gồm thực thể nào, quan hệ ra sao? | Trước khi Data chốt schema — không ERD thì không migration |
| **State diagram** | Một đối tượng có những trạng thái nào, chuyển khi nào? | Mọi đối tượng có vòng đời (đơn hàng, booking, hóa đơn…) |

---

## 2. Ký hiệu tối thiểu (đủ dùng, không học thuộc lòng BPMN/UML)

**Flow / luồng nghiệp vụ:**
- `○` bắt đầu / `◎` kết thúc
- Hình chữ nhật: bước xử lý — ghi **động từ + đối tượng** ("Khách chọn tour", không ghi "xử lý dữ liệu")
- Hình thoi: rẽ nhánh — mỗi nhánh ghi **điều kiện cụ thể** ("còn phòng", không ghi "nếu hợp lệ")
- Swimlane: mỗi vai trò/hệ thống một làn — bước nào nằm làn nào thì bên đó chịu trách nhiệm
- Mọi nhánh lỗi phải vẽ ra: timeout, từ chối, hết hàng — nhánh nào không vẽ = chưa nghĩ tới

**ERD:**
- Hình chữ nhật: thực thể — liệt kê thuộc tính, gạch chân khóa chính
- Đường nối ghi lực lượng (1-n, n-n) ở cả hai đầu
- Thuộc tính nào chưa rõ kiểu/dữ liệu thì đánh dấu `?` — không đoán

**State diagram:**
- Mỗi trạng thái là một ô; mũi tên ghi **sự kiện gây chuyển** ("khách thanh toán", "quá hạn 24h")
- Trạng thái nào không có đường vào = không bao giờ tới được → xóa hoặc sửa luồng

---

## 3. Quy tắc

- ☐ Not done — **BT-FL-01:** Mỗi tính năng có user flow + luồng nghiệp vụ (nếu đụng ≥2 bên) **trước** khi viết đặc tả chi tiết. File `.drawio` lưu trong repo dự án, có version.
- ☐ Not done — **BT-FL-02:** Mọi flow phải có **happy path + ít nhất 2 nhánh lỗi**. Flow chỉ có đường thẳng là flow chưa xong.
- ☐ Not done — **BT-FL-03:** ERD được Data review và ký trước khi viết migration. Schema đổi thì ERD đổi trước, migration theo sau — không làm ngược.
- ☐ Not done — **BT-FL-04:** Luồng booking/thanh toán/đăng ký phải vẽ **end-to-end từ click đầu đến trạng thái cuối**, đối chiếu từng bước với code thật (tránh lỗi kiểu CTA gửi param nhưng không consumer như F-034 NhaTrangTour).
- ☐ Not done — **BT-FL-05:** Sơ đồ review cùng BA + Data + FE/BE liên quan; người review ký tên vào file trước khi sang vòng build.

---

## 4. Bằng chứng bàn giao

- File `.drawio` gốc trong repo + bản export để review.
- Checklist: happy path / nhánh lỗi / swimlane đủ vai trò / ERD khớp schema / state có đường vào-ra đầy đủ.
- Biên bản review có chữ ký (tên) của BA + Data + bên thực thi.
