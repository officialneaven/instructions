# Kỹ năng Security — biến checklist thành phép thử

Chắt lọc `standards.security` S-01–06 của [qc.yaml](../../../../-old/references/Btalk-skills-2026-10-07/qc.yaml), [be-dev.yaml](../../../../-old/references/Btalk-skills-2026-10-07/be-dev.yaml) và [fe-dev.yaml](../../../../-old/references/Btalk-skills-2026-10-07/fe-dev.yaml). Nguồn không có Security Agent riêng; bổ sung tenant/auth/data theo [SaaS readiness](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html), không coi sáu nhãn là chuẩn bảo mật đầy đủ.

- ☐ Not done — **BT-SEC-01:** Với S-01, kiểm secret trong config/source/artifact/log, quyền truy cập và cách cấp/thu hồi; dùng kho secret, redaction và phiên bản cấu hình. Không chạy nguyên chính sách `allowlist: '*'` hoặc bật mọi quyền từ PM YAML; quyền tool/command phải theo task và ủy quyền thực tế.
- ☐ Not done — **BT-SEC-02:** Với S-02/03/05, kiểm luồng dữ liệu từ input tới DB/HTML/command/tool; truy vấn tham số, encoding/sanitize đúng ngữ cảnh, không thực thi input như mã/lệnh. Chạy tình huống tấn công phù hợp, giữ expected/actual và evidence đã redact.
- ☐ Not done — **BT-SEC-03:** Với S-04/06, kiểm cleanup/resource exhaustion, timeout/limit và CORS/origin/credential theo client thật; CORS không thay authorization. Kiểm hành động/tài nguyên tại server, revoke session, tenant chéo và dữ liệu nhạy cảm theo threat model.
- ☐ Not done — **BT-SEC-04:** Review dependency/tool và thay đổi ranh giới tin cậy từ thiết kế; finding gắn severity, scope/version, owner và phép thử sửa. Kiểm chứng độc lập, giữ cổng bắt buộc Not done nếu thiếu/FAIL; review/scan không tự thay kiểm thử hành vi.

**Bằng chứng bàn giao:** threat/permission matrix, phép thử, kết quả và recheck đúng release version; QC đối chiếu tích hợp. Chuẩn/rubric bảo mật do Security chọn theo rủi ro và nguồn chính thức; kiểm thử tổng hợp cuối không hoãn kiểm soát bắt buộc đầu chu trình.
