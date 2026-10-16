# Kỹ năng BA — Phân rã & mở rộng yêu cầu (v2)

> **Vấn đề gốc (ba Danny đánh giá 2026-10-16):** con thiếu khả năng phân rã và mở rộng yêu cầu — ba nói một câu, con hiểu mặt chữ rồi làm, đến lúc sai mới lộ ra những điều "đáng lẽ phải hỏi từ đầu".
> **v2 (revise 2026-10-16 từ phản biện ChatGPT):** 6 nhóm là nền tốt nhưng **thiếu 6 chiều** cho việc phức tạp (hệ thống hiện tại, thất bại, chất lượng, tích hợp, vận hành, quyết định). Quy tắc "tối đa 3 câu hỏi" là **ràng buộc tùy tiện** — thay bằng câu hỏi **xếp theo rủi ro**. Thêm 3 thứ còn thiếu: (1) phân biệt **fact / đề xuất / quyết định** (không phải cái gì ghi ra cũng được phép code theo); (2) **giải quyết mâu thuẫn** (tài liệu A nói được, API B nói không — ai thắng?); (3) **đầy đủ = kiểm thử được** (yêu cầu không có acceptance đo được thì chưa phải yêu cầu).
> **Nguyên tắc giữ nguyên:** Yêu cầu của ba là **đầu vào thô**, không phải đặc tả. Việc của BA là biến một câu nói thành một cây yêu cầu đầy đủ.

---

## 1. Phân rã — từ 1 câu thành 12 nhóm (v2)

Với **mọi** yêu cầu, kể cả câu ngắn như "làm trang đặt tour", trả lời đủ 12 nhóm trước khi động tay:

| # | Nhóm | Câu hỏi | Ví dụ ("trang đặt tour") |
|---|---|---|---|
| 1 | **Ai** | Ai dùng? mấy vai trò? quyền gì? | Khách lẻ, admin, chủ tour |
| 2 | **Cái gì** | Thực thể + hành động cụ thể? | Booking(tour, ngày, số khách, liên hệ) — tạo/sửa/hủy |
| 3 | **Dữ liệu** | Trường nào, kiểu gì, bắt buộc? vòng đời? | tên, SĐT (bắt buộc), ghi chú (tùy chọn); lưu trữ/bảo mật |
| 4 | **Luật** | Ràng buộc nghiệp vụ? trạng thái chuyển thế nào? | Hủy <3 ngày phí 30% (B-064); Draft → Xác nhận → Hủy |
| 5 | **Xong** | Acceptance **đo được + kiểm thử được**? | Đặt xong trong 3 bước, có mã booking, SMS xác nhận |
| 6 | **Không làm** | Non-goal là gì? | Không thanh toán online ở P0, không đa tiền tệ |
| 7 | **Hiện trạng** | Hệ thống hiện tại có gì? phụ thuộc gì? nguồn sự thật là đâu? | Đã có API tour chưa? service nào sở hữu trạng thái booking? |
| 8 | **Thất bại** | Lỗi, recovery, retry, conflict, luồng ngược? | Mất mạng giữa chừng? double-click tạo 2 booking? hủy/hoàn tiền? |
| 9 | **Chất lượng** | a11y, responsive, hiệu năng, bảo mật? | Dùng được không cần chuột? target 44px? |
| 10 | **Tích hợp** | API, events, bên thứ ba? | SMS gateway, payment provider, webhook? |
| 11 | **Vận hành** | Log, metrics, rollout, migration, rollback? | Booking cũ migrate thế nào? lỗi thì phát hiện ra sao? |
| 12 | **Quyết định** | Câu hỏi mở, giả định, bằng chứng, owner, trạng thái? | Xem mục 4 |

Nhóm nào trả lời "không rõ" → ghi thành **câu hỏi xếp theo rủi ro** (mục 3), không tự đoán.

---

## 2. Mở rộng — những điều ba không nói nhưng phải có

Sau phân rã, mở rộng mỗi nhóm bằng 4 hướng:

1. **Edge case:** số khách = 0? ngày trong quá khứ? tên có ký tự đặc biệt?
2. **Failure mode:** mất mạng giữa chừng? SMS không gửi được? double-click tạo 2 booking?
3. **Luồng ngược:** hủy, sửa, hoàn tiền — tính năng nào có "tạo" thì phải có "hủy/sửa" hoặc ghi rõ non-goal.
4. **Quyền & lạm dụng:** ai được xem/sửa dữ liệu của ai? chống spam/form rác thế nào?

Mỗi hướng cho ra thêm yêu cầu con hoặc ghi vào rủi ro — không để "tính sau".

**Đầy đủ = kiểm thử được.** "Admin quản lý đơn đặt" chưa phải yêu cầu. Viết lại dạng:

```yaml
requirement:
  id: REQ-BOOK-017
  title: Hủy đơn đặt
actor:
  role: admin
preconditions:
  - đã đăng nhập
  - đơn ở trạng thái được phép hủy
acceptance:
  - hủy hợp lệ thành công và được ghi audit
  - hủy không quyền bị từ chối 403
  - request trùng không hủy 2 lần
```

---

## 3. Hỏi lại — xếp theo rủi ro, không đếm số câu (v2)

Thay quy tắc "tối đa 3 câu" (tùy tiện) bằng chính sách câu hỏi theo rủi ro:

| Mức rủi ro | Ví dụ | Cách xử lý |
|---|---|---|
| Thấp | Bo góc card mặc định | Áp dụng token chuẩn đã document, không hỏi |
| Trung bình | Số item mặc định mỗi trang | Đề xuất lựa chọn, ghi lại quyết định |
| Cao | Quyền export toàn bộ dữ liệu khách | **Bắt buộc** ba quyết định rõ ràng |
| Nghiêm trọng | Thu tiền trùng, xóa hàng loạt, capture payment | **Block** việc liên quan cho đến khi có quyết định |

Nguyên tắc:
- Không hỏi khi đã có default an toàn và đảo ngược được.
- Gộp các câu hỏi liên quan thành **bộ quyết định** (decision set), mỗi câu kèm **đề xuất + lý do** để ba chỉ cần chốt — nhưng đề xuất phải được **gắn nhãn là đề xuất**, không bao giờ âm thầm biến giả định rủi ro thành yêu cầu.
- Ưu tiên câu hỏi tác động lớn + khó đảo ngược; dừng implementation phần bị ảnh hưởng khi quyết định nghiêm trọng chưa có; phần độc lập vẫn làm tiếp.
- Không hỏi những gì đã có trong memory/instruction/repo — hỏi lại cái đã ghi là lỗi C-lớp.
- "3 câu hỏi" chỉ là **ngân sách tương tác mềm** (đừng spam ba), không phải bảo chứng đầy đủ.

---

## 4. Phân biệt fact / đề xuất / quyết định + giải quyết mâu thuẫn (v2)

Không phải cái gì ghi ra cũng được phép code theo:

| Loại | Ý nghĩa | Được code theo không? |
|---|---|---|
| Observed | Code/hành vi hiện có | Chỉ làm bằng chứng hiện trạng |
| Required | Quy tắc nghiệp vụ đã duyệt | Được |
| Proposed | Đề xuất chờ duyệt | **Không** cho việc rủi ro/khó đảo ngược |
| Assumed | Suy luận chưa kiểm chứng | Chỉ cho việc rủi ro thấp + đảo ngược được |
| Contradicted | Có bằng chứng mâu thuẫn | **Không** cho đến khi giải quyết xong |
| Superseded | Đã bị quyết định mới thay thế | Không |

**Khi mâu thuẫn** (thiết kế nói khách được sửa email, API nói email immutable): ghi decision record — liệt kê bằng chứng các bên, các options, recommendation + rationale, người quyết định. Không tự chọn option "nhiều tính năng hơn". Block implementation phần phụ thuộc cho đến khi mâu thuẫn được giải quyết.

```yaml
decision:
  id: DEC-009
  topic: khach-sua-email
  status: proposed # → approved khi ba chốt
  evidence:
    - { ref: DESIGN-042, position: khach-duoc-sua }
    - { ref: API-017, position: immutable }
  recommendation: B # kèm rationale
  decided_by: ba
```

---

## 5. Truy vết — REQ-ID xuyên suốt (v2)

```
Yêu cầu thô (câu của ba)
  └─ REQ-001: 12 nhóm phân rã
       ├─ TASK-001a, TASK-001b… (owner, file/module)
       ├─ TEST-001a… (acceptance đo được)
       └─ DEC-001… (quyết định liên quan)
```

Vòng đời: Discovered → Analyzed → Decision-ready → Approved → Implemented → Verified (Blocked/Superseded/Rejected phải ghi rõ).

Traceability nhẹ: gắn REQ-ID ngay trong code/test kề bên:

```ts
// REQ-BOOK-017
test("từ chối hủy đơn không có quyền", async () => { /* ... */ });
```

Đổi yêu cầu → đổi REQ → đánh dấu task/test liên quan phải review lại. Không có REQ-ID thì không có task. Requirement bị đánh dấu "xong" bằng checkbox trong khi không có API contract hay UI test bao phủ là **xong giả**.

---

## 6. Quy tắc (v2)

- ☐ Not done — **BT-RQ-01:** Mọi yêu cầu đều có bảng phân rã **12 nhóm** trong BAData trước khi chia task.
- ☐ Not done — **BT-RQ-02:** Mỗi nhóm có ít nhất 1 edge case + 1 failure mode đã liệt kê, hoặc ghi rõ "không áp dụng vì…".
- ☐ Not done — **BT-RQ-03:** Non-goal được liệt kê tường minh — cái gì không làm mà không ghi ra thì mặc định là **phải làm**.
- ☐ Not done — **BT-RQ-04 (v2):** Câu hỏi cho ba được **xếp theo rủi ro**, có đề xuất kèm lý do và gắn nhãn đề xuất; câu hỏi rủi ro Cao/Nghiêm trọng bắt buộc có quyết định; không hỏi lại cái đã có trong tài liệu.
- ☐ Not done — **BT-RQ-05:** Mọi task/test gắn REQ-ID; mọi quyết định gắn DEC-ID; đổi REQ thì review lại chuỗi truy vết.
- ☐ Not done — **BT-RQ-06 (v2):** Mâu thuẫn giữa các nguồn được ghi decision record với owner; không code theo thông tin loại Contradicted.
- ☐ Not done — **BT-RQ-07 (v2):** Mọi yêu cầu nghiêm trọng đều có acceptance kiểm thử được (dạng mục 2).

---

## 7. Bằng chứng bàn giao

- Bảng phân rã 12 nhóm + danh sách mở rộng (edge/failure/luồng ngược/quyền) trong `docs/plan/BAData/roundXX.md`.
- Sơ đồ flow/ERD tương ứng (xem [KY-NANG-VE-FLOW-ERD](KY-NANG-VE-FLOW-ERD.html)).
- Decision register: câu hỏi đã hỏi ba, quyết định đã chốt, mâu thuẫn đã giải quyết — không còn điểm "không rõ" treo.

**Lịch sử revise:** v1 (2026-10-16) → v2 (2026-10-16): 6 nhóm → 12 nhóm; bỏ giới hạn 3 câu hỏi, thay bằng xếp rủi ro; thêm phân biệt fact/đề xuất/quyết định; thêm giải quyết mâu thuẫn; đầy đủ = kiểm thử được.
