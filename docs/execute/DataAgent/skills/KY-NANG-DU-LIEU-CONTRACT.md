# Kỹ năng Data — hợp đồng và tính đúng dữ liệu

Rút từ `databases`, `namingRules`, `dataFlow` trong [ba.yaml](../../../../-old/references/Btalk-skills-2026-10-07/ba.yaml), nhóm BE về dữ liệu trong [be-dev.yaml](../../../../-old/references/Btalk-skills-2026-10-07/be-dev.yaml) và kiểm chứng [qc.yaml](../../../../-old/references/Btalk-skills-2026-10-07/qc.yaml). Nguồn không có Data Agent riêng; phần dưới là chuyển trách nhiệm sang Data, không sao chép schema trading. Đọc [nền tảng chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html).

- ☐ Not done — **BT-DATA-01:** Lập data dictionary theo schema thực tế: key/tenant, tên/kiểu, đơn vị, timezone, null/default, constraint/quan hệ, nguồn và chủ sở hữu. Chốt chuyển đổi DB→API→FE ở một nơi; ví dụ decimal→percentage chỉ áp dụng khi contract yêu cầu.
- ☐ Not done — **BT-DATA-02:** Chọn transaction, khóa/constraint, index và cách cập nhật theo bất biến và truy vấn; kiểm thử duplicate, concurrent update, retry và dữ liệu thiếu/sai. UPSERT hoặc ID xác định chỉ dùng khi đúng semantics, không áp mọi bảng.
- ☐ Not done — **BT-DATA-03:** Chuẩn bị migration có version, chạy lại an toàn theo kế hoạch, tương thích với bản ứng dụng và phương án phục hồi; import/export có format/version và kiểm tra số lượng/tính toàn vẹn/tenant. Data xác minh dữ liệu, Platform vận hành thao tác và recovery.
- ☐ Not done — **BT-DATA-04:** Cùng BE chứng minh luồng nguồn→xử lý→lưu→đọc/API; cùng QC/Security kiểm chứng quyền, tenant và chính sách retention/redaction. Không dùng dữ liệu nhạy cảm thật trong fixture hoặc artifact khi chưa có căn cứ sử dụng.

**Bằng chứng bàn giao:** schema/migration commit, contract, dataset phù hợp, kết quả constraint/concurrency và xác minh sau migration/restore. Giữ 2 vòng Data; cổng và RPO/RTO theo [SaaS readiness](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html).
