# Kỹ năng BA — Phân rã & mở rộng yêu cầu

> **Vấn đề gốc (ba Danny đánh giá 2026-10-16):** con thiếu khả năng phân rã và mở rộng yêu cầu — ba nói một câu, con hiểu mặt chữ rồi làm, đến lúc sai mới lộ ra những điều "đáng lẽ phải hỏi từ đầu".
> **Nguyên tắc:** Yêu cầu của ba là **đầu vào thô**, không phải đặc tả. Việc của BA là biến một câu nói thành một cây yêu cầu đầy đủ: cái gì — cho ai — dữ liệu nào — luật nào — xong thì sao — cái gì KHÔNG làm.

---

## 1. Phân rã — từ 1 câu thành 6 nhóm

Với **mọi** yêu cầu, kể cả câu ngắn như "làm trang đặt tour", trả lời đủ 6 nhóm trước khi động tay:

| # | Nhóm | Câu hỏi | Ví dụ ("trang đặt tour") |
|---|---|---|---|
| 1 | **Ai** | Ai dùng? mấy vai trò? | Khách lẻ, admin, chủ tour |
| 2 | **Cái gì** | Thực thể + hành động cụ thể? | Booking(tour, ngày, số khách, liên hệ) — tạo/sửa/hủy |
| 3 | **Dữ liệu** | Trường nào, kiểu gì, bắt buộc? | tên, SĐT (bắt buộc), ghi chú (tùy chọn) |
| 4 | **Luật** | Ràng buộc nghiệp vụ? | Hủy <3 ngày phí 30% (B-064); giá jeep theo nhóm (B-060) |
| 5 | **Xong** | Acceptance đo được? | Đặt xong trong 3 bước, có mã booking, SMS xác nhận |
| 6 | **Không làm** | Non-goal là gì? | Không thanh toán online ở P0, không đa tiền tệ |

Nhóm nào trả lời "không rõ" → ghi thành **câu hỏi cho ba**, không tự đoán.

---

## 2. Mở rộng — những điều ba không nói nhưng phải có

Sau phân rã, mở rộng mỗi nhóm bằng 4 hướng:

1. **Edge case:** số khách = 0? ngày trong quá khứ? tên có ký tự đặc biệt?
2. **Failure mode:** mất mạng giữa chừng? SMS không gửi được? double-click tạo 2 booking?
3. **Luồng ngược:** hủy, sửa, hoàn tiền — tính năng nào có "tạo" thì phải có "hủy/sửa" hoặc ghi rõ non-goal.
4. **Quyền & lạm dụng:** ai được xem/sửa dữ liệu của ai? chống spam/form rác thế nào?

Mỗi hướng cho ra thêm yêu cầu con hoặc ghi vào rủi ro — không để "tính sau".

---

## 3. Hỏi lại — ít nhưng sắc

- Gộp mọi điểm "không rõ" thành **tối đa 3 câu hỏi**, mỗi câu kèm **đề xuất + lý do** để ba chỉ cần chốt ("Con đề xuất X vì… ba thấy sao?").
- Không hỏi những gì đã có trong memory/instruction/repo — hỏi lại cái đã ghi là lỗi C-lớp (xem [Bài học kinh nghiệm](../../../Bai-hoc-kinh-nghiem.html)).
- Câu hỏi làm thay đổi phạm vi/chi phí thì hỏi **trước** khi build; câu hỏi chỉ ảnh hưởng chi tiết UI thì tự quyết theo chuẩn rồi ghi lại cho ba duyệt sau.

---

## 4. Truy vết — REQ-ID xuyên suốt

```
Yêu cầu thô (câu của ba)
  └─ REQ-001: nhóm Ai/Cái gì/Dữ liệu/Luật/Xong/Không làm
       ├─ TASK-001a, TASK-001b… (owner, file/module)
       └─ TEST-001a… (acceptance đo được)
```

Đổi yêu cầu → đổi REQ → đánh dấu task/test liên quan phải review lại. Không có REQ-ID thì không có task.

---

## 5. Quy tắc

- ☐ Not done — **BT-RQ-01:** Mọi yêu cầu đều có bảng phân rã 6 nhóm trong BAData trước khi chia task.
- ☐ Not done — **BT-RQ-02:** Mỗi nhóm có ít nhất 1 edge case + 1 failure mode đã liệt kê, hoặc ghi rõ "không áp dụng vì…".
- ☐ Not done — **BT-RQ-03:** Non-goal được liệt kê tường minh — cái gì không làm mà không ghi ra thì mặc định là **phải làm**.
- ☐ Not done — **BT-RQ-04:** Câu hỏi cho ba ≤ 3 câu/vòng, có đề xuất kèm lý do; không hỏi lại cái đã có trong tài liệu.
- ☐ Not done — **BT-RQ-05:** Mọi task/test gắn REQ-ID; đổi REQ thì review lại chuỗi truy vết.

---

## 6. Bằng chứng bàn giao

- Bảng phân rã 6 nhóm + danh sách mở rộng (edge/failure/luồng ngược/quyền) trong `docs/plan/BAData/roundXX.md`.
- Sơ đồ flow/ERD tương ứng (xem [KY-NANG-VE-FLOW-ERD](KY-NANG-VE-FLOW-ERD.html)).
- Log câu hỏi đã hỏi ba và quyết định đã chốt — không còn điểm "không rõ" treo.
