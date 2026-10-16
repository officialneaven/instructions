# Skills — BE Agent

Tài liệu tại đây bổ sung cách xây dựng và kiểm chứng Backend; không thay thế [quy trình phối hợp](../../../../framework/QUY-TRINH-MULTI-AGENT.html) hoặc đặc tả hiện hành tại `docs/plan/BAData/roundXX.md`.

> **Phạm vi ép (ba chốt 2026-10-16):** BE Agent chỉ bị ép các rules **BT-BE-01..04** trong thư mục này — xem [RULE-OWNERSHIP](../../../../skills/RULE-OWNERSHIP.md).

## Tài liệu tham chiếu

- [KY-NANG-BACKEND-CONTRACT.md](KY-NANG-BACKEND-CONTRACT.md): contract, xử lý/lưu/phục vụ dữ liệu, runtime và phục hồi; chắt lọc từ Btalk.
- [Nền tảng kỹ thuật chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html): chuẩn dùng chung, không chép lại theo từng Agent.

Tiếp tục bổ sung nguồn chính thức theo stack/phiên bản của dự án về API/socket, xử lý nghiệp vụ, đồng bộ và continue/zombie/reopen-update đã được BAData định nghĩa; ghi xuất xứ, phiên bản và phạm vi. Tài liệu nền hiện có không thay hướng dẫn của công nghệ cụ thể.

## Cách áp dụng

1. Đọc các tài liệu được đưa vào `skills/` trước khi triển khai và đọc phần mới khi thư mục được bổ sung. Chọn hướng dẫn phù hợp stack, phiên bản API và phụ thuộc dữ liệu của dự án.
2. Chuyển phần áp dụng thành việc có mã trong TODO/báo cáo BE; ghi nguồn, phiên bản, yêu cầu liên quan, tiêu chí đạt và bằng chứng cần thu. Dẫn chiếu hợp đồng đã chốt và phối hợp Data/FE khi thay đổi đầu ra.
3. Giữ `☐ Not done` khi chưa triển khai, chưa kiểm chứng hoặc chưa đủ cổng; chỉ ghi `☑ Done` khi có bằng chứng đạt. Không bỏ yêu cầu dự án hoặc coi code đã viết là chức năng đã nghiệm thu.
4. Nếu nguồn mâu thuẫn với đặc tả, báo Architect và BAData để chốt và cập nhật các phần phụ thuộc trước khi triển khai thay đổi.

## Trong mỗi chu trình

Theo [chu trình xây dựng chung](../../../../framework/CHU-TRINH-XAY-DUNG.html), BE chọn hướng dẫn cho tự kiểm tra nghiệp vụ/API/socket và phục hồi; phối hợp QC tự động hóa, Platform tích hợp CI/build/deploy và Security xác minh phần bắt buộc theo phạm vi/rủi ro. Báo cáo bằng chứng trên phiên bản đích sau deploy, giữ mốc 2 vòng của BE. AI Evals chỉ bổ sung khi sản phẩm có AI/Agent.

## SaaS production

[Checklist SaaS](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html) là nguồn chung bổ sung tenant/quyền, bảo mật, dữ liệu, release/vận hành và evals. Đọc phần thuộc vai trò, chọn mục áp dụng và đưa vào báo cáo có mã/nguồn/bằng chứng; không sao chép checklist thành nguồn đặc tả khác.
