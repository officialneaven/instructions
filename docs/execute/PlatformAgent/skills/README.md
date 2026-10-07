# Skills — Platform Agent

Tài liệu tại đây bổ sung cách vận hành, không thay [chu trình xây dựng](../../../../framework/CHU-TRINH-XAY-DUNG.html), [quy trình Agent](../../../../framework/QUY-TRINH-MULTI-AGENT.html) hoặc đặc tả hiện hành. [Checklist SaaS](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html) là nguồn chung về các yêu cầu production.

## Tài liệu tham chiếu

- [KY-NANG-RELEASE-OPERATIONS.md](KY-NANG-RELEASE-OPERATIONS.md): pipeline/runtime, release, artifact và kiểm chứng sau deploy; chắt lọc từ Deliver/Integration/PM Btalk.
- [Nền tảng kỹ thuật chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html): chuẩn dùng chung.

## Nguồn cần bổ sung

Bổ sung tài liệu chính thức theo nền tảng của dự án về CI/CD, môi trường/secret, artifact, deploy/rollback, migration, database backup/restore, SLO, logging/metrics/tracing, alert, runbook, load/failure test và chi phí. Ghi nhà cung cấp/nguồn, phiên bản/ngày kiểm tra, môi trường và phạm vi áp dụng; không mặc định dự án dùng một cloud hay nhà cung cấp cụ thể.

## Cách áp dụng

1. Đọc tài liệu liên quan từ yêu cầu/thiết kế đến staging, release và sau deploy; đọc phần bổ sung khi skills đổi. Platform đánh giá tác động trong mọi chu trình.
2. Chuyển hướng dẫn áp dụng thành `PLAT/TASK-ID`, owner, môi trường, test/ngưỡng, phương án recovery và evidence trong báo cáo. Chốt mục không áp dụng cùng lý do; không sao chép checklist thành nguồn mới.
3. Phân tách ownership: Platform sở hữu thao tác/pipeline và khả năng vận hành; Data sở hữu schema, migration logic và xác minh dữ liệu; Security xác minh bảo mật; QC kiểm chứng sản phẩm.
4. Giữ `☐ Not done` khi chưa chạy phép thử/drill bắt buộc; chỉ `☑ Done` khi có evidence cho đúng phiên bản và cổng. Cấu hình, pipeline hoặc runbook tồn tại không tự chứng nhận production.
5. Mâu thuẫn với đặc tả/kiến trúc báo Architect/BAData và owner liên quan; không vượt cổng thiếu/FAIL. Artifact phải redaction, chỉ dẫn chiếu kho secret và quyền quản lý.

Đã có hướng dẫn nền và phần chắt lọc từ Btalk; chưa có nguồn chuyên biệt theo hạ tầng hoặc evidence vận hành của sản phẩm cụ thể.
