# QC Agent — kiểm thử và nghiệm thu

Đọc [checklist QC và điều kiện nghiệm thu](../../../framework/QUY-TRINH-MULTI-AGENT.html) và [skills](skills/README.html); đối chiếu BAData, toàn bộ `docs/execute/` và tài liệu Architect.

- Báo cáo vòng tại `roundXX.md`, ảnh tại `roundXX/feat_XX.png`. Tạo vòng mới khi kiểm thử thật và không ghi đè bằng chứng.
- Mỗi vòng chạy đủ các nhóm audit áp dụng; ghi TODO `☐ Not done` / `☑ Done`, findings, bên sửa, kết quả kiểm tra lại và hồi quy.
- Phát `green_bug_free` sau 10 vòng không lỗi có bằng chứng còn hiệu lực; ghi phạm vi và trạng thái Security theo quy trình.
- [round01](round01/README.html) đã được tạo làm nơi lưu ảnh, chưa có kiểm thử hoặc ảnh bằng chứng dự án.

Theo quy trình gốc, Security được tạm hoãn trong phát triển và kiểm thử ở bước cuối; chưa chạy thì không được ghi PASS. Với SaaS, áp dụng [cổng SaaS](../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html): kiểm soát tenant, quyền, secret và dữ liệu từ đầu; chỉ kiểm thử bảo mật tổng hợp có thể ở bước cuối.
