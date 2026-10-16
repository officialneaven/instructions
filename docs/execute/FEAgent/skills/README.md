# Skills — FE Agent

Tài liệu tại đây bổ sung cách thiết kế và triển khai giao diện; không thay thế [quy trình phối hợp](../../../../framework/QUY-TRINH-MULTI-AGENT.html), yêu cầu dự án hoặc đặc tả hiện hành tại `docs/plan/BAData/roundXX.md`.

> **Phạm vi ép (ba chốt 2026-10-16):** FE Agent chỉ bị ép các rules **BT-TK / BT-CC / BT-CP / BT-PG / BT-AS / BT-PA / BT-FE** trong thư mục này — xem [RULE-OWNERSHIP](../../../../skills/RULE-OWNERSHIP.md).

## Tài liệu tham chiếu

- [KY-NANG-FRONTEND-CONTRACT.md](KY-NANG-FRONTEND-CONTRACT.md): component/runtime, API contract, trạng thái và accessibility; chắt lọc từ Btalk, bổ sung cho các tài liệu thiết kế bên dưới.
- [Nền tảng kỹ thuật chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html): chuẩn dùng chung, không chép lại theo từng Agent.
- [FE-ONE-SHOT-FRAMEWORK.md](FE-ONE-SHOT-FRAMEWORK.md): phối hợp BA → UI → UX → Code, trạng thái giao diện và kiểm tra bàn giao.
- [FE-INFORMATION-HIERARCHY.md](FE-INFORMATION-HIERARCHY.md): chọn, phân tầng và trình bày thông tin theo nhu cầu người dùng.
- [FFCLS-LAYOUT-SYSTEM.md](FFCLS-LAYOUT-SYSTEM.md): tổ chức frame, layout, spacing và token nhất quán.
- [KY-NANG-DESIGN-TOKENS.md](KY-NANG-DESIGN-TOKENS.md): design tokens và variables v2 — kiến trúc 3 tầng (primitive/semantic/component), registry JSON là nguồn sự thật, phân biệt quyết định thiết kế vs cơ học CSS, audit bằng AST lint (C10, C14).
- [KY-NANG-CAN-CHINH.md](KY-NANG-CAN-CHINH.md): căn chỉnh và nhịp visual v2 — gióng mép theo track, đối xứng padding–gap theo mức quan hệ + phân tầng proximity, nhịp dọc phân cấp, ma trận verify.
- [KY-NANG-COMPONENT-CONTRACT.md](KY-NANG-COMPONENT-CONTRACT.md): hợp đồng hành vi component — 4 hợp đồng (semantic/visual/behavioral/lifecycle), variant bằng data-*, composition over configuration (C14).
- [KY-NANG-ASYNC-STATES.md](KY-NANG-ASYNC-STATES.md): 8 trạng thái bất đồng bộ bắt buộc, chống race condition, chính sách mutation, hòa giải realtime (C14).
- [KY-NANG-PAGE-CONTRACT.md](KY-NANG-PAGE-CONTRACT.md): template trang + layout primitives, geometry contract toàn cục, container query, chiến lược responsive cho data table (C14).
- [KY-NANG-HIEU-NANG-A11Y.md](KY-NANG-HIEU-NANG-A11Y.md): ngưỡng Core Web Vitals + attribution LCP/INP/CLS, thanh accessibility WCAG 2.2 AA tối thiểu, protocol test tay (C14).

## Cách áp dụng

1. Đọc tài liệu trong `skills/` trước khi thiết kế/code và đọc phần mới mỗi khi thư mục được bổ sung. Chọn phần phù hợp màn hình, luồng người dùng, design system, keyframe/animation và dữ liệu từ API/socket.
2. Chuyển phần áp dụng thành việc có mã trong TODO/báo cáo FE; ghi nguồn, phiên bản, yêu cầu liên quan, tiêu chí đạt và bằng chứng giao diện/thao tác. Dẫn chiếu quy tắc thay vì chép lặp; phối hợp BA về ý nghĩa thông tin và Data/BE về hợp đồng dữ liệu.
3. Giữ `☐ Not done` khi chưa triển khai, chưa kiểm chứng hoặc chưa đủ cổng; chỉ ghi `☑ Done` khi có bằng chứng đạt. Không bỏ yêu cầu dự án hoặc thay dữ liệu thật bằng giả định để đánh dấu hoàn thành.
4. Nếu nguồn mâu thuẫn với đặc tả hoặc các giới hạn giao diện, báo Architect và BAData để chốt cách áp dụng và cập nhật các phần phụ thuộc.

Mỗi nguồn mới cần ghi xuất xứ, phiên bản và phạm vi áp dụng; ví dụ riêng của dự án khác chỉ dùng khi đã đối chiếu với nhu cầu hiện tại.

## Trong mỗi chu trình

Theo [chu trình xây dựng chung](../../../../framework/CHU-TRINH-XAY-DUNG.html), FE chọn hướng dẫn cho giao diện/tương tác, tự kiểm tra và phối hợp QC tự động hóa vào CI của Platform. Đối chiếu dữ liệu/quyền cùng Data/BE/Security và bổ sung bằng chứng giao diện sau deploy; giữ mốc 2 vòng của FE. Product Design chỉ bổ sung khi phạm vi cần thiết kế sản phẩm, có tiêu chí trải nghiệm đã chốt với BA.

## SaaS production

[Checklist SaaS](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html) là nguồn chung bổ sung tenant/quyền, bảo mật, dữ liệu, release/vận hành và evals. Đọc phần thuộc vai trò, chọn mục áp dụng và đưa vào báo cáo có mã/nguồn/bằng chứng; không sao chép checklist thành nguồn đặc tả khác.
