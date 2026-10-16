# Skills — Data Agent

Tài liệu tại đây bổ sung cách triển khai và kiểm chứng dữ liệu; không thay thế [quy trình phối hợp](../../../../framework/QUY-TRINH-MULTI-AGENT.html) hoặc đặc tả hiện hành tại `docs/plan/BAData/roundXX.md`.

> **Phạm vi ép (ba chốt 2026-10-16):** Data Agent chỉ bị ép các rules **BT-DATA-01..04** trong thư mục này — xem [RULE-OWNERSHIP](../../../../skills/RULE-OWNERSHIP.md).

## Tài liệu tham chiếu

- [KY-NANG-DU-LIEU-CONTRACT.md](KY-NANG-DU-LIEU-CONTRACT.md): data dictionary, bất biến, migration/import/export và kiểm chứng; rút từ BA/BE/QC Btalk vì nguồn chưa có Data Agent riêng.
- [Nền tảng kỹ thuật chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html): chuẩn dùng chung, không chép lại theo từng Agent.

Tiếp tục bổ sung nguồn chính thức theo database/phiên bản dự án về schema, key/quan hệ/ràng buộc, migration, toàn vẹn dữ liệu, import/export và hợp đồng với BE/FE; ghi xuất xứ, phiên bản và phạm vi. Tài liệu nền không thay hướng dẫn của database cụ thể.

## Cách áp dụng

1. Đọc các tài liệu được đưa vào `skills/` trước khi triển khai và đọc phần mới khi thư mục được bổ sung. Chọn hướng dẫn phù hợp database và phiên bản schema đang dùng.
2. Chuyển phần áp dụng thành việc có mã trong TODO/báo cáo Data Agent; ghi nguồn, phiên bản, yêu cầu liên quan, tiêu chí đạt và bằng chứng cần thu. Dẫn chiếu đặc tả và thống nhất hợp đồng dữ liệu với BE/FE.
3. Giữ `☐ Not done` khi chưa triển khai, chưa kiểm chứng hoặc chưa đủ cổng; chỉ ghi `☑ Done` khi có bằng chứng đạt. Không bỏ yêu cầu dữ liệu của dự án vì tài liệu skills chưa bao quát.
4. Nếu nguồn mâu thuẫn với đặc tả, báo Architect và BAData để chốt và cập nhật các phần phụ thuộc trước khi triển khai thay đổi.

## Trong mỗi chu trình

Theo [chu trình xây dựng chung](../../../../framework/CHU-TRINH-XAY-DUNG.html), Data chọn hướng dẫn phù hợp để thiết kế/kiểm tra schema, migration và tính đúng đắn, phối hợp QC tự động hóa các case dữ liệu. Security chốt kiểm soát bắt buộc theo phạm vi/rủi ro; Platform vận hành migration/backup/restore và Data kiểm chứng dữ liệu sau triển khai/phục hồi. Dẫn về báo cáo hiện hành, giữ mốc 2 vòng của Data.

## SaaS production

[Checklist SaaS](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html) là nguồn chung bổ sung tenant/quyền, bảo mật, dữ liệu, release/vận hành và evals. Đọc phần thuộc vai trò, chọn mục áp dụng và đưa vào báo cáo có mã/nguồn/bằng chứng; không sao chép checklist thành nguồn đặc tả khác.
