# Skills — Architect Agent

Tài liệu tại đây bổ sung cách điều phối và rà soát; không thay thế [quy trình phối hợp](../../../../framework/QUY-TRINH-MULTI-AGENT.html), yêu cầu người dùng hoặc đặc tả BAData đã chốt.

> **Phạm vi ép (ba chốt 2026-10-16):** Architect chỉ bị ép các rules điều phối/gating của chính mình (LAP-10X, G-AR-*, BT-EX governance) — xem [RULE-OWNERSHIP](../../../../skills/RULE-OWNERSHIP.md).

## Tài liệu tham chiếu

- [ENGINEERING-BASELINE.md](ENGINEERING-BASELINE.md): chuẩn kỹ thuật dùng chung, chắt lọc một lần từ Btalk cho 8 vai trò.
- [KY-NANG-DIEU-PHOI-REVIEW.md](KY-NANG-DIEU-PHOI-REVIEW.md): onboarding, handoff, checkpoint và review kiến trúc.
- [QUY-TRINH-LAP-10X.md](QUY-TRINH-LAP-10X.md): rà soát tác vụ theo vòng, đối chiếu nguồn và xử lý holes/gaps.
- [MAU-LAP-10X.md](MAU-LAP-10X.md): mẫu ghi nhận từng vòng; phân biệt rà soát tài liệu với nghiệm thu tính năng.

## Cách áp dụng

1. Đọc tài liệu trong `skills/` trước khi lập kế hoạch và đọc phần mới mỗi khi thư mục được bổ sung. Chọn nội dung phù hợp mục tiêu, phụ thuộc và cổng bàn giao của dự án.
2. Chuyển phần áp dụng thành việc có mã trong TODO/kế hoạch Architect; ghi nguồn, phiên bản, Agent phụ trách, tiêu chí đạt và bằng chứng cần thu. Dẫn chiếu tài liệu thay vì chép lặp toàn bộ.
3. Theo dõi `☐ Not done` / `☑ Done` bằng kết quả và bằng chứng; chưa đủ cổng hoặc đang tạm hoãn thì giữ `☐ Not done`. Không bỏ yêu cầu dự án vì tài liệu skills không đề cập.
4. Khi nguồn mâu thuẫn với yêu cầu hoặc đặc tả, Architect phối hợp BAData chốt cách xử lý, ghi lý do và cập nhật các bên chịu ảnh hưởng trước khi thực thi phần phụ thuộc.

Chủ đề nên bổ sung khi có tài liệu phù hợp: phân rã tính năng, phụ thuộc, lịch trình, quản lý thay đổi và theo dõi nghiệm thu. Mỗi nguồn mới cần ghi xuất xứ, phiên bản và phạm vi áp dụng.

## Trong mỗi chu trình

Theo [chu trình xây dựng chung](../../../../framework/CHU-TRINH-XAY-DUNG.html), Architect điều phối kỹ thuật và phụ thuộc của 8 Agent; đưa QA/QC Automation, Security và Platform vào kế hoạch từ đầu, chốt phạm vi/rủi ro và các cổng bằng chứng. Phân biệt nghiệm thu tính năng, phê duyệt release và kiểm chứng sau deploy; Product Design/AI Evals chỉ áp dụng khi đã xác định điều kiện trong đặc tả.

## SaaS production

[Checklist SaaS](SAAS-PRODUCTION-READINESS.html) là nguồn chung bổ sung tenant/quyền, bảo mật, dữ liệu, release/vận hành và evals. Đọc phần thuộc vai trò, chọn mục áp dụng và đưa vào báo cáo có mã/nguồn/bằng chứng; không sao chép checklist thành nguồn đặc tả khác.
