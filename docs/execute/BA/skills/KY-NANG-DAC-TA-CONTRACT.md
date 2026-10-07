# Kỹ năng BA — đặc tả đủ để thực thi

Nguồn: [ba.yaml](../../../../-old/references/Btalk-skills-2026-10-07/ba.yaml) và phần BA trong [qc.yaml](../../../../-old/references/Btalk-skills-2026-10-07/qc.yaml). Áp dụng cùng [nền tảng chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html); BAData vẫn là nguồn đặc tả duy nhất.

- ☐ Not done — **BT-BA-01:** Với mỗi tính năng, chốt **Goal / Constraints / Output / Failure**: nhu cầu người dùng, phạm vi, đầu ra nhìn thấy/thao tác được, điều kiện thất bại và acceptance đo được. Ghi nguồn dữ liệu có sẵn hoặc cần bổ sung; không nhận các trạng thái DONE/roadmap của Btalk làm trạng thái dự án mới.
- ☐ Not done — **BT-BA-02:** Chia task theo kết quả có thể kiểm chứng, gắn `REQ-ID`, owner, file/module thực tế, phụ thuộc, rủi ro và bên nhận. Khảo sát reuse trước khi đề xuất module/dependency mới; Architect chốt dependency và kỹ thuật.
- ☐ Not done — **BT-BA-03:** Phối hợp BE/Data chốt contract: method/path hoặc event, quyền/tenant, request/response, tên/kiểu/đơn vị trường, null/default, pagination, validation/error, version và ví dụ. FE/QC xác nhận đủ để triển khai/kiểm thử; không tự đổi contract sau bàn giao.
- ☐ Not done — **BT-BA-04:** Chốt mức phức tạp bằng tác động và độ bất định; acceptance nối test/evidence từ đầu. Rà soát đầy đủ luồng lỗi, dữ liệu và giao diện; phần thiếu ghi blocker, không dùng câu “xử lý phù hợp” làm đặc tả.

**Bằng chứng bàn giao:** BAData có phiên bản, task/contract và acceptance; QC/Security/Platform đã review phần liên quan. Giữ 5 vòng BAData; các công việc build/deploy của tài liệu nguồn do Platform thực hiện theo [chu trình](../../../../framework/CHU-TRINH-XAY-DUNG.html).
