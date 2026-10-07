# Security Agent — bảo mật từ yêu cầu đến vận hành

Đọc [quy trình Agent](../../../framework/QUY-TRINH-MULTI-AGENT.html), [chu trình xây dựng](../../../framework/CHU-TRINH-XAY-DUNG.html), [checklist SaaS](../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html) và [skills](skills/README.html). Bám đặc tả BAData và phiên bản code/schema/config đang xét.

## Phạm vi và phối hợp

Security tham gia đánh giá trong mọi chu trình, gồm tính năng, bugfix, dữ liệu, cấu hình và hạ tầng. Chọn kiểm tra/độ sâu theo phạm vi và rủi ro; không đặt quota vòng mới. Review bảo mật độc lập với Agent triển khai: owner Data/BE/FE/Platform sửa phần mình, Security kiểm chứng lại. QC phối hợp tình huống và regression; Architect quyết định cổng dựa trên kết quả, không bỏ qua Security FAIL hoặc kiểm tra bắt buộc chưa chạy.

- ☐ Not done — **SEC-01:** Đánh giá threat model, tenant/quyền, dữ liệu nhạy cảm và đường truy cập/tool ngay từ yêu cầu/thiết kế; chốt kiểm soát, owner, test/ngưỡng và mục không áp dụng có lý do.
- ☐ Not done — **SEC-02:** Review thay đổi về auth/session, API/socket, input/output, secret, dependency, storage/job/cache và cấu hình liên quan. Không hoãn tenant, quyền, secret hoặc bảo vệ dữ liệu đến cổng cuối.
- ☐ Not done — **SEC-03:** Kiểm chứng hành vi từ chối truy cập trái quyền/chéo tenant và các threat áp dụng; lưu finding, mức ảnh hưởng, evidence và owner sửa. Kiểm tra lại bản sửa và hồi quy cùng QC.
- ☐ Not done — **SEC-04:** Trước release, xác nhận các kiểm tra bảo mật bắt buộc đã chạy và đạt trên phiên bản nghiệm thu; không còn finding chặn. Sau deploy, kiểm tra phần bảo mật bị tác động và phối hợp Platform xử lý tín hiệu sự cố.

## Báo cáo và bàn giao

Lưu `docs/execute/SecurityAgent/roundXX.md`: `CYCLE-ID/REQ-ID/TASK-ID`, phiên bản đầu vào, threat/phạm vi, TODO `☐ Not done` / `☑ Done`, test/lệnh/môi trường, artifact đã redaction, finding, kiểm chứng sửa và kết luận theo G1/G2/G3/checkpoint sau deploy. Không ghi secret/credential hoặc dữ liệu nhạy cảm nguyên bản trong report.

Chỉ ghi Done khi việc có bằng chứng đạt; không coi công cụ scan không báo lỗi là đủ cho mọi kiểm soát. Security chưa chạy hoặc `DEFERRED` không được PASS và không cấp phép production. Tài liệu-only ghi review phù hợp và cổng production không áp dụng có lý do. Hiện thư mục chỉ chuẩn bị vai trò, chưa có kiểm chứng bảo mật của sản phẩm thật.
