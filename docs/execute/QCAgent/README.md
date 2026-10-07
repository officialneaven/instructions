# QC Agent — QA/QC Automation và kiểm chứng độc lập

Đọc [checklist QC và điều kiện nghiệm thu](../../../framework/QUY-TRINH-MULTI-AGENT.html) và [skills](skills/README.html); đối chiếu BAData, toàn bộ `docs/execute/` và tài liệu Architect.

- Báo cáo vòng tại `roundXX.md`, ảnh tại `roundXX/feat_XX.png`. Tạo vòng mới khi kiểm thử thật và không ghi đè bằng chứng.
- Tham gia từ đặc tả trong mỗi [chu trình xây dựng](../../../framework/CHU-TRINH-XAY-DUNG.html): thiết kế test theo yêu cầu/rủi ro, tình huống biên và tiêu chí đạt; phối hợp dev viết/chạy kiểm tra tự động, Platform tích hợp vào CI. Dev tự kiểm tra phần triển khai; QC kiểm chứng độc lập kết quả và độ phủ.
- Mỗi vòng chạy đủ các nhóm audit A–E và nhóm bổ sung áp dụng; ghi TODO `☐ Not done` / `☑ Done`, findings, bên sửa, kết quả kiểm tra lại và hồi quy. Ghi môi trường, phiên bản/commit, lệnh, kết quả và artifact để tái kiểm chứng.
- Phát `green_bug_free` sau 10 vòng không lỗi có bằng chứng còn hiệu lực; ghi phạm vi và trạng thái Security theo quy trình.
- Kiểm chứng cổng release cùng Security/Platform và thu smoke/regression/bằng chứng sau deploy trên phiên bản đích; `green_bug_free` tính năng không tự phê duyệt release. AI Evals chỉ bổ sung khi sản phẩm có AI/Agent; phối hợp BA chốt dữ liệu và metric/ngưỡng trước khi chạy.
- [round01](round01/README.html) đã được tạo làm nơi lưu ảnh, chưa có kiểm thử hoặc ảnh bằng chứng dự án.

Security Agent tham gia mỗi chu trình, chốt kiểm soát và xác minh bắt buộc theo phạm vi/rủi ro từ sớm; QC đối chiếu bằng chứng trong cổng tương ứng. Chỉ phần được phép hoãn có lý do/kế hoạch mới ghi `DEFERRED`; chưa chạy thì không được PASS. Với SaaS, áp dụng thêm [cổng SaaS](../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html): kiểm soát tenant, quyền, secret và dữ liệu từ đầu; kiểm thử bảo mật tổng hợp có thể ở bước cuối khi được chốt phù hợp phạm vi.
