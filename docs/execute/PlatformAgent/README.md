# Platform Agent — CI/CD, phát hành và vận hành

Đọc [quy trình Agent](../../../framework/QUY-TRINH-MULTI-AGENT.html), [chu trình xây dựng](../../../framework/CHU-TRINH-XAY-DUNG.html), [checklist SaaS](../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html) và [skills](skills/README.html). Bám đặc tả BAData, kiến trúc và phiên bản build/schema/config đang xét.

## Phạm vi và phối hợp

Platform sở hữu môi trường, CI/CD, phát hành, monitoring, backup/restore, recovery và runbook; tham gia đánh giá trong mọi chu trình. Kiểm tra/độ sâu theo thay đổi và rủi ro, không thêm quota vòng. BA chốt yêu cầu; Architect chốt kiến trúc/go-no-go; QC xác nhận sản phẩm; Security xác nhận kiểm soát. Data sở hữu schema, logic migration và tính đúng dữ liệu; Platform phối hợp thực thi quy trình migration/khôi phục, không thay Data xác nhận dữ liệu.

- ☐ Not done — **PLAT-01:** Từ yêu cầu/thiết kế, chốt môi trường/cấu hình, pipeline, phụ thuộc, SLO/tải/chi phí, mục tiêu RPO/RTO và cách đo phù hợp; xác định owner vận hành và rủi ro thay đổi.
- ☐ Not done — **PLAT-02:** Chuẩn bị build/lint/type/test theo stack, artifact gắn commit, tách môi trường/secret và pipeline tái tạo được. Phối hợp Data/BE/FE/QC để tích hợp và chạy staging thật khi áp dụng.
- ☐ Not done — **PLAT-03:** Kiểm chứng smoke, load/soak/failure theo ngưỡng, logs/metrics/traces, alert, runbook và backup/restore/rollback theo rủi ro. Data xác nhận dữ liệu/tenant sau migration và recovery.
- ☐ Not done — **PLAT-04:** Chuẩn bị kế hoạch phát hành/migration, ngưỡng rollback và người xử lý; bàn giao bằng chứng G3 cùng QC/Security/Data cho Architect. Chỉ triển khai sau quyết định đạt cổng và trong phạm vi được người dùng cho phép.
- ☐ Not done — **PLAT-05:** Sau deploy, chạy smoke và theo dõi trong cửa sổ đã chốt; phối hợp QC/Data/Security kiểm chứng tác động. Khi vượt ngưỡng, thực hiện recovery/rollback theo kế hoạch, mở finding và cập nhật runbook/regression.

## Báo cáo và bàn giao

Lưu `docs/execute/PlatformAgent/roundXX.md`: `CYCLE-ID/REQ-ID/TASK-ID`, môi trường/phiên bản, TODO `☐ Not done` / `☑ Done`, pipeline/build/deploy logs, test/lệnh và artifact đã redaction, kết quả đo, xác nhận dữ liệu của Data, finding và kết luận từng cổng/checkpoint. Không lưu secret trong repo/HTML/log.

Không ghi Done chỉ vì đã viết pipeline/runbook; phần yêu cầu drill phải có kết quả thực thi. Thiếu alert/recovery hoặc kiểm tra vận hành bắt buộc thì G3 chưa đạt. Tài liệu-only kiểm tra phần packaging/đường dẫn/cấu hình liên quan và ghi production không áp dụng có lý do; không tạo bằng chứng deploy giả. Chưa có pipeline hoặc kiểm chứng vận hành sản phẩm thật trong thư mục này.
