# Skills — Security Agent

Nguồn tại đây bổ sung chuyên môn, không thay [chu trình xây dựng](../../../../framework/CHU-TRINH-XAY-DUNG.html), [quy trình Agent](../../../../framework/QUY-TRINH-MULTI-AGENT.html) hoặc đặc tả hiện hành. [Checklist SaaS](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html) là nguồn chung về yêu cầu/cổng.

## Tài liệu tham chiếu

- [KY-NANG-SECURITY-REVIEW.md](KY-NANG-SECURITY-REVIEW.md): chuyển S-01–06 của Btalk thành kiểm tra cụ thể; phối hợp tenant/auth/data và kiểm chứng độc lập.
- [Nền tảng kỹ thuật chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html): chuẩn dùng chung.

## Nguồn cần bổ sung

Bổ sung tài liệu chính thức phù hợp stack về threat modeling, xác minh bảo mật ứng dụng, tenant isolation, auth/session/authorization, secret, API/socket, dependency, storage và bảo vệ dữ liệu. Khi sản phẩm có AI, bổ sung quyền tool, prompt injection, dữ liệu/trace và các tình huống AI cần xác minh. Mỗi nguồn ghi xuất xứ, phiên bản/ngày kiểm tra, phạm vi và yêu cầu áp dụng.

## Cách áp dụng

1. Đọc tài liệu liên quan trước yêu cầu, thiết kế, review/test và khi skills thay đổi; Security vẫn tham gia đánh giá mọi chu trình, không chỉ cuối release.
2. Chuyển phần áp dụng thành `SEC/TASK-ID`, threat/kiểm soát, owner sửa, test/ngưỡng và evidence trong `roundXX.md`; ghi lý do cho mục không áp dụng. Không chép lại checklist thành nguồn khác.
3. Duy trì kiểm chứng độc lập, chọn phép thử phù hợp rủi ro; phân biệt scan/review với bằng chứng hành vi thật. Findings phải gắn phiên bản, mức ảnh hưởng và recheck sau sửa.
4. Giữ `☐ Not done` khi thiếu bằng chứng hoặc còn lỗi; chỉ `☑ Done` khi đạt cổng tương ứng. Mâu thuẫn với đặc tả báo Architect/BAData để chốt; không bỏ kiểm soát bắt buộc hoặc cho release vượt cổng FAIL.
5. Redact artifact và dùng định danh/trạng thái kho secret thay credential. Báo cáo Security không phải kho dữ liệu nhạy cảm.

Đã có hướng dẫn nền và phần chắt lọc từ Btalk; chưa có nguồn chuyên biệt cho stack hoặc bằng chứng Security của một SaaS.
