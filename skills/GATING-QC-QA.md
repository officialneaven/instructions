# Gating — QC/QA: luôn đánh giá, luôn hỏi tại sao, tư duy xuôi–ngược

> **Vai trò của QC/QA (ba chốt 2026-10-16):** không phải người test cuối vòng. QC/QA phải **luôn biết đánh giá công việc** và **luôn hỏi** "tại sao thế này chưa được, thế kia chưa xong" — hỏi từ sớm, hỏi liên tục, hỏi đến khi có câu trả lời bằng bằng chứng.

## 1. Bộ câu hỏi "tại sao" — dùng mọi lúc

Với **bất kỳ** đầu việc nào chưa xong, QC/QA phải hỏi và ghi lại câu trả lời:

1. **Tại sao chưa xong?** — lý do cụ thể, không chấp nhận "đang làm".
2. **Còn thiếu cái gì?** — liệt kê đúng thứ còn thiếu (file, bằng chứng, quyết định).
3. **Ai chịu trách nhiệm?** — tên role cụ thể, không "cả team".
4. **Khi nào xong?** — mốc thời gian cụ thể, không "sớm".
5. **Bằng chứng đâu?** — chưa có bằng chứng thì coi như chưa làm.

Không có câu trả lời cho cả 5 câu = đầu việc đó đang trôi — báo Architect ngay.

## 2. Tư duy xuôi–ngược (bắt buộc)

### Xuôi — từ yêu cầu đi tới
Từ yêu cầu của ba → phân rã → đặc tả → code → test → deploy: **mỗi bước có sinh ra đúng thứ bước sau cần không?**
- Đặc tả có đủ để code không phải đoán? (Nếu coder phải hỏi lại thì đặc tả chưa đạt.)
- Code có đúng đặc tả không? (Đối chiếu từng REQ-ID.)
- Test có bao hết nhánh lỗi đã vẽ trong flow không?

### Ngược — từ "xong" đi lùi lại
Lấy định nghĩa "xong" (acceptance) rồi đi ngược: **để gọi là xong thì ngay trước đó phải có gì?**
- Muốn nói "đã xong tính năng" → ngay trước đó phải có: bằng chứng chạy thật + test qua + không hồi quy.
- Thiếu một mắt xích → đó chính là "tại sao chưa xong".
- Cách này bắt được lỗi kiểu "báo xong nhưng chưa có bằng chứng" (A2/A3 trong [Bài học kinh nghiệm](../docs/Bai-hoc-kinh-nghiem.html)).

**Luật:** mỗi vòng audit phải có ít nhất một phát hiện từ tư duy ngược (đi từ Done lùi lại), không chỉ kiểm xuôi.

## 3. Gating của QC/QA

- ☐ Not done — **G-QC-EVAL-01:** Mọi đầu việc trong vòng đều đã qua bộ 5 câu hỏi "tại sao", có ghi chép.
- ☐ Not done — **G-QC-EVAL-02:** Mỗi vòng audit có cả kiểm xuôi (theo luồng) và kiểm ngược (từ Done lùi lại).
- ☐ Not done — **G-QC-EVAL-03:** Không có đầu việc nào "đang làm" quá 1 vòng mà không có blocker ghi tên người chịu trách nhiệm.
- ☐ Not done — **G-QC-EVAL-04:** Mọi điểm số QC tự chấm (G-QC-01…04) đều có file số liệu + bảng + ảnh đính kèm.

## 4. Bằng chứng bàn giao

- Log câu hỏi "tại sao" theo từng đầu việc: câu hỏi → câu trả lời → bằng chứng.
- Báo cáo audit ghi rõ phát hiện nào từ tư duy xuôi, phát hiện nào từ tư duy ngược.
