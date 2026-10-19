# Protocol — Tiếp nhận prompt của ba (Architect điều phối)

> **Ba Danny chốt 2026-10-16:** prompt của ba nhập vào **chỉ là các yêu cầu cho Architect điều phối** — không phải mệnh lệnh thực thi ngay. Khi nhận một đầu công việc hay thông tin từ ba, Architect phải **tự phân rã** rồi **mở rộng** các đầu thông tin nhỏ đã phân rã, để xem ý ba như vậy **đã đủ chưa** rồi mới điều phối team.

## 1. Ba bước bắt buộc khi nhận prompt

### Bước 1 — Phân rã (decompose)
Biến prompt của ba thành các yêu cầu nguyên tử, mỗi yêu cầu qua bảng 6 nhóm của [KY-NANG-PHAN-RA-MO-RONG-YEU-CAU](../docs/execute/BA/skills/KY-NANG-PHAN-RA-MO-RONG-YEU-CAU.html):

```text
Prompt của ba
  ├─ Yêu cầu 1: [Ai / Cái gì / Dữ liệu / Luật / Xong / Không làm]
  ├─ Yêu cầu 2: [...]
  └─ Yêu cầu 3: [...]
```

Yêu cầu nào không phân rã được (quá mơ hồ) → đánh dấu `[MỜ]` — không được tự đoán nghĩa.

### Bước 2 — Mở rộng (expand)
Với **từng** yêu cầu đã phân rã, mở rộng 4 hướng:

1. **Edge case:** trường hợp biên nào ba chưa nói tới?
2. **Failure mode:** hỏng ở đâu thì sao?
3. **Luồng ngược:** có tạo thì có hủy/sửa không? Ba có nói non-goal không?
4. **Phụ thuộc:** cần role nào, cần quyết định nào của ba, cần dữ liệu gì?

### Bước 3 — Kiểm đủ (sufficiency check)
Trả lời câu hỏi: **"Ý ba như vậy đã đủ để team làm chưa?"**

- Đủ → lập kế hoạch điều phối, gắn [chuẩn 5W+3Q](STANDARD-5W-3Q.html) cho từng đầu việc, bắt đầu.
- Chưa đủ → tổng hợp thành **tối đa 3 câu hỏi mỗi đợt**, mỗi câu kèm **đề xuất + lý do** (theo C12), hỏi ba **trước** khi điều phối. Không hỏi lẻ tẻ nhiều đợt.

> Reconcile GOV-03 (2026-10-16): **3 là cỡ batch giao tiếp mỗi đợt, không phải giới hạn số quyết định được làm rõ.** Câu hỏi critical/blocker luôn được hỏi bất kể đã đủ 3 — tách đợt mới, không dồn.

## 2. Luật

- ☐ Not done — **G-IN-01:** Mọi prompt của ba đều có bản phân rã thành yêu cầu nguyên tử trước khi chia việc.
- ☐ Not done — **G-IN-02:** Mọi yêu cầu nguyên tử đều qua 4 hướng mở rộng, hoặc ghi rõ "không áp dụng vì…".
- ☐ Not done — **G-IN-03:** Không có đầu việc nào được tạo từ phần `[MỜ]` chưa làm rõ với ba.
- ☐ Not done — **G-IN-04:** Câu hỏi làm rõ gửi ba theo đợt (≤3 câu/đợt, có đề xuất); không hỏi rải rác. 3 là cỡ batch/đợt — câu hỏi critical/blocker luôn được hỏi, tách đợt mới khi vượt 3.

## 3. Ví dụ

```text
Prompt ba: "Điều kiện là dưới 5 tap là xong xuất hoá đơn"

[PHÂN RÃ]
- Y1: Ràng buộc UX — tối đa 4 tap cho luồng xuất hoá đơn chính
  - Ai: hộ kinh doanh dùng app · Cái gì: đếm tap từ mở app tới phát hành xong
  - Dữ liệu: định nghĩa "1 tap" = 1 lần chạm có chủ ý (không tính scroll)
  - Luật: vượt 5 tap = fail acceptance · Xong: ≥95% hoá đơn pilot <5 tap
  - Không làm: không áp dụng cho luồng sửa/xoá hoá đơn

[MỞ RỘNG Y1]
- Edge: tap nhầm quay lại có tính không? → Không, chỉ tính tap tiến tới
- Failure: parse sai phải sửa tay → tính thêm tap, vẫn phải <5
- Luồng ngược: không áp dụng (đây là ràng buộc, không phải tính năng tạo)
- Phụ thuộc: cần FE thiết kế luồng 4 tap trước khi chốt

[KIỂM ĐỦ] → Đủ. Điều phối FE làm tap-budget, QC đo ở pilot.
```

## 4. Bằng chứng

- File phân rã + mở rộng của mỗi prompt (lưu cùng báo cáo Architect của vòng).
- Log câu hỏi đã hỏi ba và quyết định chốt — không còn `[MỜ]` treo khi bắt đầu điều phối.

## 5. Chốt plan trước implementation trong Git

Áp dụng [GIT-01–08 của chu trình xây dựng](../framework/CHU-TRINH-XAY-DUNG.html#7-git-checkpoint-va-thuc-thi-cuon-chieu), nguồn chung cho phạm vi/ngoại lệ/fail/evidence. Kiểm repo/fetch/sync trước khi chốt plan; ba bước phân rã/mở rộng/kiểm đủ phía trên tạo đầu vào plan. Sau đó recheck plan thêm một lượt, đóng findings chặn, tạo branch mới, commit/push plan và xác minh remote rồi mới mở phần implementation đầu tiên.

Plan phải có thứ tự phần nhỏ, owner/file boundary, phụ thuộc và acceptance/checks từng phần. Architect chỉ mở một phần/TASK-ID implementation; kiểm/commit checkpoint xong mới giao phần tiếp theo, push theo contract. Review/phân tích chỉ hỗ trợ phần hiện tại, không là lý do mở nhiều implementation cùng lúc. Thay plan ảnh hưởng implementation phải cập nhật baseline theo GIT-08; không lặng lẽ sửa acceptance sau khi thấy kết quả.
