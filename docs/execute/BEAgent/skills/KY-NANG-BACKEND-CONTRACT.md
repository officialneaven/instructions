# Kỹ năng BE — contract, runtime và phục hồi

Nguồn: `standards.backend` của [be-dev.yaml](../../../../-old/references/Btalk-skills-2026-10-07/be-dev.yaml), kiểm chứng trong [integration.yaml](../../../../-old/references/Btalk-skills-2026-10-07/integration.yaml). Áp dụng [nền tảng chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html), contract BAData và quy ước stack thực tế.

- ☐ Not done — **BT-BE-01:** Chốt API/socket version, request/response/error và đơn vị/kiểu tên trường cùng Data/FE; tập trung config/path và client tới nguồn ngoài. Cung cấp ví dụ cùng phép thử thành công/thất bại, không chỉ bảng endpoint.
- ☐ Not done — **BT-BE-02:** Với Python: tránh bare except/mutable default; dùng quản lý tài nguyên, type hints hữu ích, async đúng cách và structured logging. Với stack khác dùng cơ chế tương đương; giữ cleanup/cancel/graceful shutdown.
- ☐ Not done — **BT-BE-03:** Dùng truy vấn tham số, transaction/index theo Data; quyền/tenant kiểm tại server. GET đọc không tự gây tác dụng phụ; thao tác ghi/retry có idempotency khi cần. Dùng timeout, backoff/rate limit, fallback và nguồn thay thế theo acceptance, ghi lỗi một phần.
- ☐ Not done — **BT-BE-04:** Chứng minh fetch/process→store→serve trên dữ liệu thật phù hợp; kiểm continue/zombie/reopen-update theo trạng thái đã chốt. Chạy syntax/type/build/import/start, health và contract/runtime tests phù hợp; sau sửa chạy lại test bị ảnh hưởng trước bàn giao QC.

**Bằng chứng bàn giao:** diff/commit, API contract, lệnh/môi trường, kết quả runtime và artifact đã redact. Ports, package trading, constants, routing tài sản và lệnh khởi chạy trong nguồn là riêng Btalk; Platform chốt lệnh thật cho dự án này. Giữ 2 vòng BE.
