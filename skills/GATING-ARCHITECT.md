# Gating — Architect: đánh giá và chấm điểm từng role

> **Vai trò của Architect (ba chốt 2026-10-16):** không chỉ điều phối — Architect phải **đánh giá và chấm điểm** công việc của từng role trong team và hệ thống. Điểm của Architect là điều kiện qua cổng.
> **Ép theo Agent (ba chốt 2026-10-16):** Architect chỉ chấm mỗi role trên **rules của chính role đó** — tra [RULE-OWNERSHIP](RULE-OWNERSHIP.html). Cấm dùng FE rules để chấm BA và ngược lại. Điểm dựa trên rule không thuộc về role bị chấm = chấm sai, phải hủy.

## 1. Thang điểm chung (áp dụng mọi role)

| Điểm | Mức | Nghĩa |
|---|---|---|
| 5 | Xuất sắc | Vượt yêu cầu, có sáng kiến cải thiện được ghi lại |
| 4 | Tốt | Đạt mọi tiêu chí, bằng chứng đầy đủ, không phải sửa |
| 3 | Đạt | **Mốc tối thiểu qua cổng** — đạt tiêu chí, bằng chứng đủ |
| 2 | Yếu | Thiếu tiêu chí hoặc bằng chứng không đủ — làm lại |
| 1 | Kém | Sai hướng hoặc không có bằng chứng — làm lại từ đầu |

**Luật:** điểm < 3 = không qua cổng. Điểm 3–4 cần ghi rõ "đạt nhưng còn gì có thể tốt hơn" để vòng sau cải thiện.

> Reconcile đề xuất ChatGPT #3 (2026-10-16, con quyết): **điểm 1–5 là diagnostic** (chẩn đoán chất lượng, định hướng cải thiện); **gates (pass/fail theo checklist cổng) mới quyết định release**. Điểm thấp không tự động block nếu gate đã pass có bằng chứng — nhưng điểm < 3 luôn kéo theo review lại gate.

> Ngữ nghĩa `green_bug_free` (2026-10-16, con quyết): không ai chứng minh được "không còn bug" bằng test hữu hạn — `green_bug_free` = **mọi cổng đã pass có bằng chứng + residual risks đã log + ba (human) chấp nhận release**. Giữ tên gọi của ba, sửa ngữ nghĩa cho trung thực.

## 2. Tiêu chí chấm từng role

### BA — đặc tả
- **G-BA-01:** Bảng phân rã 12 nhóm đầy đủ, không còn "không rõ" treo (xem [KY-NANG-PHAN-RA-MO-RONG-YEU-CAU](../docs/execute/BA/skills/KY-NANG-PHAN-RA-MO-RONG-YEU-CAU.html)).
- **G-BA-02:** Có user flow + luồng nghiệp vụ + ERD (nếu có dữ liệu), nhánh lỗi đã vẽ.
- **G-BA-03:** Acceptance đo được cho mọi yêu cầu; non-goal liệt kê tường minh.
- **G-BA-04:** Mọi task/test gắn REQ-ID, truy vết được từ câu của ba tới test.

### Data — dữ liệu
- **G-DT-01:** ERD đã review, schema khớp ERD, migration idempotent. Ưu tiên **expand-contract** và forward-compatible thay vì rollback mù; rollback chỉ khi đã test + có backup và recovery plan (reconcile ENG-02, 2026-10-16).
- **G-DT-02:** Không có dữ liệu giả trong luồng chính; dữ liệu mẫu ghi rõ là mẫu.
- **G-DT-03:** Contract dữ liệu (kiểu, null/default, đơn vị) đã chốt với BE/FE.

### BE — backend
- **G-BE-01:** API đúng contract đã chốt; error envelope nhất quán.
- **G-BE-02:** Idempotency cho mọi thao tác tạo/sửa tiền (booking, thanh toán, hóa đơn).
- **G-BE-03:** Phân quyền đúng: không lộ dữ liệu của tenant/user khác.
- **G-BE-04:** Log đủ để truy vết một request từ đầu tới cuối.

### FE — frontend
- **G-FE-01:** Giá trị visual dùng chung qua design tokens theo [KY-NANG-DESIGN-TOKENS](../docs/execute/FEAgent/skills/KY-NANG-DESIGN-TOKENS.html) v2 (phân biệt quyết định thiết kế vs cơ học CSS; audit bằng AST lint).
- **G-FE-02:** Căn chỉnh đúng 3 luật v2 (gióng mép theo track, đối xứng padding–gap theo mức quan hệ, nhịp dọc phân cấp), verify theo ma trận (viewport × container × content × state × text × theme).
- **G-FE-03:** Mobile parity: cái gì hiện trên PC thì mobile cũng thấy (cấm `display:none` giấu nội dung quyết định).
- **G-FE-04:** Touch target ≥44px; console sạch theo chuẩn CONSOLE_CLEAN.

### QC / QA — kiểm thử
- **G-QC-01:** Đủ 10 vòng theo [quy trình QC](../docs/execute/QCAgent/skills/QUY-TRINH-AUDIT-THEO-VONG.html); mỗi vòng có audit + fixReport.
- **G-QC-02:** Mọi kết luận truy được về file số liệu + bảng + ảnh chụp thật (không kết luận bằng đọc code).
- **G-QC-03:** Hồi quy: vòng N+1 verify fixReport của vòng N.
- **G-QC-04:** Áp dụng [tư duy QC/QA](GATING-QC-QA.html): hỏi "tại sao chưa xong" từ sớm, không đợi cuối.

### Security — bảo mật
- **G-SE-01:** Mọi cổng G1/G2/G3 có review bảo mật theo phạm vi/rủi ro.
- **G-SE-02:** Không có credential/secret trong code, log, báo cáo.
- **G-SE-03:** Mọi giả định "client không spoof được" đều phải có chứng minh.

### Platform — vận hành
- **G-PL-01:** Build/test/migration/deploy bằng lệnh thật đã ghi lại, chạy lại được.
- **G-PL-02:** Production và staging tách bạch; deploy production chỉ khi có duyệt rõ ràng.
- **G-PL-03:** Backup/restore đã kiểm chứng, không chỉ "có script".

### Architect — tự chấm (ba là người chấm cuối)
- **G-AR-01:** Mọi role đã được chấm điểm có bằng chứng trước khi qua cổng.
- **G-AR-02:** Tracker HTML được cập nhật liên tục, không để trạng thái cũ quá 1 vòng.
- **G-AR-03:** Blocker nào quá 2 vòng chưa xong thì phải leo thang báo ba kèm phương án.

## 3. Quy trình chấm điểm

1. Role **tự chấm** theo tiêu chí trên, đính kèm bằng chứng, ghi vào tracker.
2. Architect **chấm độc lập** — không nhìn điểm tự chấm trước.
3. Lệch >1 bậc giữa tự chấm và Architect chấm → cả hai cùng review lại bằng chứng.
4. Điểm chốt + bằng chứng ghi vào [STATUS-TRACKER](STATUS-TRACKER.html). Điểm không có bằng chứng = chưa chấm.

## 4. Bằng chứng bàn giao

- Tracker HTML có đầy đủ điểm từng role, từng tiêu chí, link bằng chứng.
- Mọi điểm < 3 có ghi rõ yêu cầu làm lại và đã verify lại ở vòng sau.
