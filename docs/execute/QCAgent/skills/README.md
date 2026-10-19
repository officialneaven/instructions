# Skills — QC Agent

Tài liệu tại đây bổ sung phương pháp audit và cách lưu bằng chứng; không thay thế [quy trình phối hợp](../../../../framework/QUY-TRINH-MULTI-AGENT.html), đặc tả BAData hoặc các cổng nghiệm thu của dự án.

> **Phạm vi ép (ba chốt 2026-10-16):** QC Agent verify output mỗi Agent **đối chiếu với rules của chính Agent đó** (không tự đặt thêm rule, không dùng rule của A để đánh B) — xem [RULE-OWNERSHIP](../../../../skills/RULE-OWNERSHIP.md).

## Tài liệu tham chiếu

- [KY-NANG-KIEM-THU-TICH-HOP-VISUAL.md](KY-NANG-KIEM-THU-TICH-HOP-VISUAL.md): kiểm tra sớm build/runtime/contract, responsive/console/network và regression; chắt lọc từ QC/Integration/Vision Btalk.
- [Kế hoạch thông tin do BA chủ trì](../../BA/skills/MAU-KE-HOACH-THONG-TIN.html#bang-ke-hoach-thong-tin): nguồn cho QC review giá trị/cần thiết thông tin tại G1 và kiểm khả năng tìm/hiểu/hành động trên giao diện tại G2; bản điền dẫn từ BAData, không sao chép đặc tả.
- [Nền tảng kỹ thuật chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html): chuẩn dùng chung, không chép lại theo từng Agent.
- [QUY-TRINH-AUDIT-THEO-VONG.md](QUY-TRINH-AUDIT-THEO-VONG.md), [MAU-AUDIT-VONG.md](MAU-AUDIT-VONG.md), [MAU-FIX-REPORT.md](MAU-FIX-REPORT.md): audit, ghi findings, bàn giao sửa và kiểm chứng lại theo vòng.
- [VISUAL-QA-FAANG.md](VISUAL-QA-FAANG.md): hướng dẫn kiểm tra giao diện và bằng chứng trực quan.
- [CHECKLIST-UI-TOT.md](CHECKLIST-UI-TOT.md), [CHECKLIST-UI-KEM.md](CHECKLIST-UI-KEM.md): đối chiếu điểm tốt và anti-patterns theo phạm vi áp dụng.
- `CHECKLIST-500-LOI-TRINH-BAY-THONG-TIN.md`: catalogue được nguồn trước nhắc tới — 5 phần dự kiến (P1 trình bày 120, P2 ngữ nghĩa 100, P3 thông tin quyết định 120, P4 ý nghĩa mục 80, P5 điều kiện trình bày 80), mã `Pn-XXX`. **Chưa có file trong repository tại lần kiểm 2026-10-19**; không dẫn link hỏng hoặc coi 500 mục đã được cung cấp/kiểm chứng. Cần bổ sung nguồn thực tế trước khi sử dụng catalogue này.

> Reconcile QA-02 (2026-10-16): bộ 500 là **catalogue để chọn theo rủi ro/phạm vi**, không phải suite bắt buộc chạy hết mỗi lần. QC chọn mục theo yêu cầu bị ảnh hưởng; chạy mù toàn bộ = rote pass/fail.
- [QA-LAB-TEMPLATE.html](QA-LAB-TEMPLATE.html): theo dõi giả định và bằng chứng thực tế; xuất/lưu kết quả kèm báo cáo vòng, không chỉ giữ trong trình duyệt.

## Cách áp dụng

1. Đọc tài liệu trong `skills/` trước khi lập/chạy audit và đọc phần mới mỗi khi thư mục được bổ sung. Chọn tiêu chí áp dụng rồi đối chiếu thêm toàn bộ đầu vào của QC; checklist tham chiếu không giới hạn phạm vi yêu cầu dự án.
2. Chuyển phần áp dụng thành việc có mã trong TODO/báo cáo QC; ghi nguồn, phiên bản, nhóm audit, tiêu chí đạt và bằng chứng. Finding cần yêu cầu liên quan, Agent phụ trách và kết quả kiểm chứng sửa/hồi quy.
3. Giữ `☐ Not done` cho kiểm tra chưa chạy, FAIL, chưa đủ cổng hoặc đang tạm hoãn; chỉ ghi `☑ Done` khi có bằng chứng đạt. Security `DEFERRED` chỉ cho phần được phép hoãn có lý do/kế hoạch và không phải PASS; chỉ phát `green_bug_free` theo phạm vi, phiên bản và điều kiện trong quy trình chính.
4. Khi nguồn hoặc tiêu chí mâu thuẫn, báo Architect và BAData để chốt; cập nhật phạm vi kiểm thử và các bên liên quan. Không bỏ yêu cầu hoặc tính bằng chứng đã hết hiệu lực vào các vòng đạt.

Mỗi nguồn mới cần ghi xuất xứ, phiên bản và phạm vi áp dụng; ví dụ audit dự án khác không thay thế quan sát sản phẩm hiện tại.

## Trong mỗi chu trình

Theo [chu trình xây dựng chung](../../../../framework/CHU-TRINH-XAY-DUNG.html), QC dùng nguồn phù hợp để thiết kế test sớm, phối hợp dev/Platform tự động hóa vào CI, rồi kiểm chứng độc lập/hồi quy với bằng chứng phiên bản và môi trường. Giữ đủ nhóm A–E, nhóm bổ sung áp dụng và 10 vòng không lỗi; đối chiếu Security theo phạm vi/rủi ro. Cổng release và kiểm chứng sau deploy tách khỏi `green_bug_free` tính năng. AI Evals chỉ áp dụng khi sản phẩm có AI/Agent, theo dữ liệu và metric/ngưỡng BAData đã chốt.

## SaaS production

[Checklist SaaS](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html) là nguồn chung bổ sung tenant/quyền, bảo mật, dữ liệu, release/vận hành và evals. Đọc phần thuộc vai trò, chọn mục áp dụng và đưa vào báo cáo có mã/nguồn/bằng chứng; không sao chép checklist thành nguồn đặc tả khác.
