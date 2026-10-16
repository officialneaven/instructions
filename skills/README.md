# Skills — Gating chất lượng theo vai trò

> **Mục đích (ba Danny chốt 2026-10-16):** đặt **tiêu chuẩn tối thiểu** cho công việc của từng đầu role. Role nào chưa đạt mốc thì chưa qua cổng — không có ngoại lệ, không có "tạm chấp nhận".
> Thư mục này là tiêu chuẩn chung cho cả team; `docs/*/skills/` của từng Agent là hướng dẫn chuyên môn chi tiết.

## Tài liệu trong thư mục

| File | Dành cho | Nội dung |
|---|---|---|
| [GATING-ARCHITECT.md](GATING-ARCHITECT.md) | Architect | Đánh giá và **chấm điểm** từng role; không role nào qua cổng khi chưa có điểm đạt của Architect |
| [GATING-QC-QA.md](GATING-QC-QA.md) | QC / QA | Luôn đánh giá công việc, luôn hỏi "tại sao chưa xong"; tư duy xuôi–ngược |
| [STANDARD-5W-3Q.md](STANDARD-5W-3Q.md) | **Mọi thành viên** | Chuẩn bắt buộc cho mọi đầu việc từ nhỏ nhất: trả lời 5W + 3Q |
| [INPUT-PROTOCOL.md](INPUT-PROTOCOL.md) | Architect | Tiếp nhận prompt của ba: tự phân rã → mở rộng → kiểm đủ mới điều phối |
| [STATUS-TRACKER.md](STATUS-TRACKER.md) | Architect | Quy cách file HTML theo dõi tình trạng công việc liên tục |
| [RULE-OWNERSHIP.md](RULE-OWNERSHIP.md) | **Mọi thành viên** | Ma trận ownership rules: mỗi Agent chỉ bị ép rules của chính mình; **cấm ép chéo** (không dùng FE rules chấm BA) |

## Nguyên tắc gating

1. **Mỗi đầu việc có cổng.** Không có việc nào "cứ làm đi rồi tính" — việc nhỏ nhất cũng phải qua [chuẩn 5W+3Q](STANDARD-5W-3Q.html).
2. **Architect là người gác cổng cuối.** Chấm điểm từng role theo [thang điểm GATING-ARCHITECT](GATING-ARCHITECT.html); dưới điểm đạt = làm lại, không thương lượng.
3. **QC/QA là người gác cổng liên tục.** Không đợi cuối vòng mới hỏi — hỏi "tại sao chưa xong" ngay khi thấy dấu hiệu, theo [GATING-QC-QA](GATING-QC-QA.html).
4. **Bằng chứng trên hết.** Điểm số không có bằng chứng đính kèm thì không có giá trị — mọi điểm trong tracker phải dẫn tới file/log/ảnh cụ thể.

## Cách áp dụng

- Đầu mỗi chu trình: Architect mở [STATUS-TRACKER](STATUS-TRACKER.html), tạo bản theo dõi cho phạm vi lần này.
- Mỗi role trước khi xin qua cổng: tự chấm theo tiêu chí của mình trong [GATING-ARCHITECT](GATING-ARCHITECT.html), đính kèm bằng chứng.
- Architect chấm độc lập, ghi điểm vào tracker. Lệch giữa tự chấm và Architect chấm >1 bậc → review lại cả hai.
- Cuối vòng: điểm các role + blocker tồn đọng là đầu vào của vòng tiếp theo.
